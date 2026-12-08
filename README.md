# My Skills

跨设备、跨项目复用的通用 AI Agent 技能精选仓库。仅收录已完成脱敏自检、许可明确且允许再分发的通用工程技能；绑定特定公司内部平台、私有宿主环境或含未授权产物的本地技能不予收录，原始聊天记录与会话日志不上传。

## 收录的 30 项技能（按领域分类）

### 1. 个人实战沉淀：Agent 工程护栏与可信流水线（3 项）
- `bootstrapping-project-harness`：新项目接管与初始化脚手架（精简 `AGENTS.md`、四层渐进式 Skill 契约校验、三层审生分离门禁、单实例子代理 `Delta-Only` 续期与跨环境防坑清单）
- `engineering-rag-and-ir-pipelines`：可信 RAG 与确定性编译工程库（无损存储与分块解耦、混合检索深层章节下钻、代码槽位掩码引用/时间锚点审计、中文学术 PDF CMap 两级防御、五维记忆三态控制面与证据到 IR 编译器）
- `rea-reverse-engineering`：REA 静态逆向、跨语言边界图谱构建与分级恢复证据契约

### 2. Skill 工程、架构设计与深度诊断（9 项）
- `skill-creator`：技能创建、触发描述优化与定量/定性评测闭环
- `writing-for-agents`：面向 Agent 的文档信息层级、上下文指针与渐进式披露写作规范
- `codebase-design`：深模块（Deep Modules）接口设计与可测试边界划分
- `domain-modeling`：领域统一语言（`GLOSSARY.md`）与架构决策记录（ADR）建模
- `diagnosing-bugs`：疑难缺陷与性能退化的假设—复现—收敛诊断循环
- `grilling`：方案、架构或决策前的高强度压力访谈
- `prototype`：面向状态模型或交互验证的轻量抛弃式原型构建
- `research`：基于高可信一手资料的技术调研与结构化沉淀
- `to-spec`：将澄清后的讨论收敛为可交付技术规格说明

### 3. OpenSpec 规范驱动变更工作流（6 项）
- `openspec-explore`：变更前需求探索与边界澄清
- `openspec-propose`：一步生成 `proposal.md`、`specs/`、`design.md` 与 `tasks.md`
- `openspec-apply-change`：按任务切片执行 OpenSpec 变更实现
- `openspec-update-change`：修订并保持已有规划产物一致性
- `openspec-sync-specs`：将增量规范同步至主规范库
- `openspec-archive-change`：完成验证后的变更归档闭环

### 4. Superpowers 核心研发纪律与前端/文档设计（12 项）
- `using-superpowers`、`brainstorming`、`test-driven-development`、`systematic-debugging`
- `dispatching-parallel-agents`、`requesting-code-review`、`receiving-code-review`、`verification-before-completion`
- `karpathy-guidelines`、`frontend-design`、`canvas-design`、`pdf`

## 使用与安全同步

所有技能均位于 `.github/skills/`，可按需同步至目标仓库 `.github/skills/` 或本机全局目录（如 `~/.copilot/skills`、`~/.codex/skills`、`~/.agents/skills`）。

仓库根目录预览同步计划（默认仅预览，不修改目标目录）：

```powershell
./scripts/sync-skills.ps1 -SourceDir ./.github/skills -SkillName bootstrapping-project-harness,engineering-rag-and-ir-pipelines -TargetDir "$env:USERPROFILE/.copilot/skills"
```

确认无误后追加 `-Apply` 执行复制；如需覆盖本地同名已修改文件，显式追加 `-Overwrite`。脚本承诺零删除操作（不会删除目标目录独有文件）。

> 注：Superpowers 仅收录高频使用的 8 项核心技能；OpenSpec 系列技能在执行 CLI 命令时需目标环境已安装 `openspec`。

## 完整性与门禁验证

```powershell
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -p test_maintenance.py
python .github/skills/bootstrapping-project-harness/scripts/bootstrap_and_lint_harness.py lint `
  --skill-dir .github/skills/bootstrapping-project-harness `
  --skill-dir .github/skills/engineering-rag-and-ir-pipelines `
  --run-skill-tests
```

`skill-sources.json` 记录全部 30 项技能的来源、许可证与逐文件 SHA-256 哈希；第三方许可证全文保留于各技能目录与 `third_party/`。
