# ECC上游更新决定（2026-11-11）

固定来源：[affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code/tree/d2ef2680594f9a17526a6e1a2e18b3d242c5d17b/skills)。上游314项，只审查本仓库原127项，不自动新增其余技能。

- 61项按审读后的完整技能目录更新，保留许可证与哈希。
- 43项完整覆盖暂缓；其中Go/Python测试2项已人工择取明确示例修复，剩余配置或运行时验证仍暂缓。
- 19项有对应上游的本地修复保留；4项无对应上游保留。find-skills同时属于本地修复，总计20项本地修复已保护。
- 结构/快照验证不等于真实第三方服务、框架配置或每个附属脚本均测试通过。

## 已合入的61项上游快照

| 技能 | 审查依据 |
|---|---|
| `agent-eval` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `agent-harness-construction` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `agentic-engineering` | 纯新增工具传输/操作状态/文档内容三层判定及明确标成illustrative的示例，未知状态不重试写入；不引入外部执行依赖，原工作流保留。 |
| `ai-first-engineering` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `ai-regression-testing` | 正文只将成功/失败emoji替换为PASS/FAIL文字，测试逻辑未改；元数据补触发条件。 |
| `android-clean-architecture` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `api-design` | 将示例API密钥改为明确截断占位符，其他正文不变，元数据补REST设计触发条件。 |
| `architecture-decision-records` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `blueprint` | 压缩触发说明，保留not single-PR/just do it边界；正文只改ECC名称和示例路径，没有新增执行依赖。 |
| `click-path-audit` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `codebase-onboarding` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `compose-multiplatform-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `content-hash-cache-pattern` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `cpp-coding-standards` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `cpp-testing` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `database-migrations` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `deep-research` | 新增来源内容不可信及工具漂移边界，阻止来源授权外传/执行，未新增MCP依赖或改变研究步骤。 |
| `deployment-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `django-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `django-tdd` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `django-verification` | 除触发条件/metadata外仅把示例警告emoji改成WARNING，验收逻辑未改。 |
| `documentation-lookup` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `e2e-testing` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `enterprise-agent-ops` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `exa-search` | 新增结果不可信和实际工具名称/配额核验要求，既有Exa依赖未增加。 |
| `flutter-dart-code-review` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `foundation-models-on-device` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `frontend-patterns` | 用稳定refetch与最新fetcher/options引用修正inline函数导致的重复请求，并复制数组后排序避免修改输入；未引入新运行时库。 |
| `golang-testing` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `investor-materials` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `jpa-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `kotlin-coroutines-flows` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `kotlin-exposed-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `kotlin-ktor-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `kotlin-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `kotlin-testing` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `laravel-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `liquid-glass-design` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `nutrient-document-processing` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `nuxt4-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `perl-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `perl-testing` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `postgres-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `python-patterns` | get_value示例新增default_value参数，修复函数体使用未定义default_value，其他仅元数据。 |
| `pytorch-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `ralphinho-rfc-pipeline` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `regex-vs-llm-structured-text` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `rust-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `rust-testing` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `santa-method` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `security-review` | 修正Zod issues、避免宿主参数替换损坏SQL占位符，并移除CSP unsafe默认；声明按驱动选择占位符，未新增服务依赖。 附属cloud-infrastructure-security.md经逐行规范化核对，仅emoji标签及行尾空白变更，正文语义不变。 |
| `security-scan` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `springboot-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `springboot-security` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `springboot-tdd` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `springboot-verification` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `swift-actor-persistence` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `swift-concurrency-6-2` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `swift-protocol-di-testing` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `swiftui-patterns` | 已核对正文逐字未变；仅收窄/补充description触发条件及将origin归入metadata（如有），无新文件、执行命令或依赖。根LICENSE为MIT。 |
| `verification-loop` | 新增pipefail和完整消费输出的sed，避免隐藏检查失败/SIGPIPE；分离本地与目标验收并明确不授权外部写入。 |

