[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)][string]$SourceDir,
    [Parameter(Mandatory)][string[]]$SkillName,
    [string]$TargetDir = (Join-Path $PSScriptRoot '..\.github\skills'),
    [switch]$Apply,
    [switch]$Overwrite
)

$ErrorActionPreference = 'Stop'

function Assert-NoLink([string]$Path) {
    $current = [IO.Path]::GetFullPath($Path)
    $isLeaf = $true
    while ($current) {
        if (Test-Path -LiteralPath $current) {
            $item = Get-Item -LiteralPath $current -Force
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                throw "Linked paths are not supported: $current"
            }
            if (-not $isLeaf -and -not $item.PSIsContainer) {
                throw "A parent path is not a directory: $current"
            }
        }
        $parent = Split-Path -Parent $current
        if ($parent -eq $current) { break }
        $current = $parent
        $isLeaf = $false
    }
}

$source = [IO.Path]::GetFullPath($SourceDir).TrimEnd('\', '/')
$target = [IO.Path]::GetFullPath($TargetDir).TrimEnd('\', '/')
Assert-NoLink $source
Assert-NoLink $target
if ((Test-Path -LiteralPath $target) -and -not (Test-Path -LiteralPath $target -PathType Container)) { throw "Target is not a directory: $target" }
if (-not (Test-Path -LiteralPath $source -PathType Container)) { throw "Missing source directory: $source" }
if ($source -eq $target -or $target.StartsWith($source + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase) -or $source.StartsWith($target + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Source and target directories must not overlap.'
}

# Validate the entire plan before writing any files.
$plan = @(foreach ($name in ($SkillName | Sort-Object -Unique)) {
    if ($name -notmatch '^[a-z0-9]+(-[a-z0-9]+)*$') { throw "Invalid skill name: $name" }
    $skillSource = Join-Path $source $name
    Assert-NoLink $skillSource
    if (-not (Test-Path -LiteralPath (Join-Path $skillSource 'SKILL.md') -PathType Leaf)) { throw "Missing SKILL.md: $name" }
    foreach ($file in Get-ChildItem -LiteralPath $skillSource -File -Recurse -Force) {
        $relative = $file.FullName.Substring($skillSource.Length + 1)
        if ($relative -match '(^|[\\/])(\.git|node_modules|__pycache__)([\\/]|$)' -or $file.Extension -in '.pyc', '.log') { continue }
        Assert-NoLink $file.FullName
        $destination = Join-Path (Join-Path $target $name) $relative
        Assert-NoLink $destination
        $action = 'add'
        if (Test-Path -LiteralPath $destination) {
            if (-not (Test-Path -LiteralPath $destination -PathType Leaf)) { throw "Destination is not a file: $destination" }
            if ((Get-FileHash -LiteralPath $destination -Algorithm SHA256).Hash -eq (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash) { continue }
            $action = if ($Overwrite) { 'update' } else { 'conflict' }
        }
        [pscustomobject]@{ Action = $action; Source = $file.FullName; Destination = $destination }
    }
})

$plan | Select-Object Action, Destination | Format-Table -AutoSize
if (-not $Apply) {
    Write-Output "Preview only: $($plan.Count) file changes. Use -Apply to copy, and -Overwrite to replace conflicts. No files are deleted."
    return
}
if (@($plan | Where-Object Action -eq 'conflict').Count) { throw 'Conflicts found. Review the preview before using -Overwrite. Nothing was copied.' }
foreach ($change in $plan) {
    if ($PSCmdlet.ShouldProcess($change.Destination, $change.Action)) {
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $change.Destination) | Out-Null
        Copy-Item -LiteralPath $change.Source -Destination $change.Destination -Force
    }
}
Write-Output 'Copy complete. Target-only files were preserved; no files were deleted.'
