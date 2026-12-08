"""Scaffold and lint repository AGENTS.md + 4-layer progressive Agent Skills."""
from __future__ import annotations

import argparse
import importlib.util
import io
import json
from pathlib import Path
import re
import sys
import unittest

MAX_AGENTS_MD_LINES = 120
MAX_SKILL_MD_LINES = 220
MAX_FRONTMATTER_CHARS = 1024
MAX_DESCRIPTION_CHARS = 500
MIN_EVAL_CASES = 4
MIN_EXPECTATIONS_PER_EVAL = 3

KEBAB_NAME_RE = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
MD_LINK_RE = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
SKILL_DIR_PATH_RE = re.compile(r'<skill-dir>/([A-Za-z0-9._/-]+)')
SENSITIVE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ('private_key_header', re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')),
    ('github_pat', re.compile(r'\bgh[pousr]_[A-Za-z0-9]{20,}\b')),
    ('openai_sk_token', re.compile(r'\bsk-[A-Za-z0-9]{20,}\b')),
)


def strip_markdown_code(markdown: str) -> str:
    without_fences = re.sub(r'(?ms)^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$', '', markdown)
    return re.sub(r'`[^`\r\n]+`', '', without_fences)


def parse_frontmatter(skill_md_text: str, skill_path: Path) -> tuple[dict[str, str], str]:
    match = re.match(r'\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z', skill_md_text, flags=re.DOTALL)
    if not match:
        raise ValueError(f'{skill_path}: missing YAML frontmatter delimited by ---')
    raw_fm, body = match.group(1), match.group(2)
    if len(raw_fm) > MAX_FRONTMATTER_CHARS:
        raise ValueError(f'{skill_path}: frontmatter length {len(raw_fm)} exceeds {MAX_FRONTMATTER_CHARS} chars')
    fields: dict[str, str] = {}
    for raw_line in raw_fm.splitlines():
        line = raw_line.strip()
        if not line or line.startswith('#'):
            continue
        if ':' not in line:
            raise ValueError(f'{skill_path}: malformed frontmatter line {raw_line!r}')
        key, val = line.split(':', 1)
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
            val = val[1:-1]
        fields[key.strip()] = val
    return fields, body


def scan_sensitive_literals(text: str, path: Path) -> None:
    for label, pattern in SENSITIVE_PATTERNS:
        if pattern.search(text):
            raise ValueError(f'{path}: detected potential secret literal ({label})')


def verify_markdown_file(md_path: Path, base_dir: Path) -> None:
    raw = md_path.read_text(encoding='utf-8')
    scan_sensitive_literals(raw, md_path)
    prose = strip_markdown_code(raw)
    if re.search(r'(?<!\w)@[A-Za-z0-9_./-]+/[A-Za-z0-9_./-]+', prose):
        raise ValueError(f'{md_path}: forbidden @path force-load reference found; use Markdown context pointers')
    for raw_target in MD_LINK_RE.findall(prose):
        target = raw_target.strip().split('#', 1)[0].strip()
        if target.startswith('<') and target.endswith('>'):
            target = target[1:-1].strip()
        if not target or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target):
            continue
        resolved = (base_dir / target).resolve()
        if not resolved.exists():
            raise ValueError(f'{md_path}: broken relative link {raw_target!r} -> {resolved}')
    for rel_tool in SKILL_DIR_PATH_RE.findall(prose):
        resolved = (base_dir / rel_tool).resolve()
        if not resolved.exists():
            raise ValueError(f'{md_path}: broken <skill-dir> reference {rel_tool!r} -> {resolved}')