## 完整覆盖暂缓（保留现有内容）

| 技能 | 原因 |
|---|---|
| `article-writing` | 移除独立声线提取并强制先调用仓库未分发brand-voice，需人工合并。 |
| `backend-patterns` | 移除原内存限流整段并改共享存储策略，虽方向合理但有行为/范围变化，保留本地并人工择取Zod issues修复。 |
| `bun-runtime` | 新增Bun1.4 Rust迁移、CLI参数、Vercel配置等当前事实，未核实对应官方文档，不直接覆盖。 |
| `carrier-relationship-management` | 正文未变、仅元数据改善，但该skill声明Apache-2.0而仓库根为MIT，目录无独立完整Apache许可/NOTICE；保留原版，先补齐适用再分发许可说明再合并。 |
| `claude-devfleet` | 补外部服务说明合理，但新增SECURITY.md引用未随skill打包；需人工合并该说明并处理文档路径。 |
| `clickhouse-io` | 换用@clickhouse/client并重写批量/流式API，属于SDK迁移，需实测对应版本与序列化格式后合并。 |
| `coding-standards` | 新增范围分工合理，但新增rules/common/coding-style.md依赖本库未分发；应人工择取sort/Zod小修并修链接。 |
| `configure-ecc` | 安装向导从367行到206行且大部分重写，需审核完整安装行为和缺失rules/agents依赖。 |
| `content-engine` | 新增brand-voice等内容流程依赖并大幅重构，仓库未提供对应技能，保留原版。 |
| `continuous-learning` | 新description强制禁用v1并称v2严格超集，但后文又说明v1仍受支持；会改变现有简易Stop-hook行为，保留。 |
| `cost-aware-llm-pipeline` | 更改Sonnet5/Opus4.8/Fable5/Mythos5具体模型和报价，未核实官方现价/可用模型，不直接覆盖。 |
| `crosspost` | 大幅改写分发流程并涉及新声线依赖，需人工合并避免隐含发布/授权变化。 |
| `customs-trade-compliance` | 正文未变、仅元数据改善，但该skill声明Apache-2.0而仓库根为MIT，目录无独立完整Apache许可/NOTICE；保留原版，先补齐适用再分发许可说明再合并。 |
| `django-security` | 新增python-magic/libmagic/filetype依赖且更改CSRF设置示例；需按目标环境核验安装与AJAX/表单配置，保留。 |
| `docker-patterns` | 新增约200行容器/Docker模式，范围显著扩大，未运行对应配置，待逐段验证。 |
| `energy-procurement` | 正文未变、仅元数据改善，但该skill声明Apache-2.0而仓库根为MIT，目录无独立完整Apache许可/NOTICE；保留原版，先补齐适用再分发许可说明再合并。 |
| `eval-harness` | 新增scripts/eval-harness.js和scripts/lib/eval-harness依赖及架构文档，未随该skill目录分发，不直接覆盖。 |
| `fal-ai-media` | 新增tasteforge-video关联技能未在本库分发；可人工合并工具漂移说明，保留原目录。 |
| `frontend-slides` | 上游增加动画/HTML/CSS及PPTX提取/PDF导出脚本，不能只凭SKILL正文仅元数据变更就认定可运行；附属文件需独立验证。 |
| `golang-patterns` | bytes.Clone修复池缓冲区别名有价值，但同时调整golangci-lint govet配置，未核验实际版本支持；建议人工择取明确bug修复。 |
| `inventory-demand-planning` | 正文未变、仅元数据改善，但该skill声明Apache-2.0而仓库根为MIT，目录无独立完整Apache许可/NOTICE；保留原版，先补齐适用再分发许可说明再合并。 |
| `investor-outreach` | 新增先调用brand-voice要求，而本库未分发该技能，保留原版。 |
| `iterative-retrieval` | 元数据改善但正文流图箭头被删，削弱迭代流向表达；无必要整目录覆盖，择取元数据。 |
| `java-coding-standards` | 从147行扩展到384行，新增大量Java版本/框架细节，需目标JDK版本核验。 |
| `laravel-security` | 从285行到950行的大幅重写，不能在未逐段验证框架设置和依赖时直接覆盖。 |
| `laravel-tdd` | 从283行到675行的大幅重写，测试工具/框架版本需核验。 |
| `logistics-exception-management` | 正文未变、仅元数据改善，但该skill声明Apache-2.0而仓库根为MIT，目录无独立完整Apache许可/NOTICE；保留原版，先补齐适用再分发许可说明再合并。 |
| `market-research` | 缺少整目录可安全覆盖的完整证据，保留现有内容，需人工审核附属文件及正文。 |
| `mcp-server-patterns` | 新增../../docs/capability-surface-selection.md在本仓库对应路径不存在；保留原版或人工补路由说明。 |
| `nextjs-turbopack` | 新增Next16 proxy.ts迁移及middleware重命名会破坏执行的强断言，需按目标Next版本查官方行为后合并。 |
| `perl-security` | 删除两个perlcritic策略，未核实对应插件/版本及替代策略，不能把删策略直接当安全改善。 |
| `plankton-code-quality` | 新增约96行且依赖外部hooks/治理行为，目录内无hook实现；需完整安装验证。 |
| `production-scheduling` | 正文未变、仅元数据改善，但该skill声明Apache-2.0而仓库根为MIT，目录无独立完整Apache许可/NOTICE；保留原版，先补齐适用再分发许可说明再合并。 |
| `prompt-optimizer` | 新增Quarkus/Java reviewer依赖并改具体模型推荐至Sonnet5/Opus5，未核实可用工具/模型，不覆盖。 |
| `python-testing` | FastAPI异步fixture修复有价值，但新增pytest_asyncio/asgi-lifespan依赖，需要实测应用lifespan与测试版本后人工合并。 |
| `quality-nonconformance` | 正文未变、仅元数据改善，但该skill声明Apache-2.0而仓库根为MIT，目录无独立完整Apache许可/NOTICE；保留原版，先补齐适用再分发许可说明再合并。 |
| `returns-reverse-logistics` | 正文未变、仅元数据改善，但该skill声明Apache-2.0而仓库根为MIT，目录无独立完整Apache许可/NOTICE；保留原版，先补齐适用再分发许可说明再合并。 |
| `skill-comply` | SKILL虽仅元数据改动，但附属脚本与测试也变更且新增测试；整目录覆盖需要独立运行/依赖审查，不凭正文元数据放行。 |
| `tdd-workflow` | 新增约195行合同/测试执行方式，工作流范围显著改变，需避免与已导入Superpowers TDD产生冲突后人工合并。 |
| `team-builder` | 新增强依赖claude agents命令和输出解析，而用户主要用Copilot/Codex；需宿主兼容后人工合并。 |
| `video-editing` | 新增Fusion二进制/配置/安装器资源及来源provenance，需先核验第三方许可与安装副作用，保留。 |
| `videodb` | 修改监听器路径为CLAUDE_SKILL_DIR并改多个参考文件；需要非Claude宿主路径及附属脚本单独验证。 |
| `visa-doc-translate` | 新description增加certified-style翻译表述，不能误示具认证效力；建议人工择取触发条件并明确非官方认证。 |

## 两项人工择取

- golang-patterns：合入缓冲池别名修复，不合入尚未核验的govet配置变更。
- python-testing：合入FastAPI异步fixture及lifespan示例，列明新增依赖；尚未在真实应用上运行验证。

## 后续已批准移除

用户明确同意后，已移除 safety-guard 和 project-guidelines-example 的技能入口；project-guidelines-example 完整内容保留在 docs/examples。以上上游审查分类为移除前的127项基线分类，便于追溯。
