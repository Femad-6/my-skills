# 第三方来源与许可

本仓库不是所有内容的单一原创作品，也不对全部文件重新授权。

- 原 `.github/skills` 集合主要来自 [Everything Claude Code](https://github.com/affaan-m/everything-claude-code)，沿用仓库基线 `7331da016ea25578fc2654588616ae4863df77a0`，保留自定义 `code-review`、`find-skills` 等。其上游 MIT 许可证收录于 `third_party/everything-claude-code-LICENSE`；单文件另有声明的，以其声明为准。
- Superpowers 7.0.1 来自 [obra/superpowers](https://github.com/obra/superpowers) 的本地插件快照，MIT；每个导入目录及 `third_party/superpowers-LICENSE` 保留许可。
- algorithmic-art、canvas-design、frontend-design、pdf、skill-creator、theme-factory 是本地 Apache-2.0 快照，保留各自的 `LICENSE.txt`；canvas-design 字体目录内的许可同样保留，不以技能根许可覆盖字体许可。
- migrate-to-codex 的本地 Apache-2.0 快照和 typesafe-ai 的 MIT 快照按需收录。
- karpathy-guidelines 的源技能在 frontmatter 声明 MIT；其来源插件为 andrej-karpathy-skills，未加入其他本地私有数据。
- 许可不明的本地技能没有因为“看起来开源”而复制。受限制的 Office 版本及 Proprietary 插件仅记清单，不分发正文或运行时。

新导入目录的逐文件来源摘要见 `skill-sources.json`。后续对原技能的维护改动见 Git 历史和审计报告，不冒称原始上游未修改版本。

后续61项完整ECC技能更新采用固定上游提交 `d2ef2680594f9a17526a6e1a2e18b3d242c5d17b`，每个目录补齐MIT许可。Go/Python测试两项为择取合并，非声称未修改的上游原文。均记录在 `skill-sources.json`。
