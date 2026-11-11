# My Skills

仅收录本机现存历史记录中，曾被直接读取或调用、且允许再分发的技能。筛选排除了本次仓库整理/审计记录；日志不完整，不把“未查到”解释成从未使用。原始聊天记录、会话ID和使用日志不上传。

## 保留的12项技能

- `brainstorming`
- `canvas-design`
- `dispatching-parallel-agents`
- `frontend-design`
- `karpathy-guidelines`
- `pdf`
- `receiving-code-review`
- `requesting-code-review`
- `systematic-debugging`
- `test-driven-development`
- `using-superpowers`
- `verification-before-completion`

## 使用与依赖

技能位于 `.github/skills/`，按需要安装到目标代理识别的目录。Superpowers只保留有历史使用记录的8项；部分技能仍会引用完整Superpowers框架的其他流程。该精简仓库不是完整Superpowers插件，目标环境需要另行安装完整插件才能满足这些外部依赖。这里不会为补齐框架而重新收录未发现使用记录的技能。

本机的已安装技能和插件缓存未作修改。有使用记录但不在本仓库内、许可尚未确认或依赖专有宿主的技能，本轮不另外复制。

每个技能的附属文件、字体和许可证一起保留；`skill-sources.json` 只记录这12项技能的来源、版本与归一化内容哈希。已移除其余ECC技能、未使用快照、旧全量审计报告及示例。Git历史保留，必要时可恢复。

## 安全同步

仓库根目录运行：

```powershell
./scripts/sync-skills.ps1 -SourceDir ./.github/skills -SkillName systematic-debugging -TargetDir "$env:USERPROFILE/.agents/skills"
```

默认只预览。确认后加 `-Apply`；需要覆盖自定义文件时另加 `-Overwrite`。脚本不删除目标文件，不下载或注册外部插件。

## 验证

```powershell
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -p test_maintenance.py
```

验证元数据、来源哈希和同步脚本边界；PowerShell集成检查需要pwsh。测试只创建临时样例，不批量清理。外部插件、真实服务及每个技能的运行效果不由这些检查保证。