def verify_evals_json(evals_path: Path, expected_skill_name: str) -> int:
    if not evals_path.is_file():
        raise ValueError(f'Missing eval suite: {evals_path}')
    raw = evals_path.read_text(encoding='utf-8')
    scan_sensitive_literals(raw, evals_path)
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError(f'{evals_path}: top-level JSON value must be an object')
    if data.get('skill_name') != expected_skill_name:
        raise ValueError(
            f"{evals_path}: skill_name {data.get('skill_name')!r} != directory name {expected_skill_name!r}"
        )
    cases = data.get('evals')
    if not isinstance(cases, list) or len(cases) < MIN_EVAL_CASES:
        raise ValueError(f'{evals_path}: must define at least {MIN_EVAL_CASES} eval cases')

    seen_ids: set[int] = set()
    for idx, case in enumerate(cases, 1):
        if not isinstance(case, dict):
            raise ValueError(f'{evals_path}: case #{idx} must be an object')
        cid = case.get('id')
        if not isinstance(cid, int) or isinstance(cid, bool) or cid in seen_ids:
            raise ValueError(f'{evals_path}: case #{idx} must have a unique integer id')
        seen_ids.add(cid)
        for str_key in ('category', 'prompt', 'expected_output'):
            val = case.get(str_key)
            if not isinstance(val, str) or not val.strip():
                raise ValueError(f'{evals_path}: eval id={cid} missing non-empty {str_key!r}')
        if not isinstance(case.get('files'), list):
            raise ValueError(f"{evals_path}: eval id={cid} 'files' must be a list")
        expectations = case.get('expectations')
        if (
            not isinstance(expectations, list)
            or len(expectations) < MIN_EXPECTATIONS_PER_EVAL
            or not all(isinstance(item, str) and item.strip() for item in expectations)
        ):
            raise ValueError(
                f'{evals_path}: eval id={cid} must contain >= {MIN_EXPECTATIONS_PER_EVAL} non-empty expectations'
            )
    return len(cases)


def run_skill_unit_tests(tests_dir: Path) -> int:
    suite = unittest.TestSuite()
    loader = unittest.TestLoader()
    for idx, test_file in enumerate(sorted(tests_dir.glob('test_*.py'))):
        mod_name = f'_skill_test_{abs(hash(test_file.resolve()))}_{idx}'
        spec = importlib.util.spec_from_file_location(mod_name, test_file)
        if spec is None or spec.loader is None:
            raise ValueError(f'{test_file}: unable to create import spec')
        module = importlib.util.module_from_spec(spec)
        sys.modules[mod_name] = module
        try:
            spec.loader.exec_module(module)
            suite.addTests(loader.loadTestsFromModule(module))
        finally:
            sys.modules.pop(mod_name, None)
    count = suite.countTestCases()
    if count == 0:
        raise ValueError(f'{tests_dir}: zero unit tests discovered')
    stream = io.StringIO()
    runner = unittest.TextTestRunner(stream=stream, verbosity=1)
    result = runner.run(suite)
    if not result.wasSuccessful():
        raise ValueError(f'{tests_dir}: skill unit tests failed:\n{stream.getvalue()}')
    return count


def lint_single_skill(skill_dir: Path, run_tests: bool = False) -> dict[str, object]:
    skill_dir = skill_dir.resolve()
    name = skill_dir.name
    if not KEBAB_NAME_RE.match(name):
        raise ValueError(f'{skill_dir}: directory name must be lowercase kebab-case')

    skill_md = skill_dir / 'SKILL.md'
    if not skill_md.is_file():
        raise ValueError(f'{skill_dir}: missing SKILL.md')
    raw_text = skill_md.read_text(encoding='utf-8')
    line_count = len(raw_text.splitlines())
    if line_count > MAX_SKILL_MD_LINES:
        raise ValueError(f'{skill_md}: {line_count} lines exceeds progressive cap of {MAX_SKILL_MD_LINES}')

    fm, _ = parse_frontmatter(raw_text, skill_md)
    if fm.get('name') != name:
        raise ValueError(f"{skill_md}: frontmatter name {fm.get('name')!r} != folder name {name!r}")
    desc = fm.get('description', '').strip()
    if not desc.startswith('Use when '):
        raise ValueError(f"{skill_md}: description must start with 'Use when '")
    if len(desc) > MAX_DESCRIPTION_CHARS:
        raise ValueError(f'{skill_md}: description length {len(desc)} exceeds {MAX_DESCRIPTION_CHARS} chars')

    verify_markdown_file(skill_md, skill_dir)

    refs_dir = skill_dir / 'references'
    scripts_dir = skill_dir / 'scripts'
    tests_dir = skill_dir / 'tests'
    if not refs_dir.is_dir() or not list(refs_dir.glob('*.md')):
        raise ValueError(f'{skill_dir}: must include non-empty references/*.md')
    for ref_md in sorted(refs_dir.glob('*.md')):
        verify_markdown_file(ref_md, refs_dir)

    script_files = (list(scripts_dir.glob('*.py')) + list(scripts_dir.glob('*.mjs'))) if scripts_dir.is_dir() else []
    if not script_files:
        raise ValueError(f'{skill_dir}: must include at least one deterministic script in scripts/')
    for sf in script_files:
        scan_sensitive_literals(sf.read_text(encoding='utf-8'), sf)

    if not tests_dir.is_dir() or not list(tests_dir.glob('test_*.py')):
        raise ValueError(f'{skill_dir}: must include unit tests in tests/test_*.py')

    eval_count = verify_evals_json(skill_dir / 'evals' / 'evals.json', name)
    executed_tests = run_skill_unit_tests(tests_dir) if run_tests else 0
    return {
        'skill': name,
        'skill_md_lines': line_count,
        'references': len(list(refs_dir.glob('*.md'))),
        'scripts': len(script_files),
        'eval_cases': eval_count,
        'unit_tests_run': executed_tests,
    }


