# 技能整理审计（2026-11-11）

## 范围和证据

- 原仓库基线：`7331da016ea25578fc2654588616ae4863df77a0`；实际127个技能。
- 逐项静态检查元数据、目录附属文件、宿主依赖和用途重叠。没有使用日志，不推断技能从未被使用。
- 本地导入只选许可明确的完整目录；本地快照版本不等于互联网最新版本。
- 第三方API、外部CLI、MCP连接和后台监控未全部实测。

## 已确认并移除的技能入口

| 精确文件 | 理由 | 替代与影响 |
|---|---|---|
| `.github/skills/safety-guard/SKILL.md` | 只有说明，缺少其宣称的拦截/冻结hooks实现 | 依赖宿主真实权限和项目规则；删除说明不会删除实际安全实现，因为仓库未包含该实现 |
| `.github/skills/project-guidelines-example/SKILL.md` | 特定示例项目的规则不适合自动发现 | 先完整复制到 `docs/examples/project-guidelines-example.md`，再移除技能入口；模板内容保留 |

用户已明确同意移除以上两个文件；按单个明确路径逐一删除，未删除本地已安装技能或插件缓存。不因用途相近删除独立语言、框架或评测技能。

## 原127项逐项决定（修改前审计）

| 技能 | 初始判断 | 依据和后续动作 |
|---|---|---|
| `agent-eval` | 按需保留 | 用于编码代理对比评测，需另行安装 agent-eval 工具；本仓库仅含说明。 |
| `agent-harness-construction` | 可保留 | 围绕工具动作空间与观察格式设计，区别于代理执行/评测技能，可保留。 |
| `agentic-engineering` | 可保留 | 操作层的eval-first/任务分解/成本路由原则，和ai-first团队流程有交叠但不完全等价；保留并限定触发范围。 |
| `ai-first-engineering` | 可保留 | 团队级流程与架构评审，不等同agentic-engineering的任务执行；可保留但不默认同时激活。 |
| `ai-regression-testing` | 可保留 | AI生成代码的回归盲区/接口隔离专题，有具体测试例子，不被通用TDD等价替代。 |
| `android-clean-architecture` | 按需保留 | Android/KMP 架构参考有独立价值，按项目语言栈选装。 |
| `api-design` | 可保留 | REST API资源/错误/分页约定，独立于后端框架实现，保留作通用参考。 |
| `architecture-decision-records` | 可保留 | ADR结构与维护流程有独立价值；0001/0002/0003链接出现在示例中，不判为真实缺失文件。 |
| `article-writing` | 可保留 | 长文写作流程，区别于社媒内容系统与投资人文书，保留。 |
| `autonomous-loops` | 需修复 | 610行细化循环模式有保留价值，但 continuous-agent-loop 声称已替代它；需将详细模式并入单一入口，并标注 scripts/claw.js/外部插件依赖。 |
| `backend-patterns` | 可保留 | Node/Express/Next后端实现模式，与API设计约定不同，保留。 |
| `benchmark` | 需修复 | 缺YAML frontmatter，/benchmark baseline/compare 只是说明且无CLI实现；补name/description，明确需要浏览器/压测工具并由代理执行流程。 |
| `blueprint` | 可保留 | 多会话工程施工计划包含依赖/上下文交接，区别于简单任务清单；保留但需实际工具支持。 |
| `browser-qa` | 需修复 | 缺YAML frontmatter；mChild__claude-in-chrome__* 是宿主限定/疑似笔误，需改为发现现有浏览器工具后执行，测量数据必须来自真实运行。 |
| `bun-runtime` | 按需保留 | Bun 运行时与迁移专题，按 Node/Bun 项目需求选装。 |
| `canary-watch` | 需修复 | 缺YAML frontmatter，描述了定时监控/通知却无监控器实现；补元数据并区分会话内检查和真正部署的后台监控。 |
| `carrier-relationship-management` | 按需保留 | 运输承运商管理领域知识，不能据暂无使用记录判无用；物流项目选装。 |
| `claude-api` | 按需保留 | Claude API/SDK 专题，保留作参考；真实 API 用法仍需查最新官方文档。 |
| `claude-devfleet` | 按需保留 | 明确依赖外部 DevFleet MCP 服务和 Claude Code；只在该服务已安装时启用。 |
| `click-path-audit` | 可保留 | 跨组件按钮状态链路审计，补充普通单函数代码评审，保留。 |
| `clickhouse-io` | 按需保留 | ClickHouse 查询和建模专题，数据仓库项目选装。 |
| `code-review` | 可保留 | 简短的严重度优先评审流程，保持用户自定义中文触发；与请求/接收review技能不是同功能。 |
| `codebase-onboarding` | 可保留 | 陌生代码库结构导览与入口识别，独立于架构修改，保留。 |
| `coding-standards` | 可保留 | JS/TS通用编码规则，不能因与语言专题有交叉而整体删除。 |
| `compose-multiplatform-patterns` | 按需保留 | Compose/KMP UI 参考，移动端项目选装。 |
| `configure-ecc` | 按需保留 | ECC 专用安装向导，依赖其完整 rules/commands/agents 与 Claude 交互工具；不作为通用安装器。 |
| `content-engine` | 按需保留 | 社媒内容生产与跨平台改编有独立价值，按写作任务选装。 |
| `content-hash-cache-pattern` | 可保留 | 基于内容哈希缓存设计有独立用途，保留。 |
| `context-budget` | 需修复 | 把文件总量和每工具约500 tokens当实际上下文开销，忽略按需加载；应明确粗估、记录真实启用范围，不能由缓存文件数推断消耗。 |
| `continuous-agent-loop` | 需修复 | 45行入口声明取代 autonomous-loops 却未包含其细节，并引用缺失 /quality-gate 与 /harness-audit；应合并细节/补前置依赖后成为唯一入口。 |
| `continuous-learning` | 按需保留 | v1 Stop-hook 学习方案有完整自身脚本，v2不是完全等价替代；与v2二选一启用，保留兼容参考。 |
| `continuous-learning-v2` | 需修复 | 自带hook/observer脚本，值得保留；文中多次声称hook 100% reliable 且多条slash命令未随仓库分发，需去除可靠性绝对保证并列完整安装依赖。 |
| `cost-aware-llm-pipeline` | 可保留 | LLM应用预算/重试/缓存设计，与代理会话模型路由不同，保留。 |
| `cpp-coding-standards` | 可保留 | C++ Core Guidelines 专题，适合原生代码工作，保留并按项目启用。 |
| `cpp-testing` | 可保留 | GoogleTest/CTest/覆盖率专题，与C++编码指南互补。 |
| `crosspost` | 按需保留 | 跨平台内容适配有独立价值，发布仍需各平台连接和用户明确授权。 |
| `customs-trade-compliance` | 按需保留 | 海关关税和贸易合规专题，保留参考；法规时效必须另行核查。 |
| `data-scraper-agent` | 需修复 | 抓取方案较完整，但把外部LLM免费额度/定时执行当默认能力；需标记费用时效、凭据和外部调度器前置条件，不自动启用定时发布。 |
| `database-migrations` | 可保留 | 跨数据库迁移/回滚/部署顺序有独立价值，保留。 |
| `deep-research` | 按需保留 | 研究方法有独立价值，但文中明确要求 Exa/Firecrawl MCP，配置后使用。 |
| `deployment-patterns` | 可保留 | CI/CD、健康检查、回滚的通用部署流程，保留。 |
| `design-system` | 需修复 | 缺YAML frontmatter；保留设计令牌和一致性审查价值，补元数据，声明 /design-system 是工作流触发说明。 |
| `django-patterns` | 按需保留 | Django/DRF 架构参考，按项目框架选装。 |
| `django-security` | 按需保留 | Django 安全专题补充通用 security-review，框架项目选装。 |
| `django-tdd` | 按需保留 | Django/DRF 测试专题，不能用通用TDD直接等价替换。 |
| `django-verification` | 按需保留 | Django 迁移/部署验收清单有独立价值，按框架选装。 |
| `dmux-workflows` | 需修复 | dmux/tmux 工作流有价值，但调用 scripts/orchestrate-worktrees.js 等未打包ECC脚本；需标明完整ECC依赖或替换为已安装工具。 |
| `docker-patterns` | 可保留 | 容器/Compose开发和安全参考，区别于发布流程，保留。 |
| `documentation-lookup` | 按需保留 | Context7 文档查询工作流，明确依赖 resolve-library-id/query-docs MCP；连接可用再启用。 |
| `e2e-testing` | 可保留 | Playwright测试工程结构、CI与不稳定测试处理，区别于临时浏览器操作，保留。 |
| `energy-procurement` | 按需保留 | 能源采购领域参考；按业务需求保留，价格/法规不视为已验证现状。 |
| `enterprise-agent-ops` | 可保留 | 长运行代理的可观测性与生命周期管理，不等同一次性任务委派，保留。 |
| `eval-harness` | 可保留 | 能力/回归eval设计，区别于编码代理横向benchmark，保留。 |
| `exa-search` | 按需保留 | Exa MCP 搜索操作参考，与通用 deep-research 方法互补，连接可用再启用。 |
| `fal-ai-media` | 按需保留 | fal.ai MCP/外部付费媒体服务操作参考，连接和账号权限可用再启用。 |
| `find-skills` | 需修复 | 多处安装步骤指向不存在的 /path/to/skill/scripts/install-skill.sh；本地同名副本也有此问题，不能靠覆盖修复，应核对真实安装命令。 |
| `flutter-dart-code-review` | 按需保留 | Flutter/Dart 专用评审检查，与通用 code-review 互补。 |
| `foundation-models-on-device` | 按需保留 | Apple FoundationModels/iOS 专题，按苹果平台项目选装。 |
| `frontend-patterns` | 可保留 | React/Next实现与性能模式，区别于视觉frontend-design，保留。 |
| `frontend-slides` | 可保留 | HTML演示文稿输出及STYLE_PRESETS文件完整，不与PPTX编辑技能等价。 |
| `golang-patterns` | 按需保留 | Go 语言参考，按项目语言选装。 |
| `golang-testing` | 按需保留 | Go table/fuzz/benchmark 测试参考，按项目语言选装。 |
| `inventory-demand-planning` | 按需保留 | 库存预测与补货领域参考，按业务需求选装。 |
| `investor-materials` | 按需保留 | 融资材料写作专题，与普通文章写作不同，按场景选装。 |
| `investor-outreach` | 按需保留 | 投资人沟通草稿专题，发送需用户授权；无使用证据不足以删除。 |
| `iterative-retrieval` | 可保留 | 逐步细化检索上下文的独立模式，可用于代理/RAG，保留。 |
| `java-coding-standards` | 按需保留 | Java/Spring 编码参考，按语言项目选装。 |
| `jpa-patterns` | 按需保留 | JPA/Hibernate 事务和查询专题，按持久层选装。 |
| `kotlin-coroutines-flows` | 按需保留 | Kotlin 协程/Flow 专题，按语言项目选装。 |
| `kotlin-exposed-patterns` | 按需保留 | Exposed ORM 专题，按技术栈选装。 |
| `kotlin-ktor-patterns` | 按需保留 | Ktor 服务端专题，按技术栈选装。 |
| `kotlin-patterns` | 按需保留 | Kotlin 语言参考，按语言项目选装。 |
| `kotlin-testing` | 按需保留 | Kotlin/Kotest/MockK 测试专题，按语言项目选装。 |
| `laravel-patterns` | 按需保留 | Laravel 架构专题，按框架选装。 |
| `laravel-security` | 按需保留 | Laravel 框架安全专题，与通用安全审查互补。 |
| `laravel-tdd` | 按需保留 | Laravel/PHPUnit/Pest 测试专题，按框架选装。 |
| `laravel-verification` | 需修复 | description 未加引号且含冒号空格，PyYAML 无法解析；应仅修YAML元数据，保留框架验收内容。 |
| `liquid-glass-design` | 按需保留 | Apple UI 专题，按 iOS/macOS 项目选装。 |
| `logistics-exception-management` | 按需保留 | 物流异常处置专题，按业务场景选装。 |
| `market-research` | 可保留 | 带来源的市场/竞品研究方法，和搜索工具操作说明互补，保留。 |
| `mcp-server-patterns` | 可保留 | MCP服务端基础模式并要求查询当前文档，保留作入口。 |
| `nanoclaw-repl` | 需修复 | 唯一用途是操作 scripts/claw.js，但仓库未分发该文件；标明需完整ECC安装/提供来源，独立技能复制后不可直接运行。 |
| `nextjs-turbopack` | 可保留 | Next构建系统专门参考，内容短且范围明确，按Web项目启用。 |
| `nutrient-document-processing` | 按需保留 | Nutrient DWS 外部 API 文档处理专题，需服务账号/API授权。 |
| `nuxt4-patterns` | 按需保留 | Nuxt 4/SSR 专题，按 Vue/Nuxt 项目选装。 |
| `perl-patterns` | 按需保留 | Perl 语言参考，按语言项目选装。 |
| `perl-security` | 按需保留 | Perl 安全专题，按语言项目选装。 |
| `perl-testing` | 按需保留 | Perl 测试专题，按语言项目选装。 |
| `plankton-code-quality` | 按需保留 | 明确需外部 Plankton hooks/linters；本仓库不含实现，只在完整安装后启用。 |
| `postgres-patterns` | 可保留 | PostgreSQL建模和查询优化专题，保留。 |
| `product-lens` | 需修复 | 缺YAML frontmatter；产品诊断/旅程审查有独立价值，应补触发元数据，并勿从仓库代码直接推断真实收入/留存。 |
| `production-scheduling` | 按需保留 | 生产排程领域参考，按制造业项目选装。 |
| `project-guidelines-example` | 建议删除 | 349行是其他具体项目的Next/FastAPI/Google Cloud部署示例和强制规则，不宜作为所有项目自动发现技能；有价值的模板应迁到docs/examples，通用规范由coding-standards/项目AGENTS.md覆盖。 |
| `prompt-optimizer` | 可保留 | ECC组件导向提示词优化有特定范围；和通用Plain Language重写有交叉但不应直接覆盖。 |
| `python-patterns` | 可保留 | Python类型、异常、迭代等语言参考，保留。 |
| `python-testing` | 可保留 | pytest fixture/参数化/mock测试参考，区别于通用TDD流程，保留。 |
| `pytorch-patterns` | 可保留 | PyTorch训练/数据/可复现实践有独立价值，保留。 |
| `quality-nonconformance` | 按需保留 | 质量不符合项调查专题，按业务选装；监管标准需实时核实。 |
| `ralphinho-rfc-pipeline` | 可保留 | RFC/DAG工作单元与合并队列方法，区别于执行器工具配置，保留。 |
| `regex-vs-llm-structured-text` | 可保留 | 结构化文本抽取的regex/LLM选择框架，保留。 |
| `returns-reverse-logistics` | 按需保留 | 退货逆向物流专题，按业务选装。 |
| `rules-distill` | 需修复 | 扫描脚本齐全但硬编码 ~/.claude/skills 和规则路径，项目级Copilot复制后扫描范围不符；增加显式目录或宿主检测说明。 |
| `rust-patterns` | 按需保留 | Rust 语言参考，按语言项目选装。 |
| `rust-testing` | 按需保留 | Rust 单元/集成/属性测试专题，按语言项目选装。 |
| `safety-guard` | 建议删除 | 仅69行说明，却宣称可拦截命令/冻结文件写入，仓库无任何PreToolUse hooks实现，造成保护已生效的错觉；应由宿主真实权限/项目AGENTS.md执行保护，或另写文档明确未实现后再留。 |
| `santa-method` | 按需保留 | 双独立审查方法有独立价值，但多代理成本较高；仅复杂/高风险且工具支持时启用。 |
| `search-first` | 需修复 | 研究先行方法可保留，调用 researcher agent 与 ~/.claude/settings.json/skills 的宿主假设需改为发现当前可用工具/来源。 |
| `security-review` | 可保留 | 通用认证/输入/秘密/支付安全审查，区别于Claude配置扫描，保留。 |
| `security-scan` | 按需保留 | 明确依赖 AgentShield 且审查 Claude 配置；不是通用源代码漏洞扫描器。 |
| `skill-comply` | 按需保留 | 自带测试/场景/评分脚本和依赖配置，但真实合规评测需外部模型调用/费用；按需安装。 |
| `skill-stocktake` | 需修复 | 缺name；扫描脚本只查Claude路径，与本仓库.github/skills复制用法不符；补元数据和显式审计路径，区分静态审计/实时验证/使用日志证据。 |
| `springboot-patterns` | 按需保留 | Spring Boot 架构专题，按框架选装。 |
| `springboot-security` | 按需保留 | Spring Security 安全专题，按框架选装。 |
| `springboot-tdd` | 按需保留 | Spring Boot/JUnit 测试专题，按框架选装。 |
| `springboot-verification` | 按需保留 | Spring Boot 构建安全/部署验收专题，按框架选装。 |
| `strategic-compact` | 需修复 | hooks调用 node .../suggest-compact.js，但随包只有 suggest-compact.sh；修为经核对的bash调用或补真实JS实现，保留手动压缩指导。 |
| `swift-actor-persistence` | 按需保留 | Swift actor 持久化专题，按语言项目选装。 |
| `swift-concurrency-6-2` | 按需保留 | Swift 6.2 并发专题，按编译器版本选装并核对当前官方行为。 |
| `swift-protocol-di-testing` | 按需保留 | Swift 协议/依赖注入测试专题，按语言项目选装。 |
| `swiftui-patterns` | 按需保留 | SwiftUI UI 专题，按平台选装。 |
| `tdd-workflow` | 可保留 | 单元/集成/E2E测试工程参考，与新导入的red-green纪律TDD会重叠；保留技术细节，限制同时触发。 |
| `team-builder` | 可保留 | 动态代理目录发现和人工组队，和DevFleet服务调度不同；保留，需实际代理文件与工具。 |
| `verification-loop` | 可保留 | 构建/静态检查/测试/安全验证顺序，与verification-before-completion证据纪律互补。 |
| `video-editing` | 按需保留 | 真实视频剪辑流程有独立价值，FFmpeg/Remotion与外部服务按实际工作流配置。 |
| `videodb` | 按需保留 | 含参考和 ws_listener.py，VideoDB 业务API工具依赖需安装并授权后使用。 |
| `visa-doc-translate` | 按需保留 | 签证材料双语排版场景独立，原始个人材料不可混入公共技能仓库。 |
| `x-api` | 需修复 | 全文被外层 ```yaml 代码围栏包住，frontmatter不能被发现；另 rate_limit_aware 在成功请求耗尽配额后会再次执行写请求，可能重复发帖；media v2/字符限制等声明需另查官方文档。 |

## 本次已执行与验证边界

- 新增24项有明确许可的本地技能快照，其中22项位于 `.github/skills`，2项位于 `optional-skills`；没有复制旧版缓存或同名副本。
- 修复9项元数据结构问题（包括 safety-guard 在确认移除前的临时禁用标记）、find-skills 的虚构安装脚本路径和 strategic-compact 的脚本名/解释器不匹配。
- 通过离线复现确认 X 示例会重放写请求，修复为只调用一次并返回原响应；没有调用真实 X API。
- 对缺失完整ECC命令/脚本、宿主工具映射、真实监控、采集覆盖范围、价格配额和上下文估算补充前提。它们仍不等于已经安装或实测的运行时能力。
- 同步脚本改为显式技能选择、默认预览、覆盖需明确参数、写入前预检冲突、拒绝链接/重叠根路径；保留目标独有文件，无删除代码。
- skill-sources.json 中24项内容保留原文，文本行尾统一为LF、二进制不变；新增许可文件已记录。原仓库内容的维护变更可从Git差异审查。
- 原127项初始分类仍保留在上表，供回溯；“需修复”不是说上表每项仍有同样的元数据错误，也不是声明全部外部服务已经验证。
- ECC上游固定提交 `d2ef2680594f9a17526a6e1a2e18b3d242c5d17b` 的完整技能源已取得并逐项比对。`ecc-upstream-comparison.json` 记录178个原跟踪文件的基线差异：25相同、147不同、6不在该上游。已合入61项完整技能快照，另2项择取修复；43项完整覆盖暂缓，19项有对应上游的本地修复和4项无对应上游的技能保留。详细依据见 `ecc-upstream-decisions.md`。
- 两个删除项已获用户明确许可并逐一移除。project-guidelines-example 的完整副本已另存 docs/examples，删除前已校验原文与副本的SHA-256一致。当前自动发现目录有147项技能，另有2项按需技能。

验证结果：12项离线检查全部通过，包括目录链接拒绝和父目录文件冲突的回归检查；目录链接测试在允许创建临时junction的环境执行。
