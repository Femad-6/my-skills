# My Skills

用于 Copilot、Codex 等代理的可复用技能集合。只分发许可允许的技能，不镜像整个本地插件缓存。当前内容基于 2026-11-11 的本地审计与快照；不等于所有第三方组件的互联网最新版。

## 目录

- `.github/skills/`：149 个技能入口，沿用原仓库布局；请按任务挑选，不建议一次启用全部。
- `optional-skills/`：2 个有额外依赖的技能（`migrate-to-codex`、`typesafe-ai`），默认不放进项目技能目录。
- `skill-sources.json`：24 项新导入、61 项完整上游更新和 2 项择取修复的来源、版本、许可证与逐文件 SHA-256（文本LF归一化，二进制不变）。
- `docs/skill-audit-2026-11-11.md`：原127项逐项审计、修复范围与移除候选。
- `docs/ecc-upstream-decisions.md`：原技能与真实上游逐项比较，列出61项合入与43项暂缓。
- `docs/plugin-and-local-skill-catalog.md`：本地插件版本、重复项、未导入原因与宿主依赖。
- `third_party/`：上游许可证；每个导入技能内也保留随附许可和字体许可。

## 本次整理

- 导入 Superpowers 7.0.1 全套15项，只保留一个来源版本。
- 导入 algorithmic-art、canvas-design、frontend-design、pdf、skill-creator、theme-factory、karpathy-guidelines。
- 将 migrate-to-codex 与 typesafe-ai 放入按需目录。
- 合入61项已审读的ECC技能更新；Go缓冲池与Python异步测试另择取明确修复，保留其余配置/依赖验证边界。
- 修复原技能的元数据、无效安装脚本路径、压缩提醒脚本入口，以及 X 示例重复写请求问题。
- 为宿主专用命令、缺失的 ECC 脚本、监控、采集和上下文估算明确依赖与证据范围。
- 不上传本地受限制的 docx/pptx/xlsx 或 Proprietary 插件缓存；账号连接与专用运行时仍需通过原插件安装。
- 未复制旧版 Superpowers、重复的跨宿主副本或空壳 template；未删除本机已安装技能与缓存。
- safety-guard、project-guidelines-example 两个移除候选仍等待用户确认；前者已标明没有实现并禁用自动调用，后者已完整保存在 docs/examples。

Superpowers 部分流程需要子代理、Git worktree 和宿主工具映射。仓库保存了其 references，但复制技能不等于安装插件、注册工具或保证跨宿主兼容。技能发现方式以目标代理当前能力为准；Copilot 可沿用 `.github/skills`，Codex 可按需安装到 `.agents/skills`。

## 安全同步

旧脚本的整目录删除流程已移除。新脚本不自动下载，不删除目标文件，只处理显式选择的技能。先把可信来源拉取到独立目录，再检查差异；不要覆盖本仓库的自定义修复。

```powershell
# 从本仓库选择一个技能，预览安装到用户的共享技能目录
./scripts/sync-skills.ps1 -SourceDir ./.github/skills -SkillName systematic-debugging -TargetDir "$env:USERPROFILE/.agents/skills"
# 确认预览后应用；冲突时整次同步停止，不写入部分文件
./scripts/sync-skills.ps1 -SourceDir ./.github/skills -SkillName systematic-debugging -TargetDir "$env:USERPROFILE/.agents/skills" -Apply
```

确认需要覆盖已有自定义文件时显式加 `-Overwrite`。`-WhatIf` 可与 `-Apply` 一起使用。目标独有文件保留；失效文件的清理需单独审查并获得删除许可。源目录与目标目录不可重叠，脚本拒绝链接路径。脚本本身不会替你确认所选来源的许可和宿主兼容性。

## 验证

```powershell
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -p test_maintenance.py
```

检查范围：技能元数据和名称唯一性、X 示例不重放成功请求、PowerShell 同步预览/冲突/覆盖/附属文件/保留文件/路径/WhatIf。PowerShell 集成检查需要 pwsh；缺少时会跳过并明确报告。测试仅创建临时样例，不批量清理它们。

第三方服务、真实发布、MCP连接、后台hooks和每个附带脚本均未完整实测。ECC 固定提交的完整技能源已取得。`docs/ecc-upstream-comparison.json` 保留原基线对象差异，具体合入/暂缓结果见 `docs/ecc-upstream-decisions.md`；没有把314个上游技能全部复制进来。