def lint_harness(
    repo_root: Path | None = None,
    skills_dirs: list[Path] | None = None,
    require_agents_md: bool = True,
    run_tests: bool = False,
) -> dict[str, object]:
    agents_lines_count: int | None = None
    discovered_skills: list[Path] = []

    if repo_root is not None:
        repo_root = repo_root.resolve()
        agents_md = repo_root / 'AGENTS.md'
        if require_agents_md:
            if not agents_md.is_file():
                raise ValueError(f'Missing root AGENTS.md in {repo_root}')
            lines = agents_md.read_text(encoding='utf-8').splitlines()
            if not lines or len(lines) > MAX_AGENTS_MD_LINES:
                raise ValueError(f'{agents_md}: line count {len(lines)} must be 1..{MAX_AGENTS_MD_LINES}')
            verify_markdown_file(agents_md, repo_root)
            agents_lines_count = len(lines)
        default_skills_root = repo_root / '.github' / 'skills'
        if default_skills_root.is_dir():
            discovered_skills.extend(
                sorted(p for p in default_skills_root.iterdir() if p.is_dir() and not p.name.startswith('.'))
            )

    if skills_dirs:
        for item in skills_dirs:
            resolved = item.resolve()
            if (resolved / 'SKILL.md').is_file():
                discovered_skills.append(resolved)
            elif resolved.is_dir():
                discovered_skills.extend(
                    sorted(p for p in resolved.iterdir() if p.is_dir() and not p.name.startswith('.'))
                )
            else:
                raise ValueError(f'Skill path does not exist: {resolved}')

    if not discovered_skills:
        raise ValueError('No skill directories found to lint')

    summaries = [lint_single_skill(sd, run_tests=run_tests) for sd in discovered_skills]
    return {
        'agents_md_lines': agents_lines_count,
        'skill_count': len(summaries),
        'skills': summaries,
    }


def scaffold_harness(
    repo_root: Path,
    project_name: str,
    verify_cmd: str,
    skill_name: str | None = None,
    force: bool = False,
) -> list[str]:
    repo_root = repo_root.resolve()
    repo_root.mkdir(parents=True, exist_ok=True)
    created: list[str] = []

    def _write(path: Path, content: str) -> None:
        if path.exists() and not force:
            raise FileExistsError(f'Refusing to overwrite existing file without --force: {path}')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
        created.append(str(path))

    skill_pointer = (
        f'- **Domain invariants & verification contracts** -> '
        f'[`.github/skills/{skill_name}/SKILL.md`](.github/skills/{skill_name}/SKILL.md)\n'
        if skill_name
        else '- Add progressive domain skills under `.github/skills/<kebab-name>/SKILL.md` as domain rules stabilize.\n'
    )

    agents_content = (
        f'# {project_name} Agent Working Agreement\n\n'
        '## Architecture Invariants\n\n'
        '- Keep storage schemas, public APIs, and cross-layer RPC contracts synchronized from a single source of truth.\n'
        '- Preserve user data and local configuration across builds, migrations, and test runs.\n\n'
        '## Verification & Safety Gates\n\n'
        f'- **Default headless offline gate**: `{verify_cmd}`\n'
        '- Run targeted unit/contract checks for touched modules first; run the full offline gate before completion.\n'
        '- Gate interactive UI or browser probes behind explicit opt-in flags and clean temporary artifacts afterward.\n\n'
        '## Progressive Domain Skills\n\n'
        f'{skill_pointer}'
    )

    if skill_name:
        if not KEBAB_NAME_RE.match(skill_name):
            raise ValueError(f'Invalid skill name {skill_name!r}: expected lowercase kebab-case')
        sdir = repo_root / '.github' / 'skills' / skill_name
        _write(
            sdir / 'references' / 'domain-contracts.md',
            f'# {skill_name} Domain Contracts\n\nDocument concrete invariants, edge cases, and failure modes here.\n',
        )
        _write(
            sdir / 'scripts' / 'verify_invariants.py',
            '"""Deterministic invariant check placeholder."""\n'
            'from __future__ import annotations\n\n'
            'def check_invariants() -> bool:\n'
            '    return True\n\n'
            'if __name__ == "__main__":\n'
            '    raise SystemExit(0 if check_invariants() else 1)\n',
        )
        _write(
            sdir / 'tests' / 'test_verify_invariants.py',
            'import importlib.util\nfrom pathlib import Path\nimport unittest\n\n'
            'SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_invariants.py"\n'
            'SPEC = importlib.util.spec_from_file_location("verify_invariants", SCRIPT)\n'
            'MOD = importlib.util.module_from_spec(SPEC)\n'
            'assert SPEC and SPEC.loader\n'
            'SPEC.loader.exec_module(MOD)\n\n'
            'class VerifyInvariantsTests(unittest.TestCase):\n'
            '    def test_default_gate_passes(self) -> None:\n'
            '        self.assertTrue(MOD.check_invariants())\n\n'
            'if __name__ == "__main__":\n'
            '    unittest.main()\n',
        )
        evals_payload = {
            'skill_name': skill_name,
            'evals': [
                {
                    'id': i,
                    'category': f'case-{i}',
                    'prompt': f'Sample scenario {i} for {skill_name}',
                    'expected_output': 'Applies deterministic checks and reports verified evidence.',
                    'files': [],
                    'expectations': [
                        'Loads matching reference before editing',
                        'Runs deterministic verification script',
                        'Separates verified facts from assumptions',
                    ],
                }
                for i in range(1, 5)
            ],
        }
        _write(sdir / 'evals' / 'evals.json', json.dumps(evals_payload, ensure_ascii=False, indent=2) + '\n')
        _write(
            sdir / 'SKILL.md',
            f'---\nname: {skill_name}\n'
            f'description: "Use when modifying or reviewing {project_name} domain logic covered by {skill_name}."\n---\n\n'
            f'# {skill_name}\n\n'
            '## Progressive Reference & Verifier Routing\n\n'
            'Let `<skill-dir>` be `.github/skills/' + skill_name + '`.\n\n'
            '- Domain contracts -> [Domain Contracts](./references/domain-contracts.md)\n'
            '- Offline verifier -> `python "<skill-dir>/scripts/verify_invariants.py"`\n\n'
            '## Completion Criterion\n\n'
            'Run `python "<skill-dir>/scripts/verify_invariants.py"` with exit code `0`.\n',
        )

    _write(repo_root / 'AGENTS.md', agents_content)
    return created


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)

    p_init = sub.add_parser('init', help='Scaffold lean AGENTS.md and optional 4-layer skill.')
    p_init.add_argument('--repo-root', type=Path, required=True)
    p_init.add_argument('--project-name', default='Project')
    p_init.add_argument('--verify-cmd', default='python -m unittest discover -s tests')
    p_init.add_argument('--skill', default=None, help='Optional kebab-case skill name to scaffold.')
    p_init.add_argument('--force', action='store_true')

    p_lint = sub.add_parser('lint', help='Lint AGENTS.md and progressive 4-layer skill contracts.')
    p_lint.add_argument('--repo-root', type=Path, default=None)
    p_lint.add_argument('--skill-dir', type=Path, action='append', default=None)
    p_lint.add_argument('--no-agents-md', action='store_true')
    p_lint.add_argument('--run-skill-tests', action='store_true')
    p_lint.add_argument('--json', action='store_true')

    args = parser.parse_args(argv)
    if args.command == 'init':
        created = scaffold_harness(
            repo_root=args.repo_root,
            project_name=args.project_name,
            verify_cmd=args.verify_cmd,
            skill_name=args.skill,
            force=args.force,
        )
        print(json.dumps({'created': created}, ensure_ascii=False, indent=2))
        return 0

    report = lint_harness(
        repo_root=args.repo_root,
        skills_dirs=args.skill_dir,
        require_agents_md=not args.no_agents_md and args.repo_root is not None,
        run_tests=args.run_skill_tests,
    )
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"[OK] Passed harness contract lint for {report['skill_count']} skill(s).")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
