## [2026-12-08] lint | 全库健康巡检与修复（死链 13→0、孤岛 1→0）
- **变更**: ① **新建 5 个缺失页面**：[[Idempotency]]、[[RBAC]]、[[Wikilink]]、[[uniapp]]（Concepts）/[[Comet]]（Entities），修复 13 处真实死链；② **修复大小写死链 2 处**：[[ChatCompletionsAPI]]、[[摘要-responses-api-vs-chat-completions]] 中 [[ResponsesAPI]]→[[ResponsesApi]]（匹配既有 concepts/ResponsesApi.md，修正源文件回写大写导致的漂移）；③ **修复孤儿页面 1 处**：[[摘要-追番]] 补充关联连接并与 [[AI漫剧工作流]] 双向互引；④ **index.md 注册** 5 个新建页面
- **冲突**: 8 处待裁决知识冲突（[[AI数学证明]]/[[Embeddings]]/[[GrillMe]]/[[HandyBot]]/[[LightVela]]/[[Manus]]/[[PaiCLI]]/[[小豆]]）无新增证据，维持并列保留，待用户裁决
- **校验**: 修复后复跑 lint 脚本，死链 13→0、孤岛 1→0，索引一致性保持 100%（3197+5 页全部注册）
- **遗留**: [[Hooks]] 页 shell 代码示例中的双链测试语法被正则误匹配，属工具误报非真实死链，页面内容保持原样

## [2026-12-04] ingest | 全量扫描 raw/ 处理 2 篇 01-articles（QwenPaw 常驻Agent / Stickman 视频导演Skill）
- **变更**: 新增 Sources (2): [[摘要-qwenpaw常驻agent]]、[[摘要-stickman-video-director]]; 新增 Entities (3): [[QwenPaw]]（AgentScope团队开源常驻Agent，原名CoPaw，38.5K+Star，18渠道+文件式记忆+内置QwenPaw Local）、[[ReMe]]（Markdown记忆索引器，AST标题递归切+行号溯源）、[[StickmanVideoDirector]]（开源视频导演Skill，MIT/9650Star，18款画风两引擎）；新增 Concepts (1): [[文件式记忆]]（记忆存Markdown三层文件，人可审计机可检索）; 增量合并 (3): [[AgentScope]]（+QwenPaw出自该团队章节）、[[冰河]]（+2026-12-04 QwenPaw解读章节与来源）、[[沉默王二]]（+2026-12-04 Stickman视频导演Skill介绍章节与来源）; 更新 [[index.md]]（Sources +2 / Entities +3 / Concepts +1 / 更新 3 页）
- **冲突**: 无。[[文件式记忆]]与既有 [[AgentMemory]]/[[ProcedureMemory]] 为互补形态（文件式落地 vs 记忆分层/过程记忆），已互链；QwenPaw 安全回退细节与 [[沙箱]] 既有"沙箱非绝对边界"论断一致，无矛盾
- **死链预防**: Karpathy LLM Wiki/Wikilink/Obsidian/llama.cpp/Whisper/FFmpeg/@napi-rs-canvas 等无独立页概念纯文本标注或指向既有页；新建页全部指向已存在页面或本批新建页
- **归档**: 2 个源文件移动至 raw/09-archive/，raw/01-articles/ 清空


## [2026-12-03] ingest | 全量扫描 raw/ 处理 5 篇 01-articles（GenericAgent / Token鉴权7方案 / Octop程序汪版 / Doris重复 / SSE重复）
- **变更**: 新增 Sources (3): [[摘要-genericagent三千行自进化agent]]、[[摘要-微服务token鉴权7种方案]]、[[摘要-octop开源版workbuddy-程序汪]]; 新增 Entities (1): [[GenericAgent]]（MIT 14.5K+ Star 极简自进化 Agent，核心三千行/九工具/技能固化）; 新增 Concepts (5): [[Skill固化]]（执行路径固化为 Skill 二次直接调用）、[[Token鉴权]]（七种形态与选型）、[[JWEToken]]（Payload 加密，金融级）、[[双向TLS]]（零信任 mTLS）、[[API网关统一鉴权]]（GlobalFilter 响应式集中校验）; 增量合并 (1): [[Octop]]（+程序汪 12-02 技术架构/部署/短板章节：多用户专家体系、octop-harness/gateway/memory/browser 单进程、IM 全通道、Docker/Helm、beta 短板）; 更新 [[index.md]]（Sources +3 / Entities +1 / Concepts +5 / 更新 1 页）
- **重复处理**: ①`SpringBoot+Doris Stream Load 海量数据实时更新方案！.md` 与 2026-11-14 已摄入的 [[摘要-doris-streamload海量数据实时更新]]/[[Doris]] 为同一 CSDN 文章重复剪藏，不重复建页直接归档；②`2026-12-02 - 你还在使用 WebSocket 实现实时消息推送吗？.md`（小哈学Java）与已摄入的 [[摘要-sse-websocket服务端推送选型]]（IT码徒，同掘金源 juejin.cn/post/7325730345840066612）为同一文章重复剪藏，[[SSE]] 已覆盖浏览器 API 与选型，不重复建页直接归档
- **冲突**: 无。Octop 两篇（锋哥 11-12 产品视角 / 程序汪 12-02 架构视角）为同产品不同侧面，已分节并存互链
- **死链预防**: 新页面全部指向已存在页面或本批新建页；复旦知识工场实验室/SannySoft/reCAPTCHA/Anthropic 等无独立页概念纯文本标注
- **归档**: 5 个源文件移动至 raw/09-archive/，raw/01-articles/ 清空


## [2026-11-26] ingest | 全量扫描 raw/ 处理 3 个文件（JD-hotkey 接入实操 / 分布式定时任务选型 / oh-my-pi）
- **变更**: 新增 Sources (3): [[摘要-jd-hotkey接入实操-程序汪]]、[[摘要-分布式定时任务框架选型]]、[[摘要-oh-my-pi-ide级终端agent]]; 新增 Entities (4): [[ElasticJob]]（当当 E-Job，Zookeeper+Curator 协调/数据分片/失效转移）、[[TBSchedule]]（阿里早期，Timer 非线程池/作业单一/文档缺失）、[[Saturn]]（唯品会基于 elastic-job v1，可部署 Docker）、[[OhMyPi]]（Stencil Labs 基于 Pi fork 的 IDE 级终端代理，31 工具/14 LSP/28 DAP）；新增 Concepts (5): [[分布式任务调度框架]]（DB 派 vs Zookeeper 派）、[[缓存击穿]]、[[LSP]]、[[DAP]]、[[AI编程]]; 增量合并既有页 (5): [[JD-hotkey]]（+程序汪接入实操章节）、[[Pi]]（+OhMyPi fork 章节）、[[MarioZechner]]（+OhMyPi fork）、[[XXL-JOB]]（+ElasticJob 对照）、[[Quartz]]（+ElasticJob 对照）; 更新 [[index.md]]（Sources +3 / Entities +4 / Concepts +5 / 更新 5 页）
- **重复处理**: `2026-11-25 - 为什么越来越多人用 JD-hotkey？.md`（程序汪）与已摄入的 [[摘要-jd-hotkey热key探测]]（苏三）为同主题不同作者/不同视角的两篇——非重复剪藏，原理视角（"探测不是缓存"）已由苏三篇覆盖，本次程序汪篇贡献接入实操（四组件/初始化代码/规则 JSON/JdHotKeyStore 四方法/六条注意点），新建独立来源页并双向互链，[[JD-hotkey]] 追加实操章节
- **冲突**: 无硬性知识冲突。[[Pi]]（极简 4 原语）与 [[OhMyPi]]（重装 31 工具 + LSP/DAP 的 IDE 路线）为上游/fork 的哲学对照，已分节注明非竞争替代
- **死链预防**: X-Job/expectfly/Stencil Labs/can1357/Grok/Anthropic/OpenAI/VS Code/bun 安装脚本等无独立页概念全部纯文本标注；新建页全部指向已存在页面或本批新建页面（LSP 页原引用 [[VSCode]] 已确认无该页，改为纯文本 VS Code）
- **归档**: 3 个源文件移动至 raw/09-archive/，raw/01-articles/ 清空


- **变更**: 新增 Sources (2): [[摘要-做自己的skill小白教程]], [[摘要-为什么越来越多人用playwright]]; 新增 Entities (2): [[Humanizer]]（blader 的英文原版去 AI 味 Skill，约 7 万 Star/6 种 AI 腔，作为个人 Skill 定制底子）, [[Playwright]]（微软 2020 现代 Web 自动化工具：WebSocket+CDP 架构代差/自动等待/BrowserContext 隔离/Trace Viewer）; 新增 Concepts (2): [[个人Skill定制七步法]]（选高频→找底子→提炼个人标准→边改边教→整理成 Skill→盲评→迭代，含 SkillsBench 实证）, [[自动等待]]（可操作性检查 + Web-first 断言，flaky test 根治方案）; 增量合并既有页 (8): [[Kiro]]（+Kiro Crew 开源 Agent 工作台形态章节）, [[SkillCreator]]（+定制个人 Skill 用法与保留署名/协议）, [[秋芝2046]]（+Skill 定制教程来源）, [[苏三]]（+Playwright 来源与章节）, [[HumanizerZh]]（+英文原版互链）, [[去AI味]]（+个人风格清单路径与"用规律替代禁令"）, [[Skill]]（+个人定制方法论关联）, [[摘要-rbac权限系统设计]]（+重复剪藏第二来源与注记）; 更新 [[index.md]]（Sources +2 / Entities +2 / Concepts +2 / 更新 8 页）
- **重复处理**: `2026-11-24 - 万能通用！权限系统就该这么设计.md`（公众号「Java学习者社区」转载，同源自 segmentfault）与 2026-11-11 已摄入的 [[摘要-rbac权限系统设计]]（sources 指向 `raw/09-archive/万能通用！权限系统就该这么设计.md`）为同一篇文章的重复剪藏——章节结构与正文逐节一致，仅转载账号与发布时间不同。**不重复建页**，仅在既有来源页 sources 补入第二路径并加注记；源文件已带日期前缀，与归档中无前缀原稿不冲突，直接归档
- **冲突**: 无硬性知识冲突。两处口径说明：① [[Kiro]] 既有页讲"Spec 驱动 AI 编程工具"（2026-10-21），本次 Kiro Crew 为"开源 Agent 工作台"形态，同品牌不同定位，分节并存未覆盖；② [[Humanizer]]（blader 英文原版）与 [[HumanizerZh]]（op7418 中文版）为原版/移植版关系，非竞争替代，已互链
- **死链预防**: Selenium / CDP / Appium / SkillsBench / GLM-5 / 亚马逊云科技 Agent 云服务工具包等无独立页概念全部纯文本标注；新页全部指向已存在页面或本批新建页面
- **校验**: lint 复跑 —— 总页面 3134，孤岛 0 / 死链 0 / frontmatter sources 指向 raw 缺失 0，健康度 100.0%；同名 stem 歧义 8 组（较上轮 +1：LlamaParse，历史遗留 concepts/entities 双页，非本批引入）
- **归档**: 3 个源文件移动至 raw/09-archive/（权限篇源文件本就带日期前缀，与归档中无前缀原稿不冲突，直接移动），raw/01-articles/ 清空

## [2026-11-17] ingest | 全量扫描 raw/ 处理 3 个文件（Hera 日志平台 + 两笔摄入中断残留收尾：OnlyOffice 同名异文 / PostgreSQL 选型文）
- **变更**: 新增 Sources (1): [[摘要-springboot集成hera日志平台]]; 新增 Entities (1): [[Hera]]（面向分布式系统的日志平台：Agent 无侵入采集 + 业务标签聚合、X-Hera-Trace-Id 全链路串联、ES/HDFS 分级存储省 60%、排障 2 小时→15 分钟）; 增量合并既有页 (11): [[SpringBoot]]（+Hera 日志平台集成章节）, [[ELK日志系统]]（+与 Hera 对照章节）, [[可观测性]]（+日志支柱工程化落地案例）, [[distributed-tracing]]（+请求头透传式日志串联实践）, [[ThreadLocal]]（+日志字段注入场景）, [[OnlyOffice]]（+2026-11-17 同名异文章节：选型/版本三条线/开发者四能力/SpringBoot 私有化实战）, [[document-key机制]]（+"文件 ID+版本号"key 策略与原子落盘）, [[PostgreSQL]]（+AI 时代选型论点章节：排名数据/扩展盘点/同库实务）, [[pgvector]]（+使用姿势与验证方法论）, [[混合检索]]（+PostgreSQL 同库混合检索三件套）, [[苏三]]（+OnlyOffice 同名异文来源与时间线）; 更新 [[index.md]]（Sources +3 / Entities +1 / 更新 11 页）
- **残留收尾**: 发现两笔"来源页已建但收尾中断"的半途摄入——① [[摘要-onlyoffice私有化与springboot接入实战]]（页面完好，但宣称"已并入"的 [[OnlyOffice]]/[[document-key机制]] 实际无新内容，index/log/归档全缺）；② [[摘要-放弃mysql转用postgresql]]（同样宣称已并入 [[PostgreSQL]]/[[pgvector]]/[[混合检索]] 实际未落地，index/log/归档全缺）。本次逐一补全合并、注册与归档；初判"PostgreSQL 篇为重复剪藏"经归档核对纠正为残留收尾（归档中无同名文件，SHA256 比对目标不存在），误加的重复剪藏记录已即时撤回
- **冲突**: 无硬性知识冲突。三处口径说明：① [[ELK日志系统]] 通用采集检索链路与 Hera 业务标签聚合为互补定位（通用底座 vs 业务视角），已分节对照；② [[pgvector]] 既有 HNSW 实践与新增"近似索引过滤后可能不足 LIMIT 条数 + 0.8.0 迭代索引扫描默认关闭"为同主题工程细节补充；③ [[混合检索]] 既有 ES 双路 KNN/BM25 权重加权与新增 RRF 名次融合为两种并存融合姿势，已分节注明量纲敏感性差异
- **死链预防**: HDFS/SLF4J/Logback/UserContext/HeraCustomFieldProvider/pg_search/PostGIS/Supabase/Neon 等无独立页概念全部纯文本标注；「终码一生」按既有惯例不建实体页
- **顺手修复**: [[苏三]] sources 中一条历史遗留路径（"raw/01-articles/Coze 下线了，开源版 WorkBuddy 来了.md"）修正为 raw/09-archive/ 实际归档路径
- **校验**: lint 复跑 —— 总页面 3082（较上轮 +4：Hera 来源页/实体页 + 两笔残留来源页补注册），孤岛 0 / 死链 0 / frontmatter sources 指向 raw 缺失 0，健康度 100.0%（7 组同名 stem 为已知待人工消歧项，本轮未新增）
- **归档**: 3 个源文件已移动至 raw/09-archive/（保留原文件名与 assets 目录惯例——图片留在根 assets/），raw/01-articles/ 清空

## [2026-11-11] synthesis | 固化：OpenSpec apply 后上下文耗尽的交接与新窗口重建流程
- **变更**: 新增 [[openspec-context-handoff-after-apply]]（Syntheses）；更新 [[index.md]]（Syntheses 注册）
- **内容**: 针对"200k 窗口跑完 /opsx:apply 后还要改业务、只能靠压缩且易跑偏"的场景，归纳为：①压缩跑偏的三条机制（自主摘要/摘要的摘要累积失真/不可审计）与 40% 利用率口径；②底层模型对接 [[checkpoint-rebuild]]（checkpoint 写盘 + rebuild 新窗口）；③三会话切分（规划 / 实现即弃 / 业务变更）；④apply 前约定逐项叫停 + 每 3 项写 handoff；⑤handoff.md 五要素模板（职责地图/决策理由/未完成/切入点/行为映射）；⑥新窗口"只读复述校验"闸门；⑦token 战术清单（禁回显代码/结构地图/子代理探索/改动超 4 文件即拆 change）；⑧压缩的合理边界与 [[SessionStart]]/[[PreCompact]] hook 机制化
- **关联**: 复用并交叉引用 [[openspec-matt-skills-execution-workflow]]（叫停机制）、[[openspec-archive-modify-and-token-tradeoff]]（delta 变更与 spec rot）、[[openspec-brownfield-usage-guide]]、[[delta-spec]]、[[ContextRot]]、[[长上下文陷阱]]、[[交接单]]
- **冲突**: 无。与 [[openspec-archive-modify-and-token-tradeoff]] 中"Plan 与 Execute 分 Session"结论一致，本文将其细化到 apply 后交接的具体操作层，属补充而非修正
- **校验**: lint 复跑 —— 总页面 3056，孤岛 0 / 死链 0 / frontmatter sources 缺失 0，健康度 100.0%（7 组同名 stem 为已知待人工消歧项）

## [2026-11-12] ingest | 全量扫描 raw/ 处理 1 篇 01-articles 文章（Coze 企业版下线与 BISHENG 开源企业级 Agent 平台）
- **变更**: 新增 Sources (1): [[摘要-coze下线开源workbuddy]]; 新增 Entities (2): [[BISHENG]]（BISHENG 团队维护的开源企业级 Agent 平台，支持私有化部署，企业可把模型/知识库/工作流放到自己管理的环境；Docker Compose v3.0.0 部署、build 应用、桌面端 Chat/Work 双模式、Vibe 应用托管、模型/用量/积分/审计统一管理）, [[DSHDesktop]]（BISHENG 团队开源桌面 Agent 基础产品，93 万+ 下载量，BISHENG 桌面端的改造基础，可自配 DeepSeek 等模型 API Key 独立使用）; 增量合并既有页 (3): [[Coze]]（+2026-10-29 企业版下线公告与时间表、对已把业务放上去的企业影响）, [[WorkBuddy]]（+被类比为 BISHENG 桌面端对标物的背景注记）, [[苏三]]（+《Coze 下线了，开源版 WorkBuddy 来了》来源）; 更新 [[index.md]]（Sources +1 / Entities +2 / 更新 3 页）
- **冲突**: 无
- **校验**: 3 个新页面（1 Source / 2 Entity）frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块核查通过；双向补链（[[摘要-coze下线开源workbuddy]] ↔ [[BISHENG]]/[[DSHDesktop]]/[[Coze]]/[[WorkBuddy]]/[[苏三]]）；OrbStack 无独立实体页按惯例纯文本标注
- **归档**: 源文件已移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）

## [2026-11-16] lint | 全库健康巡检（只读）
- **机械检查**: lint_wiki.py —— 总页面 3078，孤岛 0 / 死链 0 / frontmatter sources 缺失 0，健康度 100.0%；同名 stem 歧义 7 组（AgentMemory/FDE/FRP/HarnessEngineering/LoRA/React/SpringEvent，concepts 与 entities 两层同名，历史遗留待人工消歧）
- **索引一致性**: 临时脚本比对初报 10 页未注册，经 grep 人工核验全部已在 index.md 注册（脚本贪婪正则被嵌套双链干扰，假阳性排除）——实际 0 未注册 0 缺失，索引全同步
- **认知冲突审查**: 19 个页面含 `## 知识冲突` 区块——11 处已解决/已裁决/历史记录；8 处未解决待决策：[[Manus]]、[[小豆]]、[[Seedance]]、[[LightVela]]、[[HandyBot]]、[[GrillMe]]（已记录-待决策）、[[Embeddings]]、[[AI数学证明]]
- **行动**: 待用户确认是否消歧 stem / 推演 8 处未解决冲突

## [2026-11-16] ingest | 二批摄入 3 个文件（Kafka 高水位/LeaderEpoch + MemoraX Code 记忆系统 + DeepSeek 全家桶量子位版）
- **变更**: 新增 Sources (2): [[摘要-kafka高水位与leaderepoch]], [[摘要-memoraxcode-agent记忆系统]]; 新增 Concepts (2): [[LeaderEpoch]]（KIP-101 副本截断机制：epoch+startOffset 权威位置取代滞后 HW，不丢不分叉）, [[ProcedureMemory]]（过程记忆：历史轨迹提取可复用分析/执行/验证步骤）; 新增 Entities (1): [[MemoraXCode]]（Coding Agent 长期记忆系统：本地+云端双层/按意图检索/可学习框架，AML Coding Track 62 分第一）; 增量合并既有页 (7): [[Kafka]]（+HW/LEO/LeaderEpoch 副本一致性章节）, [[小哈]]（+高水位一文）, [[冰河]]（+MemoraX 解读）, [[AgentMemory]]（+Coding Agent 记忆路线：双层/可学习框架/按意图召回）, [[Mem0]]（+MemoraXCode 同域对照）, [[DeepSeek-V4.1-Flash]]（+量子位版工具 API 定价：ASR 0.39 元/小时五折/TTS 1.5 元/万字符/OCR 1.5 元/千页）, [[DeepSeek]]（经 [[摘要-deepseek全家桶api开放]] 第二来源间接增补）; 更新 [[index.md]]（Sources +2 / Concepts +2 / Entities +1 / 更新 7 页）
- **重复处理**: `突发！DeepSeek开放全家桶API：官方App功能均可自由组合调用.md`（量子位，码农学习联盟转载 2026-11-16）与 2026-11-16 已摄入的程序员追风版（转新智元 11-14）为**同一事件的第二篇报道**（核心事实约七成重叠：1:1 复刻 App/独立五接口/chat-demo）——**不重复建页**，增量信息（工具 API 定价明细、Search/Fetch 10-17→本次的演进视角、ASR/TTS 首次开放背景）合并进 [[摘要-deepseek全家桶api开放]] 与 [[DeepSeek-V4.1-Flash]]，raw 路径补入两页 sources 后归档
- **冲突**: 无硬性知识冲突。三处口径说明：① [[Kafka]] 既有副本内容讲 ISR 可靠性配置（怎么做），本次高水位篇贡献"为什么旧截断机制会丢数据/分叉 + LeaderEpoch 如何救"的机制演进视角（为什么），互为补充已分节并互链；② [[AgentMemory]] 既有分类（三型/存储形态/生命周期）为通用框架，MemoraX 贡献 Coding Agent 场景的具体路线实现，增量无矛盾；③ MemoraX 的"5 元/千次"Search/Fetch 计费与 [[DeepSeek-V4.1-Flash]] 页既有"2026-11-01 起按次收费"记录完全一致，无冲突
- **死链预防**: AML（Agent Memory Leaderboard）、Claude Mem、GPT-Transcribe、Google Cloud 语音等无独立页概念全部纯文本标注
- **校验**: lint 复跑 —— 孤岛 0 / 死链 0 / frontmatter sources 缺失 0，健康度 100.0%（7 组同名 stem 为已知待人工消歧项，本轮未新增）
- **归档**: 3 个源文件已移动至 raw/09-archive/（保留原文件名与 assets 目录，raw/01-articles/ 清空）

## [2026-11-16] ingest | 全量扫描 raw/ 摄入 9 篇 01-articles 文章（SpringBatch+Quartz / Doris StreamLoad / Magpie 深评 / DeepSeek 全家桶 API / FlowMQ / RuoYi Office / CoT 思维链 / Octop / DSH 官方点名插件）
- **变更**: 新增 Sources (9): [[摘要-springbatch-quartz定时批量任务]], [[摘要-doris-streamload海量数据实时更新]], [[摘要-为什么越来越多人用magpie-苏三]], [[摘要-deepseek全家桶api开放]], [[摘要-flowmq-kafka低成本存储无感扩容]], [[摘要-ruoyi-office一体化办公平台]], [[摘要-cot思维链与deepseek-harness]], [[摘要-octop开源版workbuddy]], [[摘要-dsh官方点名4个神级插件]]; 新增 Entities (5): [[SpringBatch]]（Spring 批处理框架 Job/Step/Chunk + 与 Quartz 重试闭环）, [[Doris]]（Apache Doris OLAP + Stream Load HTTP 导入）, [[FlowMQ]]（C++ 统一消息系统、存算分离 S3/RLog 双后端、Flexible Quorum 4-3-2）, [[RuoYiOffice]]（若依生态办公一体化平台、16 子系统、BPM 双设计器）, [[Octop]]（腾讯云开源自部署 AI 助手"开源版 WorkBuddy"）; 增量合并既有页 (17): [[Magpie]]（+苏三结构差异/订阅池化/脱敏/实战章节）, [[CCSwitch]]（+定位差异"改路标 vs 修路口"）, [[DeepSeek]]（+全家桶 API 开放）, [[DeepSeek-V4.1-Flash]]（+全家桶 API 能力）, [[DeepSeekHarness]]（+官方点名插件与生态规模）, [[Quartz]]（+SpringBatch 整合模式）, [[Kafka]]（+架构局限与 FlowMQ 对照）, [[CoT]]（+底层原理与 DSH 工程实现）, [[插件生态]]（+官方点名机制与规模）, [[RuoYi]]（+RuoYiOffice 关联）, [[WorkBuddy]]（+Octop 对照）, [[锋哥]]/[[沉默王二]]/[[程序员追风]]/[[小哈]]/[[程序汪]]/[[苏三]]（+来源）; 更新 [[index.md]]（Sources +9 / Entities +5 / 更新 17 页）
- **重复处理**: 无重复剪藏——Magpie 篇（苏三 11-15）与已摄入的程序汪篇（11-03）为不同作者不同文章（视角互补：程序汪写"写回事故→转向"，苏三写"结构差异+原理+实战"），增量合并而非跳过
- **冲突**: 无硬性知识冲突。三处口径说明：① [[Kafka]] 既有内容聚焦 ISR/KRaft 经典架构与可靠性三板斧，FlowMQ 篇贡献的是"该架构在大规模场景的结构性成本/扩展局限"视角与第三方对照，已分节并存并在 Kafka 页注明旧条目为通用描述；② [[Magpie]] 既有内容来自程序汪篇（调度细节+写回安全），苏三篇补充结构差异/订阅发现/脱敏/Profile，同一工具不同侧面，增量合并无矛盾；③ [[CoT]] 既有定义偏提示工程选型（与 ReAct/Plan/Refine 对比），新篇贡献"草稿纸原理 + Harness 工程实现（reasoning 块/签名/推理等级）"，由提示技巧扩展到运行时机制，属同一概念的两个层次
- **死链预防**: Playwright/FFmpeg/paiwarp-dsh/Redpanda/AMQP/SQLite/Spring Cloud Alibaba 等无独立页概念全部纯文本标注；首次写入时误将 Magpie 页"关联连接"标题吞掉已即时修复
- **校验**: lint 复跑 —— 总页面 3073（较上轮 +17），孤岛 0 / 死链 0 / frontmatter sources 缺失 0，健康度 100.0%（7 组同名 stem 为已知待人工消歧项，本轮未新增）
- **归档**: 9 个源文件移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）

## [2026-11-11] query | 固化：全 AI 开发前后端分离项目指南（用户确认保存）
- **输出**: 新增 [[全ai开发前后端分离项目指南]]（Syntheses）；更新 [[index.md]]（Syntheses 注册）；内容覆盖 Harness 选型/AGENTS.md 地基/规范驱动三工具/六阶段 Skill 清单/7 步工作流/三条终审边界/最小起步 6 件套；lint 复跑 0 死链 0 孤岛

## [2026-11-11] query | 前后端分离项目 0→1 全 AI 开发：工具、规范层与分阶段技能清单
- **输出**: 引用 [[摘要-springboot4-security7-vue3-best-practice]], [[摘要-superpowers-openspec-speckit对比]], [[摘要-OpenSpec规范驱动AI编程框架]], [[摘要-spec-superflow-融合工作流]], [[摘要-再见吧-codex]], [[摘要-claude-code-实战防搞炸]], [[摘要-codex-从原理到-java落地]], [[摘要-codex必装skill推荐]], [[harness-architecture-comparison]], [[Skill]], [[CLAUDE-md]], [[无感刷新Token]]; 即时回答未保存

## [2026-11-11] query | 程序汪 AI 漫剧项目：方法（九阶段/四步流水线）与 7 个开发 Skill 梳理
- **输出**: 引用 [[摘要-程序汪-ai漫剧平台项目]], [[AI漫剧创作平台]], [[AI漫剧工作流]], [[AIXTV]], [[程序汪]]; 即时回答未保存

## [2026-11-04] query | MQ 选型：Kafka vs RocketMQ 何时选谁
- **输出**: 引用 [[Kafka]], [[RocketMQ]], [[message-queue]], [[摘要-4种消息队列如何选型]]; 即时回答未保存

## [2026-11-11] ingest | 全量扫描 raw/ 处理 4 个文件（RBAC 权限系统 / AI 时代职业发展调研 / Claude 桌面全攻略 / Paperclip 转载）
- **变更**: 新增 Sources (3): [[摘要-rbac权限系统设计]], [[摘要-ai时代从业者职业发展调研]], [[摘要-claude桌面app全攻略]]; 新增 Concepts (1): [[NestedSession]]（嵌套会话：父会话拆多个可见子会话并行后汇总，过程透明可干预，趋势取代 Sub Agent）; 增量合并既有页 (10): [[rbac]]（+RBAC0/1/2/3 四模型与用户组）, [[SpringSecurity]]（+RBAC→JWT 全链路：JwtUser/JwtTokenUtil/Filter/JSON 登录/BCrypt/数据库认证）, [[JWT]]（+Spring Security 集成要点）, [[小哈]]（+权限系统来源）, [[FDE]]（+中美量化对比、Echo/Delta 分类、结果负责制、人的核心价值上移）, [[personal-ai-agent]]（+未来产研架构：1 负责人 + 数十 Agent）, [[ClaudeCode]]（+桌面端完全体全攻略 18 条要点章节）, [[CLAUDE-md]]（+AGENTS.md 推荐/200 行限制/全局与隐藏记忆/与 Chat-Cowork 隔离）, [[技术爬爬虾]]（+Claude 桌面攻略来源）, [[Paperclip]]（+IT码徒转载来源路径）; 更新 [[index.md]]（Sources +3 / Concepts +1 / 更新 10 页）
- **重复处理**: `开源项目｜100k+Star！GitHub爆火的多智能体神器...md`（IT码徒 2026-11-10）为 2026-10-30 已摄入 Paperclip 文章的同内容转载——**不重复建页**，仅将路径补入 [[Paperclip]] 的 sources 作为第二来源并归档
- **冲突**: 无硬性知识冲突。三处口径说明：① [[rbac]] 既有内容偏向企业级"用户组+功能权限"主干与权限编码规范，本次补的是经典 RBAC0/1/2/3 模型层级，属同一模型的基础理论与企业实践分层，已分节并存；② [[SpringSecurity]] 既有为 Security 7 新特性与前后端分离要点，本次补的是训练型完整链路（JwtUser/JwtTokenUtil/JSON 登录），细节互补无矛盾；③ [[ClaudeCode]] 已有 2026-10-20 桌面版 v2 章节（嵌套会话/三态侧边栏/Worktree//btw），本次 11-10 全攻略覆盖更完整的桌面端能力（三模式/云端环境/Design/Artifacts/Project），已在页内新增独立章节并互链，不覆盖旧内容
- **校验**: 4 个新页面（3 Sources / 1 Concept）frontmatter 与「关联连接」区块核查通过；新增页面双向补链（[[摘要-rbac权限系统设计]] ↔ [[rbac]]/[[SpringSecurity]]/[[JWT]]/[[小哈]]；[[摘要-ai时代从业者职业发展调研]] ↔ [[FDE]]/[[personal-ai-agent]]；[[摘要-claude桌面app全攻略]] ↔ [[ClaudeCode]]/[[NestedSession]]/[[CLAUDE-md]]/[[技术爬爬虾]]）；无独立页概念（Supabase/Vercel/ArkClaw/Design System 等）按惯例纯文本标注

## [2026-11-10] ingest | 全量扫描 raw/ 处理 3 个文件（OpenMausBot 开源 Agent / AI Gateway / 无感刷新Token 重复剪藏）
- **变更**: 新增 Sources (2): [[摘要-openmausbot开源agent]], [[摘要-为什么越来越多人用ai-gateway]]; 新增 Entities (2): [[OpenMausBot]]（Grok Bot 开源平替桌面 Agent：本机 CLI 驱动、通讯录式多 bot、每 bot 独立电脑、执行前审批、Composio 500+ 应用、团队 Markdown 打包）, [[LiteLLM]]（最广泛使用的开源 AI Gateway：协议翻译/Router/虚拟 Key/Token 计量）; 增量合并既有页 (8): [[LLM网关]]（+AI Gateway 四大能力全景章节：四大灾难/协议归一化/模型路由/虚拟Key/Token可观测/代价）, [[AI网关]]（+来源与 LiteLLM 关联）, [[模型路由]]（+路由四层次与错误分类：429 需读 Retry-After）, [[苏三]]（+AI Gateway 来源）, [[GrokBot]]（+OpenMausBot 独立详解）, [[Composio]]（+应用市场集成视角 500+ 应用）, [[personal-ai-agent]]（+OpenMausBot 完整功能形态）, [[OpenBot]]（+与 OpenMausBot 对照章节）; 更新 [[index.md]]（Sources +2 / Entities +2 / 更新 8 页）
- **重复处理**: `raw/01-articles/如何做到无感刷新Token.md` 为 2026-10-28 已摄入文章（掘金 7316797749517631515 同源、目录结构完全一致）的重复剪藏——**跳过编译、不重复建页**（现有 [[摘要-无感刷新token]]、[[无感刷新Token]] 已覆盖），直接归档并在 index 注明，避免制造重复页面与后续矛盾
- **冲突**: 无硬性知识冲突。两处口径说明：① [[LLM网关]]（企业侧网关，2026-10 起建）与本次 AI Gateway（苏三工程全景）为同一概念的不同视角/深度，已增量合并为"四大能力全景"章节而非新建重复概念页；[[AI网关]]（1Panel 团队实践）同样保留独立页并互链；② [[OpenMausBot]] 与 [[OpenBot]] 同为多 CLI 桌面 Agent，设计重心不同（通讯录个人工作台 vs 频道协作调度），已在 OpenBot 页新增对照章节分述
- **校验**: 4 个新页面（2 Sources / 2 Entities）frontmatter 与「关联连接」区块核查通过；新增页面双向补链（[[OpenMausBot]] ↔ [[摘要-openmausbot开源agent]] ↔ [[GrokBot]]/[[Composio]]/[[OpenBot]]；[[LiteLLM]] ↔ [[摘要-为什么越来越多人用ai-gateway]] ↔ [[LLM网关]]/[[模型路由]]）；无独立页概念（语义缓存、Boat 云桌面服务、Chatterbox 等）按惯例纯文本标注

## [2026-11-05] ingest | 全量扫描 raw/ 摄入 1 篇 01-articles 文章（云梯 SaaS 智能客服系统）
- **变更**: 新增 Sources (1): [[摘要-云梯saas智能客服]]; 新增 Entities (1): [[云梯智能客服系统]]（多租户 SaaS 智能客服平台：7 Java 服务 + Python AI + Vue，6 库 87 表、六渠道接入、多租户四层隔离、受控 AI、双速质检、计费与成本治理）; 新增 Concepts (3): [[ScopedValue]]（Java 25 作用域值，替代 ThreadLocal 防线程池串数据）, [[RLS]]（PostgreSQL 行级安全，多租户数据库层兜底）, [[双速质检]]（实时规则 + 事后 AI 全量）；增量合并既有页 (10): [[多租户隔离]]（+云梯四层防线与 AI 隔离边界）, [[智能客服Agent设计]]（+受控 AI 架构：LangGraph 双状态机/混合识别/意图训练中心/槽位/Agentic RAG/成本治理）, [[AI客服]]（+企业级 SaaS 落地参考）, [[苏三]]（+云梯项目来源）, [[ThreadLocal]]（+ScopedValue 替代关系）, [[LangGraph]]（+云梯双状态机实践）, [[pgvector]]（+1024 维 HNSW 客服实践）, [[PostgreSQL]]（+RLS 与多库实践）, [[RustFS]]（+云梯对象存储）, [[FastAPI]]（+云梯 Python AI 服务）；更新 [[index.md]]（Sources +1 / Entities +1 / Concepts +3 / 更新 10 页）
- **冲突**: 无硬性知识冲突。两处口径说明：① [[多租户隔离]] 既有内容为 AgentScope 框架层隔离 + PAI 四条纵深（数据/检索/模型/沙箱），本次云梯贡献的是"网关/应用层/RLS/Schema"的 SaaS 四层防线，角度互补（框架 vs 业务系统），已分节对照；② [[AI客服七层能力]]（两年实战方法论）与本次云梯（完整工程项目）分属"方法论"与"落地实现"，内容互补，已互链不覆盖
- **校验**: 5 个新页面（1 Source / 1 Entity / 3 Concepts）frontmatter 与「关联连接」区块核查通过；新增页面双向补链（[[云梯智能客服系统]] ↔ [[摘要-云梯saas智能客服]] ↔ [[多租户隔离]]/[[RLS]]/[[ScopedValue]]/[[双速质检]]）；无独立页概念（PgBouncer 等）按惯例纯文本标注
- **归档**: 源文件已移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）

## [2026-11-04] ingest | 全量扫描 raw/ 摄入 5 篇 01-articles 文章（Java Agent / 注解分布式锁 / try catch 性能 / Graphify 代码知识图谱 / Kafka 只消费一次）
- **变更**: 新增 Sources (5): [[摘要-手把手实现java-agent]], [[摘要-注解实现分布式锁]], [[摘要-java-try-catch性能]], [[摘要-graphify代码知识图谱]], [[摘要-kafka只消费一次]]; 新增 Entities (1): [[Graphify]]（Graphify Labs 代码知识图谱工具，142K+ Star：tree-sitter 本地解析 40+ 语言零 API 成本、EXTRACTED/INFERRED/AMBIGUOUS 溯源标签、god nodes + Leiden 聚类、增量更新与 MCP/HTTP 共用）; 新增 Concepts (3): [[JavaAgent]]（Instrumentation + premain/agentmain/Attach 类加载时改写字节码）, [[字节码增强]]（ASM/bytekit/Javassist/ByteBuddy 工具链与 AOP 代理对比）, [[异常处理]]（异常表机制 + 未抛异常零开销 + 真正成本在异常对象构造）; 增量合并既有页 (8): [[Arthas]]（+trace 命令 Java Agent 实现原理：EnhancerCommand 模板模式 → Enhancer 注册 transformer → bytekit 拦截器改写）, [[分布式锁]]（+注解式实现：@RedisLock + AOP + ScheduledExecutorService 自研续时 vs Redisson watchdog）, [[AOP]]（+@RedisLock 切面典型落地）, [[JIT编译]]（+try catch 与 JIT 优化实测：编译模式可消除 goto 开销）, [[知识图谱]]（+代码知识图谱 Graphify 场景：与 GraphRAG 的面向差异）, [[冰河]]（+Graphify 解读来源）, [[Kafka]]（+只消费一次章节：手动提交+幂等/offset 同事务/事务 EOS 三方案）, [[AtLeastOnce]]（+升级 Exactly Once 的完整落地路径）, [[小哈]]（+Kafka 只消费一次、try catch 两文来源）; 更新 [[index.md]]（Sources +5 / Entities +1 / Concepts +3 / 更新 8 页）
- **冲突**: 无硬性知识冲突。两处口径说明：① [[摘要-kafka只消费一次]] 与既有 [[AtLeastOnce]]（"At Least Once + 消费端幂等"基本结论）、[[摘要-kafka消息不丢失]]（不丢视角）、[[摘要-kafka-为什么无法100%不丢失]]（为什么做不到视角）构成完整四部曲，本篇补"不重"视角，互补不矛盾，已互链；② [[摘要-注解实现分布式锁]] 的自研续时与既有 [[分布式锁]]/[[Redisson]] 页的 watchdog 机制思路一致（后台线程续 TTL），但实现成熟度不同，已在分布式锁页分节对照并注明"生产优先 Redisson"，未覆盖旧表述
- **校验**: 9 个新页面（5 Sources / 1 Entity / 3 Concepts）frontmatter 与「关联连接」区块核查通过；「终码一生」按既有惯例不建实体页（纯文本记录，与王者荣耀/支付系统/Pingora/Paperclip 篇处理一致）；instrumentation/tree-sitter/ExactlyOnce 等无独立页概念按惯例纯文本标注或并入上位页
- **归档**: 5 个源文件已全部移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）

## [2026-11-03] lint | 摄入后复跑发现并顺手修复 15 处历史遗留死链（健康度保持 100%）
- **变更**: ① 本次摄入 4 篇后复跑 lint，发现 10 处本次新引入死链（引用了未建页概念）已就地修正：[[摘要-什么是llm]]/[[LLM]]（自回归/Scaling Law/涌现能力/Temperature 无独立页，改纯文本并指向 LLM 页内说明）、[[摘要-openbot多agent窗口]]（LM Studio 无独立页改纯文本）、[[摘要-为什么越来越多人用agentic]]（Ray 无独立页改纯文本）、[[摘要-mysql自增id用尽]]（主键/脏读无独立页改纯文本，事务→[[transaction-management]]）；② 顺手修复 15 处历史遗留死链（2026-10-31/11-01 摄入遗留）：DeepSeek 开源组件系列（[[3FS]]/[[DeepEP]]/[[DeepSeek-Coder]]/[[DeepSeek-Math]]/[[DeepSeek-OCR]]/[[DeepSeek-V3]]/[[FlashMLA]] 无独立实体页，改纯文本保留在 [[DeepSeek]] 与来源页内）、[[JFR]]/[[FilterRegistrationBean]]/[[Swagger UI]]/[[SpringFox]]/[[UNSIGNED]]/[[火焰图]] 转纯文本、[[OpenAPI]]→[[OpenAPI规范]]（有概念页）、[[插件架构]]→[[插件生态]]（有概念页）
- **冲突**: 无
- **校验**: 修复后复跑 scripts/lint_wiki.py：**孤岛 0 / 死链 0 / frontmatter sources 缺失 0 / 健康度 100.0%**；7 组同名 stem 歧义（AgentMemory/FDE/FRP/HarnessEngineering/LoRA/ReAct/SpringEvent）为已知待人工消歧项

## [2026-11-03] ingest | 全量扫描 raw/ 摄入 4 篇 01-articles 文章（MySQL 自增 id 用尽 / Agentic 框架 / OpenBot 多 Agent 窗口 / LLM 基础科普）
- **变更**: 新增 Sources (4): [[摘要-mysql自增id用尽]], [[摘要-为什么越来越多人用agentic]], [[摘要-openbot多agent窗口]], [[摘要-什么是llm]]; 新增 Entities (2): [[Agentic]]（supercog-ai 生产级 Python Agent 框架：四概念极简抽象/类型化事件流/Ray Actor/HITL 原生）, [[OpenBot]]（nightly-labs 多 AI CLI 调度桌面应用：原生 Codex/Claude Code + ACP 接入多 CLI，agent 间直连协作，SQLite 持久化）; 新增 Concepts (1): [[LLM]]（大语言模型基础概念：Transformer + 自回归 + 两阶段训练 + 温度采样与幻觉根源，补知识库无独立 LLM 基础页的缺口）; 增量合并既有页 (6): [[MySQL]]（+自增 id 用尽章节：五种 id 上限行为与可靠性/可用性权衡）, [[苏三]]（+Agentic 文章来源）, [[冰河]]（+OpenBot 解读来源）, [[ACP]]（+OpenBot 场景章节：统一接入多 CLI）, [[multi-agent-collaboration]]（+工具化调度补充章节：OpenBot 本地调度 vs Paperclip 公司模式 vs 三角色方法论三路线对照）, [[沉默王二]]（+LLM 科普来源）; 更新 [[index.md]]（Sources +4 / Entities +2 / Concepts +1 / 更新 6 页）
- **冲突**: 无硬性知识冲突。三处口径说明：① [[摘要-mysql自增id用尽]] 与既有 [[摘要-mysql-primary-key-strategy]]（主键选型）为不同文章（简书来源 vs 自增/雪花/UUID 对比），互补不矛盾，已互链；② [[摘要-什么是llm]] 中"1 中文字符≈0.6 Token"为 DeepSeek 官方估算口径，与既有 [[Token估算]] 页面的一般性估算（含英文约 0.3）一致无冲突；③ [[OpenBot]] 与既有 [[Paperclip]]（2026-10-30 摄入）为同类多 Agent 编排工具不同路线——OpenBot 走"本地 CLI 调度 + 频道协作"，Paperclip 走"公司组织架构 + 预算审批"，已在 [[multi-agent-collaboration]] 页分节对照，未覆盖旧表述
- **校验**: 7 个新页面（4 Sources / 2 Entities / 1 Concept）frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块核查通过；新增页面零死链（[[Agentic]] 与 [[摘要-为什么越来越多人用agentic]]/[[HITL]]/[[ReAct]] 双向补链，[[OpenBot]] 与 [[摘要-openbot多agent窗口]]/[[ACP]]/[[multi-agent-collaboration]] 双向补链，[[LLM]] 与 [[摘要-什么是llm]]/[[Transformer]]/[[预训练]]/[[后训练]] 双向补链；LM Studio 无独立实体页按惯例纯文本标注）
- **归档**: 4 个源文件已全部移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）

## [2026-10-30] ingest | 全量扫描 raw/ 摄入 2 篇 01-articles 文章（Paperclip 多智能体公司 / Kafka 为什么无法 100% 不丢失）
- **变更**: 新增 Sources (2): [[摘要-paperclip-多智能体公司]], [[摘要-kafka-为什么无法100%不丢失]]; 新增 Entities (1): [[Paperclip]]（开源多智能体编排项目，100k+ Star：公司组织架构模式、心跳唤醒/预算刹车/审批控制/审计日志、一行命令起本地实例）; 增量合并既有页 (4): [[Kafka]]（+为什么无法 100% 不丢失章节：四丢窗口表格 + 三个硬限制 + 生产配置组合拳 + 高频追问与记忆口诀）、[[AtLeastOnce]]（+为什么做不到 Exactly Once 小节）、[[小哈]]（+Kafka 无法 100% 不丢文章来源）、[[多智能体编排]]（+两种路线对照章节：AgentScope 主控模式 vs Paperclip 公司模式）; 更新 [[index.md]]（Sources +2 / Entities +1 / 更新 4 页）
- **冲突**: 无硬性知识冲突。两处口径说明：① [[摘要-kafka-为什么无法100%不丢失]] 与既有 [[摘要-kafka消息不丢失]] 为同作者（小哈）姊妹篇——前者讲"为什么做不到 100%"（四丢窗口/三个硬限制），后者讲"怎么配才不丢"（三端配置），视角互补不矛盾，已互链并按章节分置；② [[多智能体编排]] 既有内容为 AgentScope 主控-子 Agent 模式（企业招聘系统案例），本次新增 Paperclip 公司组织架构模式，两者是同一概念下的两条路线，分节对照并存，未覆盖旧表述
- **校验**: 3 个新页面（2 Sources / 1 Entity）frontmatter 与「关联连接」区块核查通过；新增页面零死链（[[Paperclip]] 与 [[摘要-paperclip-多智能体公司]]/[[多智能体编排]] 双向补链，[[摘要-kafka-为什么无法100%不丢失]] 与 [[Kafka]]/[[AtLeastOnce]]/[[小哈]] 双向补链）；「终码一生」按既有惯例不建实体页（纯文本记录，与王者荣耀/支付系统/Pingora 篇同源公众号处理一致）
- **归档**: 2 个源文件已全部移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）

## [2026-10-28] lint | 全库健康巡检与系统性修复（死链 58→0、孤岛 1→0、sources 缺失 16→0、健康度 98%→100%）
- **变更**: ① **修复知识页面真实死链 7 处**：[[逆向工程]]（[[Agent幻觉治理]]→[[Agent幻觉]]、[[CDP]]/[[Ghidra]] 无独立页转纯文本标注）、[[算力红利]]/[[Triton]]（[[华为昇腾]]→[[昇腾]]，2 页 3 处）、[[支付系统设计]]（[[重复提交问题]]→[[摘要-重复提交问题]]）；② **修复 index.md 大小写漂移 1 处**（[[ResponsesAPI]]→[[ResponsesApi]]）；③ **修复 frontmatter sources 缺失 16 处**（[[Harness]]、[[乔哈里视窗]]、[[提示语路由]]、[[苏格拉底式提问]]、[[逆向思考法]]、[[Laoyeye]]、[[AgentSkills]]、[[重试机制]]、[[SpecSuperflow]]、[[数据隐私]]、[[binary-installation]]、[[Token估算]]、[[虚拟线程]]、[[opencode-video-generation-paths]]、[[multi-agent-collaboration]]、[[codex-operation-manual]]——源文件归档时被重命名（如"2026-10-21:""前缀缺失""Java开发栈→Java技术栈""再见吧Codex→别再把Codex当许愿池"等），已逐一校正为实际归档路径）；④ **升级 lint 脚本 3 处**（scripts/lint_wiki.py）：`[[Pass^k]]` 等含 `^`/`#` 链接不再被误拆（resolve_target 优先完整名匹配）；跳过代码块/行内代码避免 shell `[[...]]` 误报；log.md（append-only 操作日志，链接多为历史修复动作记录）从死链统计中排除
- **冲突**: 裁决 2 处待查知识冲突为"已裁决"：① [[Gemini4Argon]]——"100 万 token 是输出还是上下文"，依据 2026-10-02 第三方佐证（[[摘要-gemini4-argon长程工程智能体]]）裁决为**输出上限**，旧说法 A 降级为历史记录；同步更新 [[Gemini]] 交叉引用；② [[SpringAI_Alibaba]]——"接入层还是编排层"，依据 SAA 自身 Graph Runtime 核心特性与页内定义裁决为**编排层**（接入层为 Spring AI 2.0/LangChain4j，运行时层为 AgentScope），旧说法降级为历史记录。其余 6 处待查冲突（[[Embeddings]]/[[Manus]]/[[小豆]]/[[HandyBot]]/[[LightVela]]/[[AI数学证明]]）无新增证据，维持并列保留
- **校验**: 修复后复跑 scripts/lint_wiki.py：**孤岛 0 / 死链 0 / frontmatter sources 缺失 0 / 健康度 100.0%**；同名 stem 冲突 7 组（AgentMemory/FDE/FRP/HarnessEngineering/LoRA/ReAct/SpringEvent 的 concepts+entities 双页）为已知歧义，需人工在页内消歧，未自动处理
- **遗留**: 同名 stem 冲突 7 组待页内消歧标注；[[Hooks]] 页 shell 代码示例中含 `[["$tool" == "Bash"]]` 等写法，lint 已通过跳过代码块避免误报，页面内容保持原样

## [2026-10-28] ingest | 全量扫描 raw/ 摄入 2 篇 01-articles 文章（如何做到无感刷新Token / GPT-6.1 Terra 发布！扒完 Codex 最新源码）
- **变更**: 新增 Sources (2): [[摘要-无感刷新token]], [[摘要-gpt6.1-terra-codex三招]]; 新增 Entities (1): [[GPT-6.1-Terra]]（OpenAI GPT-6 四档天体命名第二档，对标 Sonnet 5.5，Codex 默认 code_mode_only + 50 万窗口 + ultra 档）; 新增 Concepts (3): [[无感刷新Token]]（Token 续期机制总称：后端自动刷新 vs 前端续约两条路线 + 表单无请求边界兜底）, [[code_mode_only]]（纯代码执行模式：V8 沙箱并发脚本 + tool_search BM25 检索签名 + Promise.allSettled 并发）, [[跨窗口接力]]（编号寻址跨窗口无损记忆接力：notes→new_context→history，区别于有损摘要压缩）; 增量合并既有页 (12): [[dual-token-mechanism]]（+实现路线对照章节：后端自动刷新 vs 前端续约、AT/RT 分工哲学、表单无请求边界）, [[JWT]]（+无感刷新实现小节与 JJWT/Hutool 代码来源）, [[小哈]]（+无感刷新 Token 文章）, [[GPT-6]]（+四档天体命名体系章节：Luna/Terra/Sol/Astra 对标表）, [[Codex]]（+GPT-6.1 Terra 源码三招章节：code_mode_only/跨窗口接力/ultra 档 + memory_consolidation 换 Terra）, [[沉默王二]]（+GPT-6.1 Terra 源码三招一文）, [[Astra]]（+Codex 中 context_window 锁 27.2 万 Token 说明）, [[ToolSearch]]（+code_mode_only 落地形态：BM25 实时检索工具签名 + 并发执行）, [[思考强度]]（+隐藏 ultra 第六档章节：xhigh 映射 + spawn_agent 自动委派）, [[子Agent编排]]（+Codex spawn_agent/fork_turns 自动委派与上下文继承分级）, [[沙箱]]（+V8 沙箱纯代码执行形态章节）, [[BM25]]（+工具签名检索场景：tool_search 延迟加载）; 更新 [[index.md]]（Sources +2 / Entities +1 / Concepts +3 / 更新 12 页）
- **冲突**: 无硬性知识冲突。两处口径说明：① [[摘要-无感刷新token]]（小哈，"怎么做"视角：代码实现 + 前端续约流程 + 边界兜底）与既有 [[摘要-jwt-双token续签设计]]（胖虎，"为什么"视角：根本矛盾 + RT Rotation）为同主题姊妹篇，互补不冲突，已互链并在双页标注定位；② [[GPT-6]] 既有"Sol/Luna 降价档位"（2026-09-22）与本次"四档天体命名体系"（2026-10-27，含 Terra）为同一分档事实的不同时间切片，Terra 为新增档位，按时间增量合并分节记录，未覆盖旧表述
- **校验**: 6 个新页面（2 Sources / 1 Entity / 3 Concepts）frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块核查通过；新增页面零死链（[[GPT-6.1-Terra]] 与 [[code_mode_only]]/[[跨窗口接力]]/[[摘要-gpt6.1-terra-codex三招]] 双向补链；[[无感刷新Token]] 与 [[dual-token-mechanism]]/[[JWT]]/[[摘要-无感刷新token]] 双向补链）；修复 Codex.md 增量合并时误插入的重复「Computer Use 底层实现」章节（已删除冗余副本，保留原章节）
- **归档**: 2 个源文件已全部移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）

## [2026-10-27] ingest | 全量扫描 raw/ 摄入 3 篇 01-articles 文章（magpie替代CC Switch / JD-hotkey热key探测 / Kafka 4.2共享组）
- **变更**: 新增 Sources (3): [[摘要-magpie替代cc-switch]], [[摘要-jd-hotkey热key探测]], [[摘要-kafka42共享组]]; 新增 Entities (4): [[Magpie]]（本地 AI 网关，20K Star）, [[CCSwitch]]（供应商配置切换器，3.16.5→4.0 写回修复）, [[JD-hotkey]]（京东热 key 探测框架）, [[Etcd]]（Raft 分布式 KV，补孤岛缺口）; 新增 Concepts (3): [[热key探测]]（核心矛盾是探测不是缓存，探测与缓存解耦）, [[会话保持]]（LLM 网关路由的选择保持时长，与 [[CleanSession]] 同名异义已页内消歧）, [[共享组]]（Kafka 4.2 Share Group，KIP-932）; 增量合并既有页 (9): [[Kafka]]（+4.2 新特性章节：共享组/Streams 服务端再均衡 KIP-1071/Streams 死信 KIP-1034/锚定标点 KIP-1146/4.2.2 修复清单/Java 25 与元数据演进注记）, [[热点Key]]（+探测式解法章节：JD-hotkey 推内存思路与 50% 负载数据）, [[意图路由]]（+magpie 网关侧实现：判断模型输入构成/8 秒等待/失败沿用上轮意图/本地模型可充当）, [[LLM网关]]（+客户端侧网关同类实践与 magpie 额度调度差异化）, [[京东]]（+开源 JD-hotkey 稳定性基建）, [[Caffeine]]（+热 key 场景 smartSet 承载）, [[程序汪]]（+magpie 深评一文）, [[苏三]]（+JD-hotkey 一文）, [[小锋]]（+Kafka 4.2 一文）; 更新 [[index.md]]（Sources +3 / Entities +4 / Concepts +3 / 更新 9 页）
- **冲突**: 无硬性知识冲突。两处口径说明：① [[Kafka]] 旧页"基于 Zookeeper"等条目为 ZK 时代描述，本次按 4.0 起只走 KRaft 的事实加"元数据演进注记"就地澄清（未删旧表述，属版本演进口径而非冲突）；② [[热点Key]] 既有"本地粗筛"是请求拦截思路，JD-hotkey 的"探测推内存"为互补的第二条路线，分节并存
- **校验**: 10 个新/改页面 frontmatter 与「关联连接」区块核查通过；新增页面零死链（[[Etcd]] 等新建页双向补链，KRaft 因无实体页按原文纯文字表述）；修复编辑过程中误覆盖的 [[Kafka]]「## 关联连接」标题与截至当时的首条链接（已恢复）
- **归档**: 3 个源文件已全部移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）

## [2026-10-27] ingest | 全量扫描 raw/ 摄入 2 篇 01-articles 文章（Kafka消息不丢失 / Codex Computer Use 原理），1 篇重复剪藏仅归档
- **变更**: 新增 Sources (2): [[摘要-kafka消息不丢失]], [[摘要-codex-computer-use原理]]; 新增 Concepts (1): [[AtLeastOnce]]（至少一次投递 + 消费端幂等的投递语义）; 增量合并既有页 (5): [[Kafka]]（+消息不丢失章节：三端防丢框架/acks 与 min.insync.replicas 的兜底关系/unclean.leader.election/先消费后提交/四条高频追问）, [[小哈]]（+新文章来源）, [[ComputerUse]]（+Codex 底层实现原理章节：cua_repl 的 js 工具脚本编排/不拆原子工具的延迟-Token-KV Cache 取舍/应用黑白名单 bundle_ids-aumids/四级敏感动作确认策略/elicitation 中途挂起/Guardian 围栏 8M 证据缓冲区+V2 自适应+LunaSampler）, [[Codex]]（+Computer Use 底层实现小节）, [[沉默王二]]（+2026-10-26 Computer Use 文章）; 更新 [[index.md]]（Sources +2 / Concepts +1 / 更新 5 页）
- **冲突**: 无。一处同主题互补说明：[[摘要-kafka消息不丢失]] 与既有 [[摘要-kafka顺序消费]] 为同作者同系列姊妹篇（防丢失 vs 保顺序），增量合并进 [[Kafka]] 不同章节，不构成冲突；另 [[ComputerUse]] 原记录为 Brockman 采访语境（Astra 时代意义），本次新增 Codex 源码实现语境，两者互补分节，未新建重复页面
- **重复剪藏**: 《多账号统一登录（实现方案）》为 2026-10-12 已摄入文章（[[摘要-multi-account-unified-login]]）的重复剪藏副本（同名、同来源 dustyblog.cn、正文一致、仅结尾引流文案不同），已在既有 source 页加重复剪藏记录，不重复编译
- **归档**: 3 个源文件已全部移动至 raw/09-archive/（重复剪藏副本重命名为"多账号统一登录（实现方案）（2026-10-27 重复剪藏）.md"避免与既有归档同名冲突；raw/01-articles/ 清空）

## [2026-10-26] ingest | 批量摄入 13 篇 01-articles 文章（腾讯Skill协作 / Agent YOLO三端面板 / Spring AI Alibaba多模态 / Kimi K3.1 Pro首测 / FDE七步工作流 / WorkBuddy瘦身 / LatchUtils / Tomcat 11 / Python环境搭建 / SSE推送选型 / 靠AI赚钱 / Claude自动模式监控逃逸 / DSH TodoList机制）
- **变更**: 新增 Sources (13): [[摘要-腾讯skill协作balance-li]], [[摘要-agent-yolo-三端ide面板]], [[摘要-spring-ai-alibaba-文生图文生音向量化]], [[摘要-kimi-k31-pro-首测]], [[摘要-fde七步工作流与离场验收]], [[摘要-workbuddy-slim加速瘦身]], [[摘要-latchutils异步任务同步]], [[摘要-tomcat-11-new-features]], [[摘要-python-day02-开发环境搭建]], [[摘要-sse-websocket服务端推送选型]], [[摘要-靠ai赚钱的是谁的钱]], [[摘要-claude-auto-mode监控逃逸]], [[摘要-dsh-todolist机制]]; 新增 Entities (11): [[BalanceLi]], [[BalanceSkillCreators]], [[AgentYOLO]], [[CnSharpStudio]], [[K3.1Pro]], [[WorkBuddySlim]], [[LatchUtils]], [[CountDownLatch]], [[METR]], [[Redwood]], [[叁斤]]; 新增 Concepts (26): [[学习闭环五步法]], [[Agent输出链接化]], [[多端共享元数据]], [[思考强度]], [[Agent交付前自测]], [[FDE七步工作流]], [[FDE离场七件套]], [[Agent瘦身]], [[记忆蒸馏]], [[多次提交一次等待]], [[IDLE]], [[PyCharm]], [[Anaconda]], [[PyLauncher]], [[Venv虚拟环境]], [[轮询]], [[WebSocket]], [[EL6.0]], [[MoneyFlowFirstPrinciple]], [[ValueParity]], [[InformationArbitrage]], [[LearnToEarnCourse]], [[多级AI监控]], [[监控逃逸]], [[AgentTodoList]], [[会话投影]]; 增量合并既有页 (46 个页面/47 个文件，[[FDE]] concepts 与 entities 双页均增量): [[meta-skill]], [[AIAgentsTerminal]], [[YOLO模式]], [[Resume模式]], [[SpringAI_Alibaba]], [[DashScope]], [[Redis]], [[ChatMemory]], [[向量数据库]], [[Embeddings]], [[VectorStore]], [[Kimi]], [[K3]], [[KimiCode]], [[Astra]], [[程序员小灰]], [[FDE]], [[WorkBuddy]], [[马佳彬]], [[上下文压缩]], [[Token压缩]], [[小哈]], [[Tomcat]], [[Servlet]], [[JakartaEE]], [[servlet-6-1]], [[虚拟线程]], [[HTTP2]], [[程序汪]], [[Python]], [[SSE]], [[IT码徒]], [[人人都是产品经理]], [[DeepSeekHarness]], [[沉默王二]], [[Anthropic]], [[OpenAI]], [[Codex]], [[GPT-6]], [[Claude]], [[auto-mode]], [[权限模式]], [[沙箱]], [[安全剧场]], [[HITL]], [[AIControlPlane]]; 更新 [[index.md]]（Sources +13 / Entities +11 / Concepts +26 / 更新 46 页）
- **冲突**: 分四类处理。① 第 12 篇与 4 个安全概念页的"前提挑战"级冲突，经用户裁决选择方案 B（实测数据覆盖旧说法，旧说法入「## 知识冲突（历史记录）」区块并标注"经用户决策（方案 B，2026-10-26）"）：[[HITL]]（人工把关实测 13.6% vs AI 89%、弹窗疲劳后约 5%）、[[沙箱]]（99.2% 覆盖下六条逃逸暗道）、[[安全剧场]]（剧场范围从人类弹窗扩大到 AI 审查）；[[权限模式]] 按裁决不设历史区块（0.4%/17% 官方口径保留并标注，与 1053 人实测并存互补）。② 摄入中新发现 2 处，按 AGENTS.md 默认并列保留待查：[[ChatMemory]]（Redis Stack 版本边界：旧"需 redis-stack 非 普通 redis" vs 新"Redis 8.0 起模块内置、Redis Stack 独立包已弃用"）、[[Embeddings]]（旧"MRL 降维省存储" vs 新"维度越高查询精准度越高"，⏳ 待查）。③ 3 处非冲突口径差异就地注记统一（未删旧表述）：[[HTTP2]]（Server Push 浏览器已淘汰、Tomcat 11 移除实现）、[[servlet-6-1]]/[[Servlet]]（规范层降级为可选 vs Tomcat 11 不实现）、[[虚拟线程]]（synchronized pinning 到 JEP 491/Java 24 才解决）。④ 同名异义消歧：[[学习闭环五步法]] 与 AgentScope_Java"自学习闭环"、[[记忆蒸馏]] 与 [[蒸馏]] 均为同名不同义，已在页内显式区分
- **校验**: 13 个写入代理各自完成新页面 frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块校验及双链死链自检；共享页 [[上下文压缩]]（两篇代理先后更新）经主流程复核两条增量完整共存、无覆盖；归档后运行 scripts/fix_sources.py --apply 一次性校正 647 个文件中 756 处指向旧 raw/01-articles/ 的 sources 引用（含本批 SSE 篇 3 处按真实路径写入的偏差与历史遗留），全部对齐 raw/09-archive/
- **归档**: 13 个源文件已全部移动至 raw/09-archive/（归档目录 926 → 939，raw/01-articles/ 清空）

## [2026-10-26] sync | 移除自动抓取系统（整套代码下线）
- **变更**: 删除 `scripts/daily_harvester.py`、`scripts/sources.yaml`、`scripts/install_scheduler.ps1`、`scripts/test_sources.py`、`scripts/.seen_urls.json`、`scripts/__pycache__/`（仅 harvester 字节码）；删除抓取产物 `raw/_daily_digest.md`；`.gitignore` 移除 `.venv/` 与 `pip-unpack-*` / `pip-ephem-wheel-cache-*` 规则（均为抓取计划任务遗留）；删除仓库外专用 venv `D:\java\KnowledgeBase-venv`
- **保留**: `raw/01-articles/` 13 篇未摄取文章（用户确认保留文章，后续手动摄取）；`raw/09-archive/` 已归档内容不动；`scripts/lint_wiki.py`、`scan_pending.py`、`fix_sources.py` 与抓取无关，保留
- **说明**: Windows 计划任务 `KnowledgeBaseDailyHarvester` 此前已不存在，无需注销；web-access skill 的「抓取」指浏览器网页抓取，与本系统无关，未受影响

## [2026-10-22] ingest | 全量扫描 raw/ 批量摄入 8 篇 01-articles 文章（DeepInfer 开源 / Spec 三份文档 / Skill 0-1 撰写 / FotorAgent MG 动画 / Eino / 上美影短剧 Skill / Multipass / AI 详情页）
- **变更**: 新增 Sources (8): [[摘要-deepinfer-deepseek开源推理框架]], [[摘要-spec需求设计任务三份文档]], [[摘要-如何从0-1写好一个skill]], [[摘要-fotor-agent-mg动画视频]], [[摘要-为什么越来越多人用eino]], [[摘要-smy-seedance-storyboard上美影短剧skill]], [[摘要-multipass轻量虚拟机]], [[摘要-ai生成产品详情页工作流]]; 新增 Entities (8): [[DeepInfer]], [[DeepSeekRecipe]], [[Kiro]], [[FotorAgent]], [[Eino]], [[CloudWeGo]], [[SMYSeedanceStoryboard]], [[Multipass]]; 新增 Concepts (8): [[投机解码]], [[EARS句式]], [[需求可判定性]], [[Skill撰写指令]], [[MG动画]], [[画风锁定]], [[AIDA模型]], [[卖点排序]]; 增量合并既有页 (23): [[DeepSeek]]（+开源生产级推理基础设施，"散装零件"→"整车生产线"）, [[DeepSeek-V4.1-Flash]]（+大规模推理部署实践：155 万亿 Tokens/日、三阶段分离部署、100 PiB 存储集群、DSpark 投机解码、批次无关确定性）, [[KV Cache]]（+磁盘级 KV 缓存 72 小时、SWA Bounded Replay 常数化重算、Agent 跨天命中）, [[推理系统]]（+DeepInfer 四项工程设计拆解）, [[确定性]]（+语境三：推理服务批次无关确定性推理）, [[字节跳动]]（+Go 生态 AI 框架布局 Eino/CloudWeGo）, [[LangChain]]（+Eino 的 Go 生态对照物与五点差异）, [[Eino]]（+四层架构、四种流式自动适配、Agentic Runtime 四能力、优缺点与适用场景表）, [[CloudWeGo]]（+Go 微服务技术栈与 Eino 生态协同）, [[Middleware]]（+Eino 在 ReAct 生命周期点位注入行为）, [[AgentRuntime]]（+Agentic Runtime 框架化落地 Cancel/Retry/Failover/中断恢复）, [[规范驱动开发]]（+Spec 三份文档、六条原则、护栏必须自检）, [[需求可判定性]]（+五类失效形态与判据写法）, [[EARS句式]]（+四种句式与三个直接收益）, [[Kiro]]（+四类缺陷与"护栏存在不等于护栏生效"）, [[Skill]]（+五段式撰写指令、四部分结构、调优三维度）, [[渐进式披露]]（+Skill 文件夹四部分落地形态、References 作为"错题本"）, [[Skill撰写指令]]（+触发条件正误对照与三条调优技巧）, [[TRAE]]（+作为 Skill 撰写实践平台）, [[长弓小子]]（+Skill 撰写方法论）, [[FotorAgent]]（+三层轨道分离、执行表先行、可编辑性能力矩阵）, [[MG动画]]（+两条技术路线对比与轨道分离设计）, [[代码做视频]]（+国内落地案例与可编辑性竞争维度）, [[AI视频生成]]（+与代码生成视频路线的可编辑性差异对照）, [[局部编辑]]（+视频场景 MG 元素精细修改与多轨道时间轴）, [[SMYSeedanceStoryboard]]（+五份交付物、四种子风格、七份细则手册与五项限制）, [[画风锁定]]（+三层机制细节、配方分离原则与翻车排查路径）, [[分镜脚本]]（+上美影分镜规范：时间切片、@素材挂载、固定编号、尾帧衔接）, [[角色一致性]]（+固定编号 + 一剧一色盘的机械化锁定）, [[Seedance]]（+作为分镜格式的目标接口，被生态对齐为输入契约）, [[AI内容生产]]（+电商详情页六步 AI 工作流与三个关键心法）, [[AIDA模型]]（+六模块提示词要点与标题公式）, [[卖点排序]]（+用户声音挖掘路径与三通病对应）, [[VMware]]（+轻量替代 Multipass 对比）, [[Multipass]]（+命令速查、cloud-init 自动化与唯一限制）, [[小哈]]（+Multipass 一文来源）; 更新 [[index.md]]（Sources +8 / Entities +8 / Concepts +8 / 更新 23 页）
- **冲突**: 无。两处需说明：① [[EARS句式]] 原拟挂 [[TypeSafeAI]]，核查发现该页实为"TypeSafe AI 公司（Diogo Almeida 创办、判断模型 Jev 的厂商）"，与"类型安全"概念无关，已改为纯文字表述并移除该链接；② [[确定性]] 页面此前已含"企业级决策"与"游戏工程"两个语境，本次新增第三语境"推理服务批次无关确定性推理"，三者语义同源（输出可预期、可复现）但应用域不同，按增量合并处理并在页内分节标注，未新建重复页面
- **校验**: 对本次新增 24 页 + 增量合并 23 页 + index.md 全量扫描 wikilink，修正 3 处死链（index 中两个双链的文件名与实际文件名不匹配 —— deepseek-recipe→DeepSeekRecipe、smy-seedance-storyboard→SMYSeedanceStoryboard；以及需求可判定性页中一个 Summary- 前缀拼写错误 → 摘要-spec需求设计任务三份文档）；24 个新页面的 Frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块全部校验通过，无孤岛页面
- **归档**: 8 个源文件已全部移动至 raw/09-archive/

## [2026-10-21] sync | 修复自动抓取计划任务（Python 路径失效）
- **根因**: 计划任务 `KnowledgeBaseDailyHarvester` 的 Execute 指向 `D:\Python\python3.14.3\python.exe`，该目录已随 Python 迁移至 mise（现为 `D:\java\mise-software\installs\python\3.15.0`）而删除，任务自 2026-10-20 起启动即失败，LastTaskResult `2147942402`（0x80070002 系统找不到指定的文件）
- **变更**: 新建仓库外 venv `D:\java\KnowledgeBase-venv`（base 为 mise Python 3.15.0），安装 feedparser/requests/PyYAML/beautifulsoup4/html2text；计划任务 Execute 改指该 venv，补上 WorkingDirectory；更新 `scripts/install_scheduler.ps1`（默认时间改 23:00、优先选用 venv、写入 WorkingDirectory）；`.gitignore` 增加 `.venv/`
- **注意**: venv 不能放在知识库目录内 —— 该目录 ACL 带 Sandbox / Low Integrity 标签，SYSTEM 账户启动其中的 `python.exe` 会报 `0xC0000142`（DLL 初始化失败），必须置于 `D:\java\KnowledgeBase-venv`
- **结果**: 手动触发验证通过（LastTaskResult 0），本轮检查 45 条、新增 10 篇，`raw/_daily_digest.md` 与 `scripts/.seen_urls.json` 已刷新
- **附带清理**: 系统 Temp 目录积压导致 pip 临时目录回退到仓库根目录（`pip-unpack-*` / `pip-ephem-wheel-cache-*`）。已清理 7 天前残留 549 项、释放 362.5 MB，pip 缓存目录恢复可写；`.gitignore` 增加对应忽略规则，验证后仓库根目录不再产生残留

## [2026-10-20] ingest | 摄入 1 篇 01-articles 文章（霸榜 GitHub 的 AI 逆向神器：REA + Archify）
- **变更**: 新增 Sources (1): [[摘要-霸榜github-ai逆向神器-rea-archify]]; 增量合并既有页 (4): [[REA]]（+2026-10-19 二次爆火：24.1 万 Star、"提问/检查/读证据/实现/测试"工作流、Notion 剪贴板与 DX-Ball 声音算法官方案例、npx rea-agents setup/doctor 一键安装、GLM-5.3+Archify 最佳实践、"所有 App 都被迫开源了"论断）, [[Archify]]（+设计思路：强类型 JSON 规范→本地验证器→渲染引擎→独立交互式 HTML、npx skills add 安装、与 REA 搭配的逆向出图工作流、配色简约/图形少短板）, [[GLM-5.3]]（+逆向社区首选搭配模型口碑，区别于 Flash 版）, [[OpenClaw]]（+被用作 REA 爆火的热度参照物）; 更新 [[index.md]]（Sources +1 / 更新 4 页）
- **冲突**: 无。Star 数为时间序列差异（[[REA]] 既有页记录 2026-10-13 的 17 万，本篇为 2026-10-19 的 24.1 万），非知识冲突，已按时间增量记录
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-10-20] ingest | 批量摄入 11 篇 01-articles 文章（1Panel 8人团队用法 / 火宝短剧 / Mise 迁移手册 / 京东Codex辞职信与面试题 / Pi Tool 设计原则 / 周一上线许愿式编程与Agent手机 / 人群画像五维适配 / PM四维实战 / OpenCode 密钥外泄 / Claude Code 桌面版嵌套会话 / AI Coding 组件库三路接入）
- **变更**: 新增 Sources (11): [[摘要-1panel-ai网关-8人团队用法]], [[摘要-huobao-drama-短剧平台]], [[摘要-mise开发环境迁移手册]], [[摘要-jd-codex辞职信-agent面试题]], [[摘要-claude-code-pi-tool设计原则]], [[摘要-周一上线-许愿式编程与agent手机]], [[摘要-人群画像决策变量与五维适配]], [[摘要-pm项目管理四维实战]], [[摘要-opencode密钥外泄事件]], [[摘要-claude-code桌面版嵌套会话更新]], [[摘要-ai-coding组件库三路接入]]; 新增 Entities (8): [[HuobaoDrama]], [[Mise]], [[CharacterAI]], [[Scion]], [[STEPXNeo]], [[ModalLabs]], [[Harness²]], [[Mastra]]; 新增 Concepts (5): [[人群策略]], [[人群角色模型]], [[人群场景矩阵]], [[五维适配]], [[项目管理]]; 增量合并既有页 (10): [[1Panel]]（+8 人团队 AI 网关用法）, [[京东]]（+Codex 辞职信事件与 Agent 面试题）, [[PaiCLI]]（+五大工程挑战与简历 v2）, [[OpenCode]]（+密钥外泄安全事件）, [[ClaudeCode]]（+Pi Tool 设计原则、桌面版嵌套会话两大章节）, [[AI网关]], [[多租户隔离]]（+四条纵深）, [[上下文压缩]]（+三档压缩与空闲压缩）, [[API密钥安全]]（+OpenCode 事故与前 30 分钟处置）, [[Worktree]]（+桌面版 worktree 与 `.worktreeinclude` 坑）; 更新 [[index.md]]（Sources +11 / Entities +8 / Concepts +5）
- **冲突**: 无。两处需说明：① [[摘要-1panel-ai网关-8人团队用法]] 与既有 [[摘要-1panel-ai网关独立部署]]（2026-09-18 旧源文件）主题重叠但源文件不同、视角互补，故新建独立 source 页并双向增量合并，不视为冲突；② 工具设计原则文章中的 "Pi Agent" 指 Mario Zechner 的 [[Pi]]（4 核心工具），已按此链接，与 [[PiAgent]] 等同名页区分
- **归档**: 11 个源文件已全部移动至 raw/09-archive/

## [2026-10-19] ingest | 批量摄入 9 篇 01-articles 文章（产品策略四模块 / fbincon状态栏 / MinerU4.0 / try-catch性能实测 / DeepSeek1017 / 四大PersonalAgent实测 / WorkBuddy企微打通 / Felix野心提问法 / GitHub三开源项目）
- **变更**: 新增 Sources (9): [[摘要-产品策略四大模块与竞品分析]], [[摘要-fbincon-claude-code-statusline]], [[摘要-为什么越来越多人用MinerU]], [[摘要-try-catch性能实测]], [[摘要-deepseek-v41-flash-1017]], [[摘要-四大personal-agent实测33委托率]], [[摘要-workbuddy企业微信打通]], [[摘要-野心提问法-felix长文]], [[摘要-github三个开源项目-text-to-cad]]; 新增 Entities (6): [[FelixRieseberg]], [[ClaudeCodeStatusline]], [[藏锋]], [[TextToCad]], [[PdoomVideo]], [[JevChatJarvis]]; 新增 Concepts (10): [[产品定位]], [[产品屋]], [[产品矩阵]], [[产品生命周期]], [[野心提问法]], [[自我效能感]], [[驻场顾问]], [[许愿式编程]], [[多任务进度条]], [[六道门验证]]; 增量合并既有页 (15): [[MinerU]]（+4.0 定位器/四档解析/渐进式读取/Java HTTP 集成/优缺点与场景表）, [[DeepSeek-V4.1-Flash]]（+1017 版本：帕累托改进、自反馈 RL 与许愿式编程、Search/Fetch API 5元/千次与 2026-11-01 计费节点）, [[WorkBuddy]]（+企微深度打通一句话闭环实测与驻场顾问范式）, [[Dots]]（+单对话框/单机绑定/登录态复用三缺陷与 33% 委托率实测）, [[GrokBot]]（+无本地 Computer Use 短板实测）, [[Manus]]（+Cue 无本地 Computer Use 实测）, [[卡尔的AI沃茨]]（+四款 Personal Agent 实测与提示语三件套）, [[怪哥]]（+企微打通体验与驻场顾问判断）, [[老章]]（+野心提问法拆解）, [[程序汪]]（+GitHub 三开源项目盘点）, [[苏三]]（+MinerU 4.0 文章来源）, [[小哈]]（+try catch 性能实测来源）, [[Anthropic]]（+Felix Rieseberg 关联）, [[Jev]]（+同名不同物消歧说明）, [[POD与POP]]（+3C/FAB 竞品分析与 POD 壁垒判据）; 更新 [[index.md]]（Sources +9 / Entities +6 / Concepts +10）
- **冲突**: 无真正知识冲突。两处需说明：① [[摘要-try-catch性能实测]]（小哈，性能实测视角）与既有 [[摘要-try-catch-异常边界]]（胖虎，设计视角）为同主题不同文章，互补不矛盾，故新建独立 source 页；② 歧义待查——《花两千踩坑四大Personal Agent》原文将 Muse 写作"Google Muse"（语境：用 Gemini Spark 开通、"Google 的东西不适合采集国内平台"），与本库 [[MetaMuse]]（Meta 的 Muse）是否同一产品无法判定，已按原文记录并在 [[摘要-四大personal-agent实测33委托率]] 标注待查，未新建实体以免误合并；另 [[Jev]]（TypeSafe 判断模型）与开源安卓应用 jev-chat-jarvis 同名不同物，已新建 [[JevChatJarvis]] 并双向加消歧标注
- **归档**: 9 个源文件已全部移动至 raw/09-archive/

## [2026-10-15] ingest | 摄入 3 篇 01-articles 文章（Agent 需求澄清 / 游戏即 Harness / AI 编译器面试题）
- **变更**: 新增 Sources (3): [[摘要-用户需求模糊时Agent怎么澄清]], [[摘要-你的游戏本身就是Harness]], [[摘要-张江芯片员工与AI编译器面试题]]; 新增 Entities (18): [[KyleKukshtel]], [[Cantata]], [[Depot]], [[odiff]], [[samply]], [[leikooo]], [[Triton]], [[CUDA]], [[StableHLO]], [[Helion]], [[cuTile]], [[ChrisLattner]], [[ByteIR]], [[Flux]], [[TritonDistributed]], [[AscendC]], [[CANN]], [[寒武纪]]; 新增 Concepts (23): [[需求澄清]], [[DiscoverableFacts]], [[偏好与取舍]], [[AskUserQuestion]], [[Assumptions假设清单]], [[命令模式]], [[FatStruct]], [[图像差分]], [[无头模拟内核]], [[纯文本性能分析]], [[上下文污染]], [[外部化数据管理]], [[Agent迭代飞轮]], [[AI编译器]], [[GPU架构]], [[GPU存储层级]], [[MLIR]], [[DSL]], [[TMA]], [[线程块簇]], [[张量内存]], [[访问合并]], [[算力红利]]; 增量合并既有页 (12): [[Codex]]（+Plan 模式未知信息二分法 Discoverable facts/Preferences、request_user_input 只允许 root 线程、codex exec 下 elicitation 自动取消、Assumptions 假设清单兜底）, [[ClaudeCode]]（+AskUserQuestion 源码级拆解：Schema 四条约束/复用权限审批通道/未决 Promise 挂起；+"Never ask what you could find out by reading the code"；+通用 Harness 无法与被改造对象内核对话的短板）, [[Pi]]（+questionnaire 默认 allowOther 与 TUI 模式检查）, [[计划模式]]（+AskUserQuestion 三条工具层设计）, [[Harness]]（+"你的游戏本身就是 Harness"领域定制论断七原则）, [[HarnessEngineering]]（+领域定制 Harness 章节：把被改造对象本身变成 Agent 可作业形态）, [[ContextEngineering]]（+接龙式重放机制、上下文污染定义、高分辨率截图像素级污染案例）, [[确定性]]（增量合并游戏工程语境：全局单一种子源、状态 100% 精确还原、存档读档试金石，与企业决策确定性并列分节）, [[LLVM]]（+AI 场景抽象层次短板：无多维张量与循环嵌套、矩阵乘法退化为标量嵌套，及 MLIR 补齐方式）, [[NVIDIA]]（+PTX→SASS/cubin 指令链、Hopper 132SM 与 Blackwell 180GB HBM3e 规格、CUDA 13.1 cuTile 生态）, [[昇腾]]（+triton-ascend 迁入 triton-lang 官方组织与 3.2.0 正式版、CANN 社区版 9.0.0、Ascend C 底层算子路线）, [[字节跳动]]（+算力底座开源项目 ByteIR/Flux/TritonDistributed 与实测吞吐数字）, [[Meta]]（+Helion 高层 GPU 算子框架）; 更新 [[index.md]]（Sources +3 / Entities +18 / Concepts +23）
- **冲突**: 无。一处需说明：[[确定性]] 页面原记录的是"企业级决策模型需要确定性而非多样性"（Jev 语境），本次新增的是"游戏状态 100% 精确还原"（游戏工程语境）。两者语义同源（输出可预期、可复现），仅应用场景不同，未构成矛盾，故按增量合并处理并在页内分节标注两个语境，未新建重复页面
- **归档**: 3 个源文件已全部移动至 raw/09-archive/

## [2026-10-14] ingest | 补归档 RAG 文章重发版（苏三 2026-10-14 转发楼仔原文）
- **变更**: 更新 [[摘要-一文讲透RAG原理优化与落地]]（补充版本说明：原版楼仔 2026-09-23 / 重发版苏三说技术 2026-10-14，仅首尾引流文案不同、正文六章一致；frontmatter sources 更新为两个归档路径）; raw 源文件已移动至 raw/09-archive/一文讲透 RAG：原理、优化与落地（苏三重发版）.md
- **冲突**: 无 — 重发版与原版内容一致，未产生新知识，无需新建或合并实体/概念页
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-10-14] ingest | 批量摄入 5 篇文章（GitHub开源AI宝典/蚂蚁灵光新版PersonalAgent/红绿灯提示语/WorkBuddy云端自动签到/MQTT生产实战开篇）
- **变更**: 新增 Sources (5): [[摘要-github开源ai宝典6本]], [[摘要-蚂蚁灵光内测新版personal-agent]], [[摘要-红绿灯提示语]], [[摘要-workbuddy自动签到云端]], [[摘要-mqtt生产实战开篇]]; 新增 Entities (9): [[深入理解AIAgent]], [[AgenticDesignPatterns]], [[IT规划师]], [[MQTTnet]], [[EMQX]], [[Mosquitto]], [[金山文档]], [[晓庄AI创业笔记]], [[GoodCaseAI]]; 新增 Concepts (11): [[云电脑]], [[Agent基础设施]], [[Gartner曲线]], [[QoS]], [[遗嘱消息]], [[CleanSession]], [[KeepAlive]], [[红绿灯提示语]], [[AirScript]], [[AIInfra]], [[强化学习]]; 增量合并既有页 (7): [[蚂蚁灵光]]（新版 Personal Agent 内测：云电脑架构/接管 Agent 实测/增长纪录/赛道判断/陈宇森背书）, [[personal-ai-agent]]（+灵光新版、Personal Agent = Harness+基础设施+垂直工具公式、Gartner 曲线阶段判断）, [[WorkBuddy]]（+Buddy 加油站签到机制/AirScript 云端签到四步/接口逆向细节/令牌自续期/安全提醒）, [[卡尔的AI沃茨]]（+红绿灯提示语方法论/GoodCase.ai）, [[逛逛GitHub]]（+六本开源 AI 教材盘点）, [[MQTT协议]]（+四大选型理由/六大生产坑/MCP over MQTT/六阶段学习路线）, [[Harness]]（+《深入理解 AI Agent》"模型之外的工程能力才是竞争力"论断）; 更新 [[index.md]]（Sources +5 / Entities +9 / Concepts +11）
- **冲突**: 无。一处背景信息注意：[[摘要-mqtt生产实战开篇]] 中"几个大厂停止运营龙虾"与既有 [[OpenClaw]] 页记录的封装层退潮为同一事实链，未新增冲突；[[蚂蚁灵光]] 页内"钉钉 CEO 陈宇森"按原文记录（灵光官方未发正式声明，本文为内测体验解读）
- **归档**: 5 个源文件已全部移动至 raw/09-archive/

## [2026-10-13] ingest | 摄入 10 篇 01-articles 文章（MySQL索引/财务指标/产品定义/Electron桌面AI/IntelligentUI/AIPM Lab/Agent Memory/dsh插件生态/WorkBuddy次卡本/XXL-JOB接入AI）
- **变更**: 新增 Sources (10): [[摘要-mysql索引失效8个场景]], [[摘要-财务数字化100个核心指标]], [[摘要-产品定义三层方法论]], [[摘要-electron41-vite8-deepseek桌面ai]], [[摘要-intelligent-ui模型交互界面]], [[摘要-aipm-lab产品经理工作台]], [[摘要-一文搞懂agent-memory]], [[摘要-dsh插件生态解析]], [[摘要-workbuddy次卡本小程序]], [[摘要-xxl-job接入ai]]; 新增 Entities (7): [[Letta]], [[MemGPT]], [[AIPMLab]], [[蚂蚁灵光]], [[腾讯吐司]], [[微信小微]], [[抖音AI工坊]]; 新增 Concepts (15): [[最左匹配原则]], [[索引失效]], [[财务数字化指标]], [[产品定义]], [[StopDoingList]], [[POD与POP]], [[IntelligentUI]], [[手搓AI应用]], [[AI产品经理工作台]], [[Agent记忆三型]], [[Token级记忆]], [[插件生态]], [[PMF]], [[AI执行器]], [[SSE流式输出]]; 增量合并既有页 (15): [[AgentMemory]]（补记忆三型/Token-level/生命周期/RAG边界）, [[Mem0]], [[ClaudeCode]]（文件系统记忆路线）, [[DeepSeekHarness]]（插件生态全量数据+semver陷阱）, [[XXL-JOB]]（AI执行器）, [[Ollama]], [[Dify]], [[OpenAI]]（IntelligentUI+SDK标准接口）, [[ChatGPT]], [[WorkBuddy]]（小程序开发能力+次卡本案例）, [[Electron]], [[Vite]], [[DeepSeek-V4.1-Flash]]（桌面客户端接入实证）; 更新 [[index.md]]
- **冲突**: 无 — [[DeepSeek-V4.1-Flash]] 接入文档中模型名一处写作 `deepseek-flash`（正文标题为 V4.1-Flash），已在来源页按原文保留并标注疑为笔误，未与既有 V4.1-Flash 记录冲突
- **归档**: 10 个源文件已全部移动至 raw/09-archive/

## [2026-10-12] ingest | 摄入 17 篇文章（WorkBuddy/生图Skill/Agent幻觉/豆包/PM需求/体验评测/Seedance/Quarkus/语音输入/并发/SSO）
- **变更**: 新增 Sources (16): [[摘要-workbuddy-15技能推荐-10月]], [[摘要-workbuddy文件浏览器人机双写实测]], [[摘要-生图skill字典化]], [[摘要-data-inspector数据分析skill]], [[摘要-personal-agent-open-source-alternatives]], [[摘要-agent-hallucination-governance]], [[摘要-doubao-work-travel-ppt]], [[摘要-doubao-work-replace-20-apps]], [[摘要-pm-finding-real-requirements]], [[摘要-ai-product-experience-evaluation]], [[摘要-claude-gpt-video-seedance-moat]], [[摘要-openai-mathematician-anxiety]], [[摘要-quarkus-cloud-native]], [[摘要-ai-voice-input-8-apps]], [[摘要-os-thread-scheduler-runtime]], [[摘要-multi-account-unified-login]]; 新增 Entities (11): [[Waza]], [[UIUXProMax]], [[HandrawStyle]], [[AwesomeGptImage2]], [[DataInspector]], [[Rakazo]], [[OpenDots]], [[剪映]], [[Quarkus]], [[OpenLess]], [[千问输入法]]; 新增 Concepts (14): [[生图提示词结构化]], [[Skill安全红线]], [[Agent幻觉]], [[意图驱动软件]], [[浏览器录制回放]], [[需求翻译方法论]], [[AI体验评测]], [[视频模型全链路布局]], [[AI对学术职业的冲击]], [[构建期处理]], [[G-M-P调度]], [[GIL]], [[一键登录]], [[统一账号体系]]; 更新既有页: [[WorkBuddy]], [[HumanizerZh]], [[程序员小灰]], [[冰河]], [[DoubaoWork]], [[豆包工作]], [[personal-ai-agent]], [[OpenMuse]], [[GrokBot]], [[ArminRonacher]], [[ClaudeCode]], [[Codex]], [[PiAgent]], [[Seedance]], [[Astra]], [[可灵]], [[MiniMax]], [[AI产品经理老猫]], [[代码做视频]], [[3D运镜预演]], [[AI数学证明]], [[摘要-服务器入侵应急处置]], [[服务器入侵应急响应]], [[摘要-sso-single-sign-on]], [[输入法入口]], [[语音AI]]; 更新 [[index.md]]
- **冲突**: 1 处 — [[AI数学证明]] 问题规模口径（旧：约 1.2 万个开放问题 vs 新：约四千道问题），已按用户决策（方案 A）在页面 `## 知识冲突` 区块并列保留两种说法，标注为"尝试过 vs 最终涉及"的口径差异
- **归档**: 17 个源文件已全部移动至 raw/09-archive/（其中《2026-10-08 服务器被入侵怎么办》为既有文章重发，已合并入 [[摘要-服务器入侵应急处置]]）

## [2026-09-29] ingest | 摄入 5 篇文章（IDEA插件/DSH桌面版/豆包VibeCoding/Marvis/Skill精选）
- **变更**: 新增 Sources: [[摘要-idea-2026-2-必装插件-top100]], [[摘要-dsh桌面版-electron源码解析]], [[摘要-豆包vibe-coding淘宝宣传页]], [[摘要-marvis团队管家升级]], [[摘要-claude-code-skill删80%精选]]; 新增 Entities: [[Marvis]], [[通义灵码]], [[GitHubCopilot]], [[antigravity-awesome-skills]], [[安全沼]], [[Electron]]; 新增 Concepts: [[Logpoints]], [[everything-is-a-plugin]], [[Skill描述预算]], [[团队管家]]; 更新 Entities: [[苏三]], [[IntelliJIDEA]], [[DeepSeekHarness]], [[沉默王二]], [[Cordis]], [[码哥字节]], [[豆包工作]], [[腾讯]], [[WorkBuddy]], [[Superpowers]], [[Seedance]]; 更新 [[index.md]]
- **冲突**: 无（DSH 桌面版源码解析与既有 [[摘要-deepseek-harness桌面客户端]] 为不同作者不同视角，并存不冲突）
- **归档**: 5 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 ping 命令高级用法文章
- **变更**: 新增 [[摘要-ping命令高级用法]]; 新增 Entities: [[ping命令]]; 新增 Concepts: [[网络连通性测试]], [[TTL]], [[DOS攻击]], [[NetBIOS]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 TradingAgents 多智能体金融研究框架文章
- **变更**: 新增 [[摘要-部署TradingAgents多智能体金融研究框架]]; 新增 Entities: [[TradingAgents]]; 新增 Concepts: [[多智能体金融研究]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 Jev模型后训练视角文章
- **变更**: 新增 [[摘要-大厂后训练视角看Jev模型更新]]; 更新 Entities: [[Jev]]; 更新 Concepts: [[RLCD]], [[SystemOne]], [[后训练]]; 新增 Concepts: [[校准决策]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 awesome-seedance AI视频提示语模版开源文章
- **变更**: 新增 [[摘要-awesome-seedance AI视频提示语模版开源]]; 新增 Entities: [[awesome-seedance]]; 新增 Concepts: [[AI视频提示语]], [[视频模版]]; 更新 Concepts: [[Skills]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 Jev模型爆火分析文章
- **变更**: 新增 [[摘要-新模型Jev爆火分析]]; 更新 Entities: [[Jev]]; 新增 Concepts: [[判断模型]], [[Agent中间步骤]]; 更新 Concepts: [[上下文压缩]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 Qoder Sites原型发布工具文章
- **变更**: 新增 [[摘要-Qoder Sites原型发布工具]]; 更新 Entities: [[Qoder]]; 新增 Entities: [[QoderSites]]; 新增 Concepts: [[AI生成能力进生产管线]], [[原型发布]], [[同链接重新发布]], [[反馈数据持久化]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 AI桌面宠物提升幸福感文章
- **变更**: 新增 [[摘要-AI桌面宠物提升幸福感]]; 新增 Concepts: [[AI桌面宠物]], [[桌面视频壁纸]], [[情绪价值]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 Jev爆火对具身智能影响分析文章
- **变更**: 新增 [[摘要-Jev爆火对具身智能影响分析]]; 更新 Entities: [[Jev]]; 新增 Entities: [[SystemOneModels]]; 新增 Concepts: [[具身智能]], [[模型分工]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-23] ingest | 摄入 一文讲透RAG原理优化与落地文章
- **变更**: 新增 [[摘要-一文讲透RAG原理优化与落地]]; 更新 Concepts: [[RAG]], [[混合检索]], [[Rerank]], [[AgenticRAG]], [[元数据过滤]]; 新增 Concepts: [[Chunk分块]], [[Embedding向量化]], [[向量检索]], [[ContextualRetrieval]]; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 1 个源文件待移动至 raw/09-archive/

## [2026-09-22] ingest | 批量摄入 14 篇文章（豆包浏览器录制 / INSERT-INTO-SELECT事故 / AI客服两年实战 / Jev判断模型 / Perplexity拆解 / 阶跃星辰Step5 / Agent平台哲学 / FDE分析 / Jev试用心得 / 冰河open-system / 提示词粉色大象 / Jev工程实践 / Jev讲透 / 苏三Jev分析）
- **变更**:
  - 新增 Sources: 14 个摘要页面：[[摘要-豆包工作浏览器录制回放skill]]、[[摘要-insert-into-select迁移数据事故]]、[[摘要-生产级ai客服两年实战]]、[[摘要-jev判断模型路线分析]]、[[摘要-perplexity产品拆解]]、[[摘要-阶跃星辰step5-preview]]、[[摘要-agent平台两种哲学-weknora-molio]]、[[摘要-fde产品经理要不要跟]]、[[摘要-jev新决策模型试用心得]]、[[摘要-冰河open-system微服务开放平台]]、[[摘要-提示词粉色大象效应]]、[[摘要-jev工程实践判断题拆出来]]、[[摘要-jev全网爆火讲透]]、[[摘要-为什么越来越多人用jev-苏三]]
  - 新增 Entities: 6 个：[[Jev]]、[[TypeSafeAI]]、[[Perplexity]]、[[FDE]]、[[Molio]]、[[空气小猪]]
  - 新增 Concepts: 7 个：[[RLCD]]、[[SystemOne]]、[[粉色大象效应]]、[[剪枝优化]]、[[闭集白名单]]、[[快慢分工]]、[[置信度校准]]
  - 更新 [[index.md]]: Sources +14 / Entities +6 / Concepts +7
- **冲突**: 无
- **归档**: 14 个源文件待移动至 raw/09-archive/

## [2026-09-20] ingest | 批量摄入 19 篇文章（1Panel AI网关 / Tripo 3D / LlamaIndex+PG RAG / Zvec 多平台 / 中美 Agent 开放 / AI 协作协议 / Flova 电商视频 / WorkBuddy 12 技巧 / MiniMax Code CLI / Qovest 金融 / 豆包座舱 / WeChat AHP / 上下文工程 / Anthropic 生物模型 / Kimi 路线 / Seed-2.1-pro / 腾讯乐享 / 10 道 Agent 面试题 / Kimi Code）
- **变更**:
  - 新增 Sources: 19 个摘要页面：[[摘要-1panel-ai网关独立部署]]、[[摘要-gpt6-tripo-清明上河图3d游戏]]、[[摘要-llamaindex-postgresql-rag持久化]]、[[摘要-zvec-多平台支持全景]]、[[摘要-中美头部agent走向开放]]、[[摘要-ai协作协议三层框架]]、[[摘要-flova-电商视频工作流]]、[[摘要-workbuddy-12条使用技巧]]、[[摘要-minimax-code-cli开源]]、[[摘要-阿里qovest金融投研agent]]、[[摘要-豆包座舱助手]]、[[摘要-wechat-ahp]]、[[摘要-工作记忆vs长期记忆上下文工程]]、[[摘要-anthropic优化生物模型]]、[[摘要-kimi向左claude-gpt向右]]、[[摘要-seed-2-1-pro升级实测]]、[[摘要-workbuddy-腾讯乐享知识库]]、[[摘要-10道ai-agent高频面试题]]、[[摘要-kimi-code桌面版体验]]
  - 新增 Entities: 12 个：[[1Panel]]、[[Tripo]]、[[Flova]]、[[Qovest]]、[[WeChatAHP]]、[[MiniMaxCode]]、[[KimiCode]]、[[Seed-2.1-pro]]、[[腾讯乐享]]、[[豆包座舱助手]]、[[Blender]]、[[Three.js]]
  - 新增 Concepts: 32 个：[[AI网关]]、[[CoT]]、[[Self-Refine]]、[[RRF]]、[[Pass@k]]、[[Pass^k]]、[[ContextRot]]、[[Lost-in-the-Middle]]、[[MCP协议]]、[[单Agent]]、[[多Agent]]、[[工具路由]]、[[上下文溢出]]、[[KV Cache]]、[[AI Native]]、[[组织协议]]、[[智能座舱]]、[[手车互联]]、[[知识治理]]、[[文档半衰期]]、[[AI金融投研]]、[[Agent平台化]]、[[Turn Loop]]、[[Hook机制]]、[[扩展注册表]]、[[动画重定向]]、[[绑骨]]、[[进程内向量数据库]]、[[元数据过滤]]、[[kernel优化]]、[[蛋白设计]]
  - 增量更新 Entities: [[WorkBuddy]]（+12 条使用技巧/腾讯乐享知识库）、[[DoubaoWork]]（+Flova 接入）、[[Kimi]]（+Kimi Code 桌面客户端/金融方案）、[[MiniMax]]（+开源 Code CLI）、[[Pi]]（+作为 MiniMaxCode 底层框架）、[[Claude]]（+产品合并路线/优化生物模型）、[[ChatGPT]]（+产品合并路线）、[[Anthropic]]（+优化生物模型）、[[OpenAI]]（+开放 Codex Harness）、[[腾讯]]（+开放 WorkBuddy 基座）、[[Doubao]]（+豆包座舱助手）、[[VolcEngine]]（+豆包座舱助手）、[[Tesla]]（+接入豆包大模型）、[[Codex]]（+开放 Harness）、[[ClaudeCode]]（+开放 Agent SDK）、[[Doubao-Seed-2.1-Pro-0915]]（+升级实测）
  - 增量更新 Concepts: [[上下文工程]]（+长对话收口/上下文管理）、[[长期记忆]]（+与工作记忆对比/Mem0/Zep/LangMem）、[[ContextEngineering]]（+长对话收口）
  - 更新 [[index.md]]: Sources +19 / Entities +12 / Concepts +32
- **冲突**: 无
- **归档**: 19 个源文件已移动至 raw/09-archive/

## [2026-09-18] ingest | 批量摄入 7 篇文章（RustFS GA / INSERT-INTO-SELECT事故 / Java AI框架选型 / LlamaIndex RAG入门 / Codex MCP额度优化 / 成本核算系统设计 / JVM Fast Throw）
- **变更**:
  - 新增 Sources: 7 个摘要页面：[[摘要-rustfs-ga正式版]]、[[摘要-insert-into-select数据迁移事故]]、[[摘要-java-ai框架选型指南-苏三]]、[[摘要-llamaindex-rag向量检索入门]]、[[摘要-codex-mcp额度优化邪修方法]]、[[摘要-成本核算系统设计全流程]]、[[摘要-jvm-fast-throw异常堆栈丢失]]
  - 新增 Concepts: 3 个：[[INSERT-INTO-SELECT锁表]]、[[FastThrow]]、[[成本核算]]
  - 增量更新 Entities: [[RustFS]]（+GA正式发布/NVIDIA合作/S3 Tables/性能数据/Spring Boot对接/MinIO迁移三条路径）、[[MinIO]]（+mc仓库归档信息）、[[LlamaIndex]]（+新来源）、[[Codex]]（+MCP额度优化邪修方法工作流）
  - 更新 [[index.md]]: Sources +7 / Concepts +3
- **冲突**: 无
- **归档**: 7 个源文件已移动至 raw/09-archive/

## [2026-09-17] ingest | 摄入服务器无 Telnet 时验证 IP+端口连通性指南
- **变更**:
  - 新增 Sources: 1 个摘要页面：[[摘要-服务器无Telnet时验证IP端口连通性]]
  - 新增 Concepts: 2 个：[[端口连通性诊断]]、[[Telnet替代方案]]
  - 更新 [[index.md]]: Sources +1 / Concepts +2
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-17] ingest | 批量摄入 5 篇文章（WorkBuddy/豆包对比 / AIXTV 聊斋 / Doubao-Seed-2.1-pro-0915 / Ubuntu Docker 全栈 / DeepSeek V4.1-Flash Harness 横评）
- **变更**:
  - 新增 Sources: 5 个摘要页面：[[摘要-豆包工作vs-workbuddy-竞争分析]]、[[摘要-aixtv-聊斋动画制作]]、[[摘要-doubao-seed-2-1-pro-0915实测]]、[[摘要-ubuntu-docker-全栈部署实录]]、[[摘要-deepseek-v4-1-flash-harness横评]]
  - 新增 Entities: 9 个：[[AIXTV]]、[[Doubao-Seed-2.1-Pro-0915]]、[[DeepSeek-V4.1-Flash]]、[[Next.js]]、[[怪哥]]、[[月鹿造物]]、[[卡尔的AI沃茨]]、[[码农刚子]]、[[老章]]
  - 新增 Concepts: 10 个：[[模型超市策略]]、[[飞轮效应]]、[[AI漫剧工作流]]、[[QBS法]]、[[1M上下文]]、[[Tool幻觉]]、[[Harness差异化]]、[[国内源三件套]]、[[DaoCloud加速器]]、[[DockerCompose生产配置]]
  - 增量更新 Entities: [[WorkBuddy]]（+与豆包工作竞争分析/模型超市策略/飞轮效应/可复制性章节）、[[DoubaoWork]]（+与 WorkBuddy 竞争分析/短板/两招追赶路径/战略选择本质）、[[DeepSeek-V4]]（+V4.1-Flash 升级与 Harness 差异化章节）、[[DeepSeekHarness]]（+V4.1-Flash 在 DSH 不同模式下表现/横评对比表/反常识发现）、[[ClaudeCode]]（+作为 DeepSeek-V4.1-Flash 最佳 Harness 搭档章节/综合第一数据）、[[Seedance2.5]]（+在 AIXTV 中应用/与 Doubao-Seed-2.1-Pro-0915 工作流章节）、[[Docker]]（+Ubuntu 22.04 全栈部署/国内源三件套/生产配置/踩坑表章节）、[[FastAPI]]（+Docker 部署生产实践章节）、[[VolcEngine]]（+Seed 模型升级章节）、[[SimonWillison]]（+Space Invaders 测试原题来源）
  - 更新 [[index.md]]: Sources +5 / Entities +9 / Concepts +10
- **冲突**: 无
- **归档**: 5 个源文件已移动至 raw/09-archive/

## [2026-09-17] ingest | 摄入 JDK 27 正式发布文章
- **变更**:
  - 新增 Sources: 1 个摘要页面：[[摘要-jdk27-正式发布-人麻了]]
  - 新增 Entities: 3 个：[[JDK27]]、[[Oracle]]、[[SuSan]]
  - 新增 Concepts: 6 个：[[G1 GC]]、[[Compressed OOP]]、[[Post-quantum cryptography]]、[[Lazy Constant]]、[[Structured Concurrency]]、[[Vector API]]
  - 更新 [[index.md]]: Sources +1 / Entities +3 / Concepts +6
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-16] ingest | 批量摄入 4 篇文章（ES 深度分页 / OAuth 2.0 第三方登录 / WorkBuddy 15 技能推荐 / WorkBuddy 自生长知识库）
- **变更**:
  - 新增 Sources: 4 个摘要页面：[[摘要-elasticsearch-深度分页]]、[[摘要-oauth2-第三方登录]]、[[摘要-workbuddy-15技能推荐]]、[[摘要-workbuddy-obsidian-知识库]]
  - 新增 Entities: 3 个：[[QQ互联]]、[[程序员小灰]]、[[ClaudeObsidian]]
  - 新增 Concepts: 5 个：[[深度分页]]、[[SearchAfter]]、[[PIT]]、[[Scroll]]、[[State-CSRF防护]]
  - 增量更新 Entities: [[Elasticsearch]]（+深度分页问题章节：两阶段查询原理/四大方案对比/调大窗口不推荐）、[[OAuth2]]（+四角色模型/四大授权模式/数据库三方案/GitHub+QQ 实战/CSRF 防护）、[[WorkBuddy]]（+Skills 生态推荐 15 个技能/个人知识库搭建教程）、[[GitHub]]（+OAuth 2.0 第三方登录支持章节：三个核心 URL/配置流程/登录流程）、[[Obsidian]]（+AI Agent 联动的知识库模式/相关 Skills）、[[小哈]]（+2 篇新文章：ES 深度分页/OAuth 2.0 第三方登录）、[[苏三]]（+1 篇新文章：WorkBuddy 搭建个人知识库）
  - 增量更新 Concepts: [[LLMWiki]]（+WorkBuddy + Obsidian 平民实现）、[[自生长知识库]]（+WorkBuddy + Obsidian 平民实现/验证自生长三问/5 条自检标准）
  - 更新 [[index.md]]: Sources +4 / Entities +3 / Concepts +5
- **冲突**: 无
- **归档**: 4 个源文件已移动至 raw/09-archive/


- **变更**:
  - 新增 Sources: 8 个摘要页面：[[摘要-产品经理的三道门]]、[[摘要-穿透查询升级为穿透管控]]、[[摘要-就业率与AI时代三件事]]、[[摘要-让AI真正赋能企业初探]]、[[摘要-zvec-grep-本地搜索基础设施]]、[[摘要-ADrive-字节发布智能网盘]]、[[摘要-OpenAI总裁Brockman最新采访]]、[[摘要-Codex最新焚诀-GPT-6-Astra瘦身指南]]
  - 新增 Entities: 8 个：[[GregBrockman]]、[[ADrive]]、[[腾讯网盘]]、[[ZvecGrep]]、[[Zvec]]、[[NavierStokes]]、[[Lean]]
  - 新增 Concepts: 5 个：[[产品经理三道门]]、[[穿透式管理]]、[[AI杠杆效应]]、[[Agent中枢]]、[[DefenderWindow]]
  - 增量更新 Entities: [[GPT-6]]（+Brockman 采访补充：Computer Use 是跃升钥匙/10000 agent 解 Navier-Stokes/防御者窗口/10亿美元安全计划；+焚诀瘦身四方向）、[[Codex]]（+焚诀实操：两步提示词/四个优化方向/两个自检清单/显式授权例子）、[[OpenAI]]（+Brockman a16z 访谈核心观点 8 条）、[[字节跳动]]（+ADrive 智能网盘发布）、[[VolcEngine]]（+ADrive 打造方身份）、[[腾讯]]（+腾讯网盘启动研发+网盘 AI 大战行业信号）
  - 增量更新 Concepts: [[AGI]]（+Brockman 判断依据+Computer Use 钥匙+Navier-Stokes 证据+15 亿弃用用户信号+预测大概率会错）、[[ComputerUse]]（+Astra 时代跃升关键+2015-11 内部会议溯源+与 MCP/CLI 对照+Codex Computer Use 的关系）、[[MCP]]（+Agent 中枢作为员工 AI 发布协议+zvec-grep 作为本地搜索基础设施的接入层）、[[Skills]]（+焚诀瘦身反面案例+Skill 描述自检清单）、[[AGENTS-md]]（+Astra 时代瘦身反面例子+读文档加条件+显式授权+自检清单）
  - 更新 [[index.md]]: Sources +8 / Entities +7 / Concepts +6
- **冲突**: 无
- **归档**: 8 个源文件已移动至 raw/09-archive/


- **变更**:
  - 新增 Sources: 6 个摘要页面：[[摘要-huashu-report-skill]]、[[摘要-weknora-微信ai知识库开源]]、[[摘要-codex-gpt6-astra额度优化]]、[[摘要-gpt-image-2-5-提示词教程]]、[[摘要-openwiki-为什么越来越多人用]]、[[摘要-itext9-java-pdf]]
  - 新增 Entities: 5 个：[[Huashu-Report]]、[[WeKnora]]、[[GPT-Image-2.5]]、[[DeepAgents]]、[[iText9]]
  - 新增 Concepts: 3 个：[[Claims溯源]]、[[编译器模式vs解释器模式]]、[[报告原型分类]]
  - 更新 Entities: [[OpenWiki]]（由 OKF 采用者简介扩展为完整实体：三层架构/五步生成流程/增量更新/CI 自动化/十大优点五大缺点/适用场景）、[[花叔]]（+huashu-report 章节与对 Skill 价值的核心判断）、[[Codex]]（+额度消耗快不等于模型变贵章节：1599 万 token 实测/三类调整/两个防坑点）、[[腾讯]]（+WeKnora 开源企业知识底座与微信入口战略）、[[小锋]]（+iText 9 与实用取向选型观）
  - 更新 Concepts: [[LLMWiki]]（+OpenWiki 为首个完整工程实现/为 Agent 写文档不是为人写文档）、[[上下文压缩]]（+Codex 自动压缩四参数配置与「不要无限续任务」结论）
  - 更新 [[index.md]]：Sources +6 / Entities +5 / Concepts +3
  - 重复副本处理：`SpringBoot中获取真实客户端IP的终极方案，99%的人都没做对！.md` 为已摄取文章（2026-08-12 摄入，见 [[摘要-springboot获取真实客户端ip]]）的重复剪藏副本，内容一致，仅归档不再重复编译
- **冲突**: 无实质知识冲突。一处来源归属差异已记录：[[摘要-springboot获取真实客户端ip]] 原记录作者为「小哈学Java」（关联 [[小哈]]），而本次重复副本的 frontmatter 标注来源公众号为「Java专栏」（2026-09-14 12:20），疑为同一篇文章被不同账号转载，未覆盖原页面记录
- **归档**: 7 个源文件已移动至 raw/09-archive/

## [2026-09-08] query | Matt Pocock Skills 好用吗
- **输出**: 即时回答未保存
- **内容**: 综合评价 Matt Pocock Skills 的设计哲学、核心能力、优缺点与适用场景
- **引用**: [[摘要-mattpocock-skills]]、[[摘要-matt-openspec配合开发教程]]、[[openspec-matt-skills-execution-workflow]]、[[optimal-framework-combination-heavy-project]]

## [2026-09-07] query | OpenSpec + Matt 轻量执行的 init 与 setup 配置 FAQ
- **输出**: 已保存至 [[openspec-matt-lightweight-setup-faq]]
- **内容**: 回答两个实操问题——(1) OpenSpec 管规划 + Matt 只用 tdd/code-review 时，OpenSpec 必须 init 而 Matt 没有 init 步骤；(2) `/setup-matt-pocock-skills` 生成的 `domain.md`/`issue-tracker.md`/`triage-labels.md` 在轻量组合下无用可删，因为这三个文件服务的是 Matt 工程类 skill（to-tickets/triage/wayfinder/to-spec），而 tdd/code-review 不依赖它们
- **引用**: [[OpenSpec]]、[[MattPocock]]、[[mattpocock-skills]]、[[TDD]]、[[code-review]]、[[openspec-matt-skills-execution-workflow]]、[[agent-spec-framework-comparison-and-matt-skills-workflow]]、[[optimal-framework-combination-heavy-project]]
- **变更**: 新增 Syntheses: [[openspec-matt-lightweight-setup-faq]]; 更新 [[index.md]]（Syntheses +1）
- **冲突**: 无

## [2026-09-07] query | 用 Node 22 安装 skills 后切回 Node 20 使用是否可行
- **输出**: 引用 [[MattPocock]]、[[mattpocock-skills]]、[[AgentSkills]]、[[openspec-matt-skills-execution-workflow]]、[[Node.js]]; 结论可行——skills 包只是安装器，产出物是 .claude/skills/ 下的 SKILL.md 纯文本文件，运行时由 Agent（Claude Code/Codex，Node ≥18）加载，不再依赖 skills 包本身; 即时回答未保存

## [2026-09-07] query | Matt Pocock Skills (skills.sh) 在 Node 20.18.0 能否运行
- **输出**: 引用 [[MattPocock]]、[[mattpocock-skills]]、[[Node.js]]、[[openspec-matt-skills-execution-workflow]]; 知识库无版本要求记录，降级声明后经 npm `engines` 字段验证——`skills` 包 1.5.0~1.5.18 要求 Node >= 18（20.18.0 可用），1.5.19+（2026-07-16 起）要求 Node >= 22.20.0（20.18.0 会报 EBADENGINE）; 即时回答未保存


- **变更**:
  - 新增 Sources: 6 个摘要页面：[[摘要-es-事务支持面试题]]、[[摘要-gpt6-astra实测体验]]、[[摘要-千问lora-sft微调指南]]、[[摘要-企业级权限设计-用户组加功能权限]]、[[摘要-ai这么猛产品经理还能进吗]]、[[摘要-gpt6-自训练信号]]
  - 新增 Entities: 1 个：[[GPT-6]]
  - 新增 Concepts: 1 个：[[LoRA]]
  - 更新 Entities: [[Elasticsearch]]（+ACID 事务不支持章节）、[[OpenAI]]（+GPT-6 Astra/Stargate）、[[Qwen]]（+Qwen3.5-0.8B LoRA-SFT 微调）
  - 更新 Concepts: [[rbac]]（+企业级权限设计主干章节，ABAC/ReBAC/TAPD/Jira 关联）
  - 更新 [[index.md]]: Sources +6 / Entities +1 / Concepts +1
- **冲突**: 无
- **归档**: 6 个源文件待移动至 raw/09-archive/


- **变更**:
  - 新增 Sources: 13 个摘要页面：[[摘要-谷歌gemini38flash-harness-engineering]]、[[摘要-clair女性健康手环]]、[[摘要-豆包工作agent实测]]、[[摘要-数据分析agent口径管理]]、[[摘要-企业级配置中心设计]]、[[摘要-ai视频画幅转换提示词]]、[[摘要-ai-agents-terminal-vscode]]、[[摘要-fde与b端agent产品分层]]、[[摘要-gpt6与程序员能力演进]]、[[摘要-openviking-agent上下文数据库]]、[[摘要-阿里开源open-code-review]]、[[摘要-倒排索引面试题]]、[[摘要-jackson3升级详解]]
  - 新增 Entities: 4 个：[[HarnessEngineering]]、[[ClairHealth]]、[[OpenCodeReview]]、[[OpenViking]]、[[AIAgentsTerminal]]
  - 新增 Concepts: 8 个：[[RepairLoop]]、[[GraphWorkflow]]、[[口径管理]]、[[配置作用域]]、[[确定性下沉]]、[[TermIndex]]、[[PostingList]]、[[上下文分层]]、[[多Agent共享记忆]]
  - 更新 [[index.md]]: Sources +13 / Entities +5 / Concepts +9
- **冲突**: 无
- **归档**: 13 个源文件待移动至 raw/09-archive/

## [2026-09-03] ingest | 摄入 MyBatis-Plus 3.5.15 支持 Spring Boot 4.0 与 Jackson 3.0
- **变更**: 新增 [[摘要-mybatis-plus-3515-springboot4-jackson3]]; 新增 Concepts: [[TypeHandler]], [[autoResultMap]]; 增量更新 [[MyBatisPlus]]（+Spring Boot 4 Starter/Jackson 3 TypeHandler/升级常见坑章节）、[[Jackson]]（+Jackson 3.0 章节）; 更新 [[index.md]]（Sources +1 / Concepts +2）
- **冲突**: 无
- **归档**: 1 个源文件待移动至 raw/09-archive/

## [2026-09-01] ingest | 批量摄入 6 篇文章（AI时代个人成长/Agent上下文管理/DSH插件/营销技能包/Penpot设计/共享单车通信）
- **变更**:
  - 新增 Sources: 6 个摘要页面：[[摘要-ai时代个人持续进步5个思考]]、[[摘要-Agent上下文管理概述]]、[[摘要-DeepSeekHarness-MCP-Manager插件]]、[[摘要-marketingskills营销技能包]]、[[摘要-Penpot-UIUX-Design-MCP工具链]]、[[摘要-共享单车通信原理]]
  - 新增 Entities: 6 个：[[卡神]]、[[产品小球]]、[[marketingskills]]、[[CoreyHaines]]、[[PenpotUIUXDesign]]、[[共享单车]]
  - 新增 Concepts: 19 个：[[AI时代个人成长系统]]、[[AI时代不可外包的能力]]、[[Agent上下文管理]]、[[上下文压缩]]、[[Tool Result Pruning]]、[[结构化压缩]]、[[KV Cache压缩]]、[[MCP管理]]、[[Skills管理]]、[[HMR热应用]]、[[共享上下文]]、[[产品上下文]]、[[Marketing Skills]]、[[先探查再创建]]、[[API gotchas]]、[[设计系统]]、[[智能车锁]]、[[NB-IoT]]、[[GPS定位]]、[[蓝牙通信]]
  - 更新 [[index.md]]: Sources +6 / Entities +6 / Concepts +19
- **冲突**: 无
- **归档**: 6 个源文件待移动至 raw/09-archive/

## [2026-09-03] ingest | 批量摄入 7 篇文章（顶模Fable5.1/淘宝AI空间站/腾讯Cheso/项目管理Space/AI写Blog/Date类禁用/HexHub工具）
- **变更**:
  - 新增 Sources: 7 个：[[摘要-顶模-fable-51发布到底强了多少]]、[[摘要-淘宝正式上线ai空间站]]、[[摘要-腾讯内测cheso一个专做ppt的ai-agent]]、[[摘要-一个项目管理软件的诞生九从project到space]]、[[摘要-ai写blog全套sop让内容产出效率提升20倍]]、[[摘要-公司空降一个cto禁止在项目中使用date类]]、[[摘要-再见navicatxshell一款高颜值的数据库sshdocker管理工具]]
  - 新增 Entities: 30 个：[[Fable 5.1]]、[[Mythos 5.1]]、[[Anthropic]]、[[淘宝]]、[[AI空间站]]、[[智谱]]、[[Kimi]]、[[MiniMax]]、[[腾讯]]、[[Cheso]]、[[WeLM]]、[[腾讯混元]]、[[Google Gemini]]、[[DeepSeek]]、[[GLM]]、[[阿里巴巴Qwen]]、[[Jira]]、[[飞书项目]]、[[ONES]]、[[TAPD]]、[[Atlassian]]、[[HexHub]]、[[Navicat]]、[[FinalShell]]、[[Portainer]]、[[Date]]、[[java.time]]、[[LocalDateTime]]、[[Instant]]、[[DateTimeFormatter]]
  - 新增 Concepts: 35 个：[[Vibe Coding]]、[[长任务编码]]、[[游戏生成]]、[[Token套餐]]、[[订阅制]]、[[数字水电煤]]、[[AI Agent]]、[[演示文稿生成]]、[[多模型路由]]、[[Project]]、[[Space]]、[[长期归属]]、[[交付上下文]]、[[工作项]]、[[视图]]、[[仪表盘]]、[[个人工作台]]、[[信息架构]]、[[责任关系]]、[[SEO]]、[[E-E-A-T]]、[[搜索意图]]、[[关键词集群]]、[[内容日历]]、[[内容差距分析]]、[[SEO内容大纲]]、[[AI初稿]]、[[On-Page SEO]]、[[内容质量审查]]、[[事实核查]]、[[去AI味]]、[[内容更新策略]]、[[Topic Cluster]]、[[API迁移]]、[[不可变性]]、[[时区处理]]、[[数据库管理]]、[[SSH终端]]、[[Docker管理]]、[[全栈开发运维]]
  - 更新 [[index.md]]: Sources +7 / Entities +30 / Concepts +35
- **冲突**: 无
- **归档**: 7 个源文件待移动至 raw/09-archive/

## [2026-09-03] ingest | 批量摄入 4 篇文章（Git 8 坑/Qwen3.8-Flash/大模型能力边界/财务数字化三层）
- **变更**:
  - 新增 Sources: 4 个：[[摘要-git中的8个坑]]、[[摘要-qwen38-flash架构深度分析]]、[[摘要-大模型越强产品经理越要把边界写进流程]]、[[摘要-财务数字化三层架构]]
  - 新增 Entities: 1 个：[[SAP]]
  - 新增 Concepts: 25 个：[[git-reset-hard]]、[[git-push-force]]、[[git-reflog]]、[[--force-with-lease]]、[[git-stash]]、[[合并冲突]]、[[Qwen3.8-Flash]]、[[Next架构]]、[[IntelligencePerDollar]]、[[能力边界]]、[[AgentLoop]]、[[Memory治理]]、[[评测闭环]]、[[发布门槛]]、[[长上下文陷阱]]、[[业财一体化]]、[[财务共享]]、[[报表合并]]、[[统驭科目]]、[[GR-IR]]、[[集团科目表]]、[[内部往来抵消]]、[[开源生态]]、[[Agent落地]]
  - 增量更新: [[Qwen]]（+Qwen3.8-Flash 章节）、[[苏三]]（+Git 坑来源）、[[MoE]]（+Next 架构对比）、[[幻觉]]（+产品契约视角）
  - 更新 [[index.md]]: Sources +4 / Entities +1 / Concepts +25
- **冲突**: 无
- **归档**: 4 个源文件待移动至 raw/09-archive/

## [2026-09-01] ingest | 摄入 Spring Smart DI 动态切换实现类
- **变更**: 新增 [[DynamicImplementationSwitching]]（动态切换实现类概念页面）; 增量更新 [[SpringSmartDI]]（已存在实体页）、[[摘要-spring-smart-di-动态切换实现类]]（已存在来源页）; 更新 [[index.md]]（Concepts +1）
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-01] lint | 全自动修复死链/孤儿/未同步索引
- **变更**:
  - 新建 Entities (15 个): [[Claude-Code]]、[[Codex]]、[[Opus]]、[[Claude]]、[[ChatGPT]]、[[DeepSeek-V4]]、[[SQLite]]、[[SkillHub]]、[[科大讯飞]]、[[OpenHarness]]、[[Cordis]]、[[BMad-METHOD]]、[[learn-claude-code]]、[[Warp]]、[[AI平台]]
  - 新建 Concepts (41 个): [[AI-Agent]]、[[ChatBot]]、[[ReAct]]、[[ChainOfThought]]、[[Plan-and-Execute]]、[[Multi-Agent]]、[[Orchestrator]]、[[Workflow]]、[[ContextWindow]]、[[上下文爆炸]]、[[短期记忆]]、[[长期记忆]]、[[LLM无状态]]、[[PromptEngineering]]、[[HarnessEngineering]]、[[Agent架构]]、[[Agent面试题]]、[[Skill命中率]]、[[Token压缩]]、[[浏览器Agent]]、[[CLAUDE-md]]、[[ComputerUse]]、[[Chronicle]]、[[CLI]]、[[CSA]]、[[HCA]]、[[MLA]]、[[MoE]]、[[KVCache]]、[[灰度曝光]]、[[ResponsesAPI]]、[[ChatCompletionsAPI]]、[[API缓存]]、[[Embedding]]、[[Rerank]]、[[Skills]]、[[Java集合框架]]、[[分布式]]、[[微服务]]、[[操作系统]]、[[计算机网络]]、[[FRP]]
  - 补注册 12 个历史未同步索引: [[LlamaParse]]、[[TRAE]]、[[VectorStoreIndex]]、[[扣子]]、[[检查点机制]]、[[豆包]]、[[摘要-yc投资人最在意的问题]]、[[摘要-你的hr还在算人均营收]]、[[摘要-实测minimax-design]]、[[摘要-烧掉500块实测h3-seedance]]、[[摘要-百度搜索结果-微信文章]]、[[摘要-飞书豆包合并后第一个agent产品豆包工作]]
  - 修复 [[CLAUDE.md]] 死链: 重命名为 [[CLAUDE-md]]，更新 6 个引用文件
  - 修复 [[FRP]] 索引死链: 创建 FRP 概念页
  - 解决 88 个孤儿 source 页面: 更新 [[沉默王二]] 实体页面添加全部 88 个 source 反向引用
  - 更新 [[index.md]]: 追加 56 个新建页面 + 12 个补注册页面
- **修复统计**: 创建 56 个新页面，修复约 180 个死链，解决 88 个孤儿页面，补注册 12 个未同步索引
- **剩余问题**: 约 100 个低频死链（被 1-2 个页面引用）和约 50 个历史孤儿 syntheses 页面，建议后续逐步处理
- **冲突**: 无

## [2026-09-01] ingest | 批量摄入 88 篇文章（AI Agent 面试题/Claude Code/Codex/DeepSeek V4/工具评测/Java 八股文等全系列）
- **变更**:
  - 新增 Sources: 88 个摘要页面，涵盖以下分类：
    - AI Agent 面试题系列（24 篇）：[[摘要-what-is-ai-agent]]、[[摘要-react-vs-cot]]、[[摘要-what-is-context-window]]、[[摘要-what-is-context-engineering]]、[[摘要-what-is-prompt-engineering]]、[[摘要-what-is-harness-engineering]]、[[摘要-what-is-loop-engineering]]、[[摘要-plan-and-execute-vs-react]]、[[摘要-why-context-window-not-infinite]]、[[摘要-why-llm-has-no-memory]]、[[摘要-ai-agent-core-components]]、[[摘要-agent-vs-chatbot]]、[[摘要-agent-workflow-context-engineering]]、[[摘要-function-calling-principle]]、[[摘要-agent-context-explosion]]、[[摘要-agent-skill-hit-rate]]、[[摘要-agent-rag-pdf]]、[[摘要-agent-short-term-memory]]、[[摘要-agent-long-term-memory]]、[[摘要-agent-memory-input]]、[[摘要-react-death-loop]]、[[摘要-multi-agent-collaboration]]、[[摘要-workflow-vs-agent]]、[[摘要-why-agent-becomes-dumb]]
    - Claude Code/Codex 记忆系列（7 篇）：[[摘要-claude-code-short-term-memory]]、[[摘要-claude-code-long-term-memory]]、[[摘要-claude-code-memory-retrieval]]、[[摘要-claude-code-commands]]、[[摘要-how-to-write-claude-md]]、[[摘要-codex-short-term-memory]]、[[摘要-codex-long-term-memory]]
    - Codex 版本更新系列（4 篇）：[[摘要-codex-update-2026-04]]、[[摘要-codex-april-2026-deep-review]]、[[摘要-codex-desktop-review]]、[[摘要-codex-mobile-chatgpt]]
    - DeepSeek V4 技术系列（7 篇）：[[摘要-deepseek-v4-csa-hca-kv-cache]]、[[摘要-deepseek-v4-replace-mla]]、[[摘要-why-post-training-beats-params]]、[[摘要-deepseek-v4-review]]、[[摘要-what-is-moe]]、[[摘要-responses-api-vs-chat-completions]]、[[摘要-api-cache-pricing]]
    - AI 工具评测系列（17 篇）：[[摘要-token-compression-11-tips]]、[[摘要-23-ai-agent-tools]]、[[摘要-minimax-skills-review]]、[[摘要-claude-code-source-leak]]、[[摘要-claude-code-deepseek-v4-agent]]、[[摘要-bmad-method-review]]、[[摘要-learn-claude-code-review]]、[[摘要-rag-upgrade-to-agent]]、[[摘要-skills-explained-trae-java]]、[[摘要-skill-md-23k-star]]、[[摘要-6-skills-recommendation]]、[[摘要-claude-code-commands-20k]]、[[摘要-skill-open-source-28k]]、[[摘要-skill-open-source-18k]]、[[摘要-top-10-agent-skills]]、[[摘要-top-3-browser-agents]]、[[摘要-warp-best-terminal]]
    - 开源项目/Harness 系列（7 篇）：[[摘要-skillhub-open-source]]、[[摘要-skillhub-iflytek]]、[[摘要-openharness-review]]、[[摘要-cordis-deepseek-harness]]、[[摘要-anthropic-harness-release]]、[[摘要-why-harness-matters-2026]]、[[摘要-skills-principle-tutorial]]
    - Embedding/Rerank（1 篇）：[[摘要-embedding-rerank-rag]]
    - Java 八股文系列（14 篇）：[[摘要-rocketmq-23-questions]]、[[摘要-jvm-interview]]、[[摘要-mysql-66-questions]]、[[摘要-mybatis-interview]]、[[摘要-redis-50-questions]]、[[摘要-distributed-system-interview]]、[[摘要-design-patterns-interview]]、[[摘要-microservice-interview]]、[[摘要-java-collections-interview]]、[[摘要-spring-interview]]、[[摘要-linux-interview]]、[[摘要-openclaw-54-questions]]、[[摘要-skills-33-questions]]、[[摘要-os-interview]]
    - 其他（6 篇）：[[摘要-agent-cli-harness-opus]]、[[摘要-free-ai-tokens]]、[[摘要-claude-code-skill-creator]]、[[摘要-java-learning-day1]]、[[摘要-computer-network-first-book]]、[[摘要-codex-markdown-to-feishu]]
  - 更新: [[index.md]]（追加 88 个 source 条目，按分类分区块）
- **冲突**: 无
- **归档**: 88 个源文件待移动至 raw/09-archive/

## [2026-09-01] ingest | 批量摄入 7 篇文章（ES性能/RocketMQ-AI/AI自动答疑/飞书豆包上下文/AI产品方法论/品牌战略/OpenSearch）
- **变更**:
  - 新增 Sources: [[摘要-es-为什么快-面试深度]]、[[摘要-5步用ai把客户常见问题变成自动回复系统]]、[[摘要-飞书豆包超级上下文]]、[[摘要-做ai产品先回答谁付钱]]、[[摘要-ai时代重写品牌战略五大理由]]、[[摘要-为什么越来越多人用opensearch]]（共 6 个）
  - 新增 Entities: [[OpenSearch]]（1 个）
  - 新增 Concepts: [[FST]]、[[TermIndex]]、[[DocValues]]、[[Segment]]、[[AIProduct]]、[[KnowledgeBase]]、[[SuperContext]]、[[AgentWorkflow]]、[[BrandStrategy]]、[[IntentEconomy]]、[[BrandFlattening]]、[[DemandLeadership]]、[[BrandEntity]]、[[InteractionSystem]]、[[SegmentReplication]]、[[ReadWriteSeparation]]、[[HybridSearch]]（共 17 个）
  - 增量更新: [[Elasticsearch]]（+面试深度解析四层叠加/记忆口诀/新来源）、[[Feishu]]（+超级上下文视角新场景）、[[DoubaoWork]]（+飞书超级上下文场景）、[[index.md]]（+Sources/Entities/Concepts 三个新区块）
  - 跳过: RocketMQ 接入AI 文章已存在 [[摘要-rocketmq-接入ai]] 且 [[RocketMQ]] 实体页已含 5.5.0 AI 升级内容，仅归档源文件
- **冲突**: 无
- **归档**: 7 个源文件已移动至 raw/09-archive/


- **变更**: 无新增页面。该源文件此前已完整处理（sources 页面 [[摘要-拼多多二面-es-vs-mysql]] 及关联概念/实体 [[InvertedIndex]]/[[BPlusTree]]/[[NearRealTime]]/[[Elasticsearch]]/[[Canal]] 均已存在且内容详尽，[[index.md]] 已注册），但源文件未归档。本次仅执行归档操作
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/（拼多多二面：为什么要使用 ElasticSearch？和传统关系数据库 MySQL 有什么不同？.md）

## [2026-08-28] ingest | 摄入程序汪 Claude Code Hooks 实战教程
- **变更**: 新增 [[摘要-claude-code-hooks-防危险命令]]; 重写 [[Hooks]]（用新知识覆盖旧描述，保留历史来源与冲突记录）; 增量更新 [[ClaudeCode]]（+Hook 详细说明/新来源/last_updated）、[[程序汪]]（+新来源/新关联/last_updated）; 更新 [[index.md]]（Sources +1）
- **冲突**: [[Hooks]] 旧描述（2026-05-28 来自 [[摘要-anthropic-engineer-skills]]）将 Hooks 定义为"只在 Skill 被调用时生效、会话结束就消失"的 Skill 内嵌机制，与本次基于官方文档的"生命周期事件驱动独立机制"根本矛盾。经用户决策选择"用新知识覆盖旧知识"，已在 Hooks 页面保留「## 知识冲突（历史记录）」区块标注修正关系，旧来源保留作为历史参考
- **归档**: 1 个源文件已移动至 raw/09-archive/


- **变更**: 新增 6 个 sources：[[摘要-鹅厂员工-workbuddy-agent面试题]], [[摘要-langchain-langgraph-llamaindex对比]], [[摘要-glm-5.3-flash智谱新模型]], [[摘要-ai时代非ai研发者关系定位]], [[摘要-ubuntu-hf转gguf全流程指南]], [[摘要-llm后训练算法-ppo详解]]; 新增 3 个 entities：[[GLM-5.3-Flash]], [[LlamaIndex]], [[GGUF]]; 增量更新 [[WorkBuddy]]（+月活破千万/迭代40+版本/腾讯内部孵化/组合使用）、[[CodeBuddy]]、[[沉默王二]]、[[LangChain]]、[[LangGraph]]、[[苏三]]、[[llama.cpp]]、[[GLM]]（+GLM-5.3-Flash/国产芯片/混合注意力/IndexPool）、[[智谱AI]]; 新增 38 个 concepts：[[指数退避重试]], [[快照回滚]], [[多模态RAG]], [[原生多模态Embedding]], [[模态转换]], [[Recall@K]], [[IVF索引]], [[nprobe]], [[Agent游戏NPC]], [[感知层-决策层-执行层]], [[AI工具定位]], [[AI幻觉]], [[AI泡沫]], [[HF转GGUF]], [[模型量化]], [[Q4_K_M]], [[PPO]], [[GRPO]], [[ActorCritic]], [[GAE]], [[重要性采样]], [[CreditAssignment]], [[KL散度约束]], [[PolicyGradient]], [[RewardModel]], [[混合注意力架构]], [[IndexPool]], [[EPD分离架构]], [[InfraAgent]], [[原生多模态]], [[StateGraph]], [[检查点机制]], [[VectorStoreIndex]], [[LlamaParse]]; 更新 [[index.md]]（Sources +6 / Entities +3 / Concepts +38）
- **冲突**: 无
- **归档**: 6 个源文件已移动至 raw/09-archive/

## [2026-08-28] query | 重型项目两大痛点：改代码发现影响其他代码要重构 + 新需求不知道怎么做
- **输出**: 引用 [[CodeGraph]], [[GSDCore]], [[摘要-codegraph-deep-dive]], [[摘要-gsd-core-ai工作流]], [[project-analysis-planning-tool-selection]]; 即时回答未保存

## [2026-08-28] query | Matt Pocock 的 mattpocock-skills 能否满足用户两大痛点需求
- **输出**: 引用 [[MattPocock]], [[mattpocock-skills]], [[摘要-mattpocock-skills]], [[GrillMe]], [[强模型时代工作流选型]], [[heavy-project-impact-analysis-and-planning]]; 即时回答未保存

## [2026-08-28] query | 将本次所有提问归纳总结到知识库
- **变更**: 新增 [[heavy-project-framework-selection-conversation]]; 注册到 [[index.md]]
- **输出**: 归纳本次对话全部 14 个提问（Q1-Q14），从初始需求到最终方案的全过程，含否决记录、关键认知沉淀、产出物索引; 引用 [[optimal-framework-combination-heavy-project]], [[openspec-codegraph-usage-guide]], [[heavy-project-impact-analysis-and-planning]], [[project-analysis-planning-tool-selection]], [[openspec-team-sync-personal-use]], [[OpenSpec]], [[CodeGraph]], [[MattPocock]], [[GSDCore]], [[SpecSuperflow]] 等 25 个页面

## [2026-08-28] query | OpenSpec 和 CodeGraph 两个工具的完整使用方法
- **变更**: 新增 [[openspec-codegraph-usage-guide]]; 注册到 [[index.md]]
- **输出**: 引用 [[OpenSpec]], [[CodeGraph]], [[delta-spec]], [[openspec-brownfield-usage-guide]], [[openspec-bugfix-workflow]], [[openspec-archive-modify-and-token-tradeoff]], [[摘要-codegraph-deep-dive]], [[摘要-codegraph-mcp-gateway]]

## [2026-08-28] query | 重型项目最优框架组合（用户澄清日志收集场景+绝对主动权+不满意GSD Core）
- **变更**: 新增 [[optimal-framework-combination-heavy-project]]; 注册到 [[index.md]]
- **冲突**: 与 [[heavy-project-impact-analysis-and-planning]] 和 [[project-analysis-planning-tool-selection]] 的推荐存在修正关系——用户反馈 GSD Core 接管流程型不满意，改推 OpenSpec + CodeGraph + Matt Pocock Skills 工具箱组合，已在新区块标注为"前一版推荐（已修正）"，非覆盖性冲突
- **输出**: 引用 [[OpenSpec]], [[CodeGraph]], [[MattPocock]], [[mattpocock-skills]], [[GrillMe]], [[GSDCore]], [[SpecSuperflow]], [[openspec-brownfield-usage-guide]], [[openspec-working-principle]], [[heavy-project-impact-analysis-and-planning]], [[流程税]], [[强模型时代工作流选型]], [[摘要-mattpocock-skills]]

## [2026-08-28] query | 重型项目复杂需求怕遗漏，AI 分析制定方案的工具推荐
- **输出**: 引用 [[CodeGraph]], [[GSDCore]], [[摘要-codegraph-deep-dive]], [[摘要-gsd-core-ai工作流]], [[project-analysis-planning-tool-selection]]; 已固化 [[heavy-project-impact-analysis-and-planning]] 并注册 index.md
- **输出**: 引用 [[CodeGraph]], [[FastCode]], [[GSDCore]], [[Scouting-First]], [[摘要-codegraph-deep-dive]], [[摘要-fastcode-hkuds-codebase-understanding]], [[project-analysis-planning-tool-selection]]; 即时回答未保存

## [2026-08-28] query | 结合项目给出需求规划方案最全面的工具推荐
- **输出**: 引用 [[GSDCore]], [[SpecSuperflow]], [[OpenSpec]], [[SpecKit]], [[Trellis]], [[claude-code-增强框架对比]], [[摘要-gsd-core-ai工作流]], [[摘要-spec-superflow-融合工作流-源码级详解]], [[openspec-brownfield-usage-guide]]; 已固化 synthesis [[project-analysis-planning-tool-selection]]
- **变更**: 新增 [[project-analysis-planning-tool-selection]]; 更新 [[index.md]] Syntheses 分类（+1）

## [2026-08-28] query | OpenSpec 个人使用时同事代码更新后如何保持 spec 准确
- **输出**: 引用 [[OpenSpec]], [[delta-spec]], [[openspec-brownfield-usage-guide]], [[openspec-bugfix-workflow]], [[openspec-archive-modify-and-token-tradeoff]], [[SpecSuperflow]], [[摘要-spec-superflow-融合工作流-源码级详解]]; 已固化 synthesis [[openspec-team-sync-personal-use]]
- **变更**: 新增 [[openspec-team-sync-personal-use]]; 更新 [[index.md]] Syntheses 分类（+1）

## [2026-08-28] query | 推荐适合个人使用的 AI 编程规划框架
- **输出**: 已回答用户关于"个人使用、结合现有项目分析、简单代码 AI 写复杂逻辑自己写"的框架推荐需求。首选 spec-superflow（OpenSpec+Superpowers 融合），备选 OpenSpec+grill-me 极简组合。引用 [[摘要-spec-superflow-融合工作流]], [[摘要-superpowers-openspec-speckit对比]], [[摘要-superpowers到底是什么]], [[摘要-gsd-core-ai工作流]], [[摘要-trellis使用手册]], [[摘要-superpowers-grill-me怎么选]], [[摘要-mattpocock-skills]] 等 7 个页面。
- **冲突**: 无

## [2026-08-27] ingest | 批量摄入 7 篇文章（豆包工作/汤道生/Anthropic SDLC/Grok Bot/Linux/Spring Event）
- **变更**: 新增 7 个 sources：[[摘要-豆包工作一手实测]], [[摘要-豆包Kimi月活对比]], [[摘要-汤道生复盘WorkBuddy与AI竞争]], [[摘要-Anthropic官方指南-AI-Native-SDLC]], [[摘要-Claude-Code与Grok-Bot被拆开后]], [[摘要-面试官你掌握哪些Linux常用命令]], [[摘要-SpringEvent别瞎用]]; 新增 38 个 entities：[[DoubaoWork]], [[Doubao]], [[Feishu]], [[VolcEngine]], [[Seedream]], [[TangDaosheng]], [[Tencent]], [[Hunyuan]], [[Yuanbao]], [[CodeBuddy]], [[ADP]], [[CodingNet]], [[GrokBot]], [[LouisClaxton]], [[Arthas]], [[SpringEvent]], [[ApplicationListener]], [[EventListener]], [[SmartLifecycle]], [[ContextRefreshedEvent]], [[SpringRetry]], [[DeadLetterQueue]], [[MQ]], [[grep]], [[awk]], [[sed]], [[top]], [[netstat]], [[lsof]], [[ss]], [[jstack]], [[jmap]], [[jstat]], [[jps]], [[jinfo]], [[jhat]]; 新增 17 个 concepts：[[AINativeSDLC]], [[SDLC]], [[IntentMd]], [[SpecMd]], [[PlanMd]], [[ReviewMd]], [[AgentEval]], [[ClaudeTag]], [[Bands]], [[PlanMode]], [[AutoMode]], [[Subagent]], [[SourceMap]], [[TaskDelegationSystem]], [[PublishSubscribePattern]], [[EventualConsistency]], [[StrongConsistency]], [[GracefulShutdown]]; 增量更新 [[Seedance]]（+Seedance 2.5 版本信息）; 更新 [[index.md]]（Sources +7 / Entities +38 / Concepts +17）
- **冲突**: 无
- **归档**: 7 个源文件已移动至 raw/09-archive/
- **变更**: 新增 source [[摘要-拼多多二面-es-vs-mysql]]; 新增 3 个 concepts [[InvertedIndex]], [[BPlusTree]], [[NearRealTime]]; 增量更新 [[Elasticsearch]]（+1 source + "ES 不是银弹"章节 + "生产架构黄金搭档"章节 + 5 双链 + sources 路径 + last_updated）, [[MySQL]]（+1 source + B+Tree 模糊搜索短板 + 与 ES 分工章节 + 4 双链 + sources 路径 + last_updated）, [[Canal]]（+1 source + 生产标准架构章节 + 2 双链 + sources 路径 + last_updated）, [[Lucene]]（+1 source + segment/FST 压缩/更新代价章节 + 3 双链 + sources 路径 + last_updated）, [[BM25]]（+1 source + ES 5.0 起默认要点 + 2 双链 + sources 路径 + last_updated）; 更新 [[index.md]]（Sources +1 / Concepts +3）
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/（拼多多二面：为什么要使用 ElasticSearch？和传统关系数据库 MySQL 有什么不同？.md）

## [2026-08-26] ingest | 批量摄入 5 篇文章（2026-08-25）
- **变更**: 新增 5 个 sources：[[摘要-yC-投资人最在意的问题]], [[摘要-字节AI变经营单元]], [[摘要-miniMax-Design视频生成Agent]], [[摘要-视频模型横评H3vsSeedance]], [[摘要-豆包工作与飞书打通]]; 新增 13 个 entities：[[豆包工作]], [[字节跳动]], [[H3]], [[Seedance]], [[Seedance2.0fast]], [[Seedance2.5]], [[MiniMax]], [[MiniMaxDesign]], [[LibTV]], [[飞书]], [[飞书CLI]], [[穆胜咨询]], [[穆胜]]; 新增 6 个 concepts：[[ZeroSumThinking]], [[ValueCreationVsCapture]], [[TokenEfficiency]], [[AgenticOrganization]], [[VideoGeneration]], [[10xBetter]]; 更新 [[index.md]]（Sources +5 / Entities +13 / Concepts +6）
- **冲突**: 无
- **归档**: 5 个源文件已移动至 raw/09-archive/

## [2026-08-25] ingest | 批量摄入 12 篇文章（2026-08-24 至 2026-08-25）
- **变更**: 新增 12 个 sources：[[摘要-docker-frp-内网穿透]], [[摘要-时间片-调度]], [[摘要-java21-虚拟线程生产落地]], [[摘要-agent-skills-普通人教程-龙叔]], [[摘要-声网姚光华-企业级Agent可控]], [[摘要-管理理解-设计生产力]], [[摘要-vibe-coding-文档管理]], [[摘要-ai智能体企业5大工作流]], [[摘要-agent-skills-经济学-月增5万星]], [[摘要-huashu-excel-skill]], [[摘要-langgraph-server-本地部署]], [[摘要-为什么越来越多人用gRPC]]; 新增 7 个 entities [[FRP]], [[声网]], [[姚光华]], [[AI产品零度]], [[花叔]], [[llama.cpp]], [[mattpocock-skills]]; 新增 16 个 concepts [[时间片]], [[CFS调度器]], [[AgentEngineering]], [[EvaluationAsPRD]], [[Agent自治分级]], [[设计生产力]], [[赫茨伯格双因素理论]], [[教练型管理]], [[上下文工程]], [[文档即生产系统]], [[Agent工作流]], [[企业Agent落地]], [[Twyman定律]], [[HTTP2]], [[REST]], [[RAG架构]]; 增量更新 [[AgentSkills]]（+3 sources + 经济学/普通人构建/数据分析实践章节 + 4 双链）, [[gRPC]]（+1 source + 性能基准/四大慢点/Spring Boot 4.1 官方支持章节 + 3 双链）, [[虚拟线程]]（+1 source + 生产三大坑章节 + 1 双链）, [[上下文切换]]（+1 source + 时间片用完后的上下文切换章节 + 3 双链）, [[VibeCoding]]（+1 source + 文档管理/上下文工程化章节 + 3 双链）, [[Protobuf]]（+1 source + 2 双链）, [[Docker]]（+1 source + Docker+FRP 内网穿透章节 + 2 双链）, [[Nginx]]（+1 source + 2 双链）, [[Qwen]]（+1 source + 本地 GGUF 量化部署章节 + 1 双链）, [[LangGraph]]（+1 source + LangGraph Server 本地部署章节 + 2 双链）, [[SpringBoot]]（+1 source + 4.1 gRPC 官方支持章节 + 2 双链）, [[Anthropic]]（+1 source + AI 心理学研究 + 2 双链）, [[Superpowers]]（+1 source + 1 双链）, [[ClaudeCode]]（+2 sources + 3 双链）, [[SkillCreator]]（+1 source + 3 双链）, [[Java]]（+1 source + Java 21 虚拟线程章节 + 2 双链）; 更新 [[index.md]]（Sources +12 / Entities +7 / Concepts +16）
- **冲突**: 无
- **归档**: 12 个源文件待移动至 raw/09-archive/

## [2026-08-24] ingest | Ox Alpha 模型与 Agent 面试题（模型指纹专题）
- **变更**: 新增 sources [[摘要-ox-alpha模型与agent面试题]]; 新增 entities [[OxAlpha]], [[OpenRouter]]; 新增 concepts [[模型指纹]]; 增量更新 [[沉默王二]]（+1 source + 2026-08-24 动态 + 2 个双链）, [[PaiCLI]]（新增"模型工厂与 Provider 降级"章节 + 3 个双链）, [[AgentMemory]]（新增"长上下文 ≠ 记忆"要点 + 1 个双链）, [[降级]]（新增"LLM 场景的模型降级"章节 + 3 个双链）, [[OpenCode]]（新增"模型生态：OpenCode Zen"要点 + sources 路径）; 更新 [[index.md]]（Sources +1 / Entities +2 / Concepts +1）
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-24] ingest | 批量摄入 18 篇文章（2026-08-21 至 2026-08-23）
- **变更**: 新增 18 个 sources：[[摘要-大厂争相开源harness背后的商业阳谋]], [[摘要-对抗ai讨好型人格的双向钢人论证]], [[摘要-手把手搭建ai报价工作台]], [[摘要-deepseek多模态模型上线]], [[摘要-chatgpt青少年版的产品难题]], [[摘要-宠物照护agent的记忆设计]], [[摘要-ai视频工具出海潮]], [[摘要-劝退客户做知识库的案例]], [[摘要-可回滚的数据清洗规则]], [[摘要-langchain实现naiverag]], [[摘要-阿里开源agent项目]], [[摘要-复杂agent的四大体系]], [[摘要-动物医院的rag落地路径]], [[摘要-对话claude-code之父boris-cherny]], [[摘要-代码能力争夺的本质]], [[摘要-socks5代理认证兼容性问题]], [[摘要-ai时代的cms设计]], [[摘要-agent产品的执行责任表]], [[摘要-codex-windows沙箱机制]]; 新增 1 个 entity [[AlphaEvolve]]; 新增 18 个 concepts [[ProductOverhang]], [[Unhobbling]], [[AblationStudy]], [[自动化研发]], [[AI递归]], [[评价系统]], [[Sycophancy]], [[钢人论证]], [[CMS]], [[write-restricted-token]], [[elevated-sandbox]], [[NaiveRAG]], [[PromptInjection]], [[审批设计]], [[权限策略]], [[Traceability]], [[SOCKS5]]; 增量更新 [[BorisCherny]]（新增 YC 对谈核心观点 + 7 个双链 + sources 路径 + last_updated）; 更新 [[index.md]]（Sources +19 / Entities +1 / Concepts +18）
- **冲突**: 无
- **归档**: 18 个源文件待移动至 raw/09-archive/


- **变更**: 新增 sources [[摘要-强模型时代删掉Superpowers该怎么选]]; 新增 concepts [[流程税]], [[强模型时代工作流选型]]; 增量更新 [[Superpowers]]（新增"强模型时代的定位修正"章节 + 3 个双链 + sources 路径 + last_updated）, [[MattPocock]]（新增"强模型时代的优势"章节 + 3 个双链 + sources 路径 + last_updated）, [[Kimi]]（新增 Kimi K3 强模型代表信息 + 2 个双链 + sources 路径 + last_updated）; 更新 [[index.md]]（Sources +1 / Concepts +2）
- **冲突**: 无（与现有 [[摘要-superpowers-grill-me怎么选]] 的"grill-me + superpowers 组合"视角不冲突，本文为强模型时代的修正视角，已通过双链互引）
- **归档**: 源文件已移动至 raw/09-archive/（强模型时代，删掉SuperpowersAI编程工作流到底该怎么选.md）

## [2026-08-21] ingest | DeepSeek Harness 必装 10 插件 + WorkBuddy 保姆级入门教程
- **变更**: 新增 sources [[摘要-deepseek-harness必装10个插件-程序汪]], [[摘要-workbuddy保姆级入门教程-苏三]]; 增量更新 [[DeepSeekHarness]]（新增"插件生态（2026-08-21）"章节 + 必装 10 插件清单表 + 3 个双链 + sources 路径）, [[程序汪]]（+1 source 路径 + 2 个双链）, [[苏三]]（+1 source 路径 + 2 个双链）; **覆盖更新** [[WorkBuddy]]（用新知识覆盖旧定义：从"OpenClaw 部署平台"改为"国产桌面 AI 应用"，保留知识冲突区块标注历史）; 更新 [[index.md]]（Sources +2）
- **冲突**: [[WorkBuddy]] 定义冲突——旧定义"OpenClaw 一站式部署平台"（2026-06-23）vs 新定义"国产桌面 AI 应用"（2026-08-21）。经用户确认选择"用新知识覆盖旧知识"，已在页面中保留「知识冲突（已解决）」区块记录历史
- **归档**: 源文件已移动至 raw/09-archive/（2026-08-21 - DeepSeekHarness必装的10个插件.md, 2026-08-21 - WorkBuddy 保姆级入门教程.md）


- **变更**: 新增 sources [[摘要-秒杀系统防刷分层体系]]; 新增 concepts [[防刷分层体系]], [[秒杀系统]], [[准入门槛]], [[前端校验串]], [[行为信号打分]], [[两级限流]], [[风险驱动验证]], [[影子封禁]], [[履约拦截]], [[热点Key]], [[重放攻击]]; 新增 entities [[胖虎]], [[Cloudflare]], [[Turnstile]], [[Guava]], [[Postman]]; 增量更新 [[限流]]（新增"秒杀场景的两级限流"+"限流维度选择"章节 + 4 个双链 + sources 路径）, [[Redis]]（新增"秒杀防刷场景"章节：前端校验串存储/GETDEL 原子操作/Lua 脚本/热点 Key 风险 + 4 个双链 + sources 路径）, [[Redisson]]（新增"RRateLimiter 与热点 Key 陷阱"章节 + 5 个双链 + sources 路径）; 更新 [[index.md]]（Sources +1 / Entities +5 / Concepts +11）
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-20] ingest | 用户态/内核态切换面试题
- **变更**: 新增 sources [[摘要-用户态内核态切换]]; 新增 concepts [[用户态]], [[内核态]], [[系统调用]], [[特权级]], [[上下文切换]]; 增量更新 [[小哈]]（新增文章来源 + 5 个提炼概念双链 + sources 路径）; 更新 [[index.md]]（Sources +1 / Concepts +5）
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-20] ingest | FastMCP 事实标准 + AMH ams3 s3cmd 报错
- **变更**: 新增 sources [[摘要-为什么越来越多人用FastMCP]], [[摘要-AMH-ams3-s3cmd报错]]; 新增 entities [[FastMCP]], [[PrefectHorizon]], [[AMH]], [[s3cmd]]; 增量更新 [[MCP]]（新增"FastMCP：MCP 生态事实标准"章节 + FastMCP 双链 + sources 路径）, [[苏三]]（FastMCP 文章来源 + 双链）; 更新 [[index.md]]（Sources +2 / Entities +4）
- **冲突**: 无
- **归档**: 2 个源文件已移动至 raw/09-archive/

## [2026-08-19] query | Java 项目实现读取邮件功能
- **输出**: 本地知识库无专门记录，通用知识回答；已固化 synthesis [[java-mail-read-implementation]]
- **引用**: [[SpringBoot]], [[FreeMarker]], [[CompletableFuture]], [[虚拟线程]], [[PowerJob]], [[XXL-JOB]], [[ApplicationEvent]], [[SolonAI-ReActAgent智能客服]]

## [2026-08-19] synthesis | 固化 OpenSpec apply 后发现 bug 的修复流程
- **变更**: 新增 [[openspec-bugfix-workflow]]；更新 [[index.md]] Syntheses 分类
- **引用**: [[OpenSpec]], [[delta-spec]], [[openspec-archive-modify-and-token-tradeoff]], [[openspec-brownfield-usage-guide]], [[SpecSuperflow]], [[规范驱动开发]], [[摘要-OpenSpec规范驱动AI编程框架]], [[摘要-spec-superflow-融合工作流]], [[摘要-superpowers-openspec-speckit对比]], [[ClaudeCode]]
- **冲突**: 无

## [2026-08-18] lint | 解决 DeepSeekHarness 运行模式知识冲突
- **动作**: 核对官方文档（https://github.com/deepseek-ai/deepseek-harness/blob/master/apps/cli/README.md）
- **结果**: [[DeepSeekHarness]] 知识冲突已解决。官方 Entry modes 按 profile 划分（`dsh --profile <name>` / `dsh --profile headless "job"` / `dsh web` / `dsh plugin --profile <name>`），无"TUI/Headless/Web UI/SDK"四分法，也无"标准/PTC/极简/创造"四分法。两组均为第三方归纳，前者按交互形态（部分对应官方 profile 概念），后者按工具集预设。已将两组并存并标注来源，以官方 Entry modes 为权威基准，新增"官方 Entry modes"段落
- **冲突**: 1 处已解决（原"待确认"→"已解决"）

## [2026-08-18] ingest | 人类智力基线与2张显卡（本地 Agent 工作站）
- **变更**: 新增 [[摘要-人类智力基线与2张显卡]]; 新增实体 [[Qwen3.8-27B]], [[RTX5090]], [[LlamaCpp]]; 新增概念 [[TensorSplit]], [[GGUF量化]], [[本地Agent工作站]]; 增量更新 [[Qwen]]（Qwen3.8-27B 本地部署旗舰 + 双链）, [[DeepSeekHarness]]（2026-08-13 正式开源 + GitHub 涨星记录 + 四种运行模式按工具集分类 + 插件生态 1400+ + 本地部署接入 + 知识冲突待确认）, [[DeepSeek]]（DSH 正式开源 + 本地部署生态）, [[AgentHarness]]（DSH 作为新案例 + 双链）; 更新 [[index.md]]
- **冲突**: 1 处待确认 — [[DeepSeekHarness]] 四种运行模式存在两组分类：2026-08-15 教程按交互形态（TUI/Headless/Web UI/SDK），2026-08-18 抖音视频按工具集（标准/PTC/极简/创造）。已将两组并存并标注"知识冲突（待确认）"，分析可能为不同维度切面，需用户确认是否为版本差异或不同表述
- **归档**: 源文件已移动至 raw/09-archive/


- **变更**: 新增 [[摘要-cc-gui-jetbrains插件]]; 新增实体 [[CCGUI]], [[ACP]]; 增量更新 [[JetBrains]]（2026.2 AI Assistant 原生接入 Claude Agent/Codex/ACP + Skills/MCP/项目指令/变更回滚）, [[程序汪]]（CC GUI 插件介绍）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-17] ingest | Enum + ConfigurationProperties 配置管理
- **变更**: 新增 [[摘要-优雅使用Enum提升SpringBoot配置管理效率]]; 新增概念 [[ConfigurationProperties]]、[[Enum]]; 新增实体 [[Thymeleaf]]; 增量更新 [[SpringBoot]]（@ConfigurationProperties 支持 Enum 类型字段 + 双链）, [[小哈]]（Enum 配置管理文章）, [[Lombok]]（@Data 配合 @ConfigurationProperties 用法 + 首个 source）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-17] ingest | Spring Event 生产环境使用陷阱
- **变更**: 新增 [[摘要-spring-event-使用陷阱]]; 新增概念 [[SpringEvent]]; 增量更新 [[ApplicationEvent]]（生产环境六大陷阱 + 三种重试方案）, [[Spring]]（Spring Event 生产陷阱摘要）, [[小哈]]（Spring Event 文章）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-17] ingest | 异地多活 + Pi Agent + DeepSeek V4 Pro 实测 + DSH 教程 + 虚拟线程
- **变更**: 新增 8 个 sources: [[摘要-异地多活架构]], [[摘要-pi-agent-保姆级全攻略]], [[摘要-GitHub狂揽8.6万Star-Pi]], [[摘要-为什么越来越多人用Pi-苏三]], [[摘要-deepseek-v4-pro-正式版实测]], [[摘要-deepseek-harness必装10个插件]], [[摘要-deepseek-harness教程-掉落的果实]], [[摘要-虚拟线程vs传统线程池]]; 新增 9 个 entities: [[Pi]], [[Composio]], [[Databricks]], [[SOFAStack]], [[MSHA]], [[掉落的果实]], [[ModLens]], [[技术爬爬虾]]; 新增 5 个 concepts: [[异地多活]], [[单元化架构]], [[AgentSkills]], [[AGENTS-md]], [[CAP理论]]; 增量更新 [[DeepSeek]]（V4 Pro 实测 + DSH 教程/插件生态）, [[DeepSeekHarness]]（四种运行模式 + 插件协议 + 必装 10 插件）, [[小哈]]（异地多活/V4 Pro 实测/DSH 插件/虚拟线程）, [[程序员追风]]（Pi 解析）, [[苏三]]（Pi 解析）, [[MarioZechner]]（Pi 200 Token/4 工具修正 + 双链修正）, [[libGDX]]（Pi 关联）, [[虚拟线程]]（10000 并发实测 + 最佳实践）, [[Harness]]（DSH 四种运行模式 + 插件协议）; 更新 [[index.md]]
- **冲突**: 无（文件 3《GitHub狂揽8.6万Star》与文件 6《为什么越来越多人用Pi-苏三》内容高度重复，为同一主题不同来源/详略，已分别建摘要并互相双链标注，无知识冲突）
- **归档**: 8 个源文件已移动至 raw/09-archive/

## [2026-08-14] ingest | 阿里开源 qianwen-ai 多模态 Skill 项目
- **变更**: 新增 [[摘要-阿里开源qianwen-ai-skill项目]], [[QianWen-AI]], [[Agent原生多模态]]; 增量更新 [[程序汪]]（qianwen-ai 实测）, [[Qwen]]（多模态生成模型 wan2.6-t2i/t2v、qwen3-tts）, [[DashScope]]（API Key 格式与 .env 配置）, [[ClaudeCode]]（多模态能力扩展 Skill）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-14] query | opencode 是否有 /loop 命令
- **输出**: 即时回答未保存
- **引用**: [[OpenCode]], [[ClaudeCode]], [[摘要-loop-vs-prompt-engineering]], [[摘要-opencode-架构演进剖析]]

## [2026-08-14] ingest | 千万级大表新增字段方案 + 企业智能招聘系统
- **变更**: 新增 [[摘要-千万级大表新增字段方案]], [[摘要-企业智能招聘系统]]; 新增概念 [[OnlineDDL]], [[PT-OSC]], [[GhOst]], [[双写迁移]], [[多智能体编排]], [[LLM网关]], [[电子签章]], [[虚拟线程]]; 增量更新 [[MySQL]]（千万级大表 DDL 6 方案）, [[AgentScope_Java]]（企业招聘系统实战）, [[SpringBoot]]（4.1+Java25 虚拟线程实战）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-13] ingest | DeepSeek V4 Pro 正式版发布 + Harness 最后内测 + 12 道 Agent 面试题
- **变更**: 新增 [[摘要-deepseek-v4-pro-发布-harness-内测]]; 新增概念 [[ResponsesApi]], [[BetterHarness]]; 增量更新 [[DeepSeek]]（V4 Pro 正式版区块）, [[PaiCLI]]（Better Harness 审计工具 + 模型路由模块 + 简历写法）; 更新 [[index.md]]
- **冲突**: 无（与 [[摘要-deepseek-harness内测]] 2026-08-06 为同系列不同文章，前者讲 Harness 内测消息 + ReAct/Plan-Execute/混合检索/记忆/HITL 面试题，本文讲 V4 Pro 正式版发布 + Pro/Flash 路由/Responses API/版本管理/Better Harness 审计面试题，内容互补无冲突）
- **归档**: 源文件已移动至 raw/09-archive/

## [2026-08-13] lint | 执行全部修复
- **补注册索引**: 6 个
  - Entities: [[Dubbo]], [[PiAgent]]
  - Concepts: [[javabean-boolean-is-pitfall]], [[error-feedback-self-healing]], [[trace-turn]]
  - Syntheses: [[openspec-archive-modify-and-token-tradeoff]]
- **死链修复**: 9 个
  - `[[superpowers]]` → `[[Superpowers]]`（32 个文件批量替换）
  - `摘要-通用万能prompt模板` → `摘要-通用万能Prompt模板`（5 个文件，大小写统一）
  - `摘要-spring-ai-vs-langchain4j` → `spring-ai-vs-langchain4j`（2 个文件，去前缀）
  - `[[OpenSpec#xxx]]` → `[[OpenSpec]]`（4 个锚点链接改为主页面链接）
  - `[[SpecSuperflow#xxx]]` → `[[SpecSuperflow]]`（2 个锚点链接改为主页面链接）
- **冲突标注**: [[GrillMe]] 知识冲突区块更新为"已记录-待决策"状态，添加状态提示
- **修复后健康度**: 死链 0，未同步索引 0，孤儿 0，健康度 100%

## [2026-08-13] lint | 全量健康巡检
- **结果**: 1015 个文件，1009 个 index 注册条目
  - 未同步索引: 6 个（Dubbo, error-feedback-self-healing, javabean-boolean-is-pitfall, openspec-archive-modify-and-token-tradeoff, PiAgent, trace-turn）
  - 死链（index→文件）: 0 个
  - 文件内死链: 9 个（摘要-通用万能Prompt模板, spring-ai-vs-langchain4j, OpenSpec#安装与初始化, OpenSpec#工件依赖图, OpenSpec#核心工作流, OpenSpec#Delta Spec 增量变更, SpecSuperflow#八状态机, SpecSuperflow#适用边界, superpowers）
  - 孤儿页面: 0 个
  - 知识冲突: 2 个（[[DeepSeekHarness]] 已解决, [[GrillMe]] 未解决-需用户决策）
- **健康度**: 1015/1015 页面有引用（0 孤岛），死链率 9/1015 ≈ 0.9%
- **待处理**: 等待用户确认是否执行修复（补注册 6 个索引、修复 9 个死链、决策 GrillMe 冲突）

## [2026-08-13] ingest | 清理 raw/01-articles 重复剪藏副本
- **变更**: 无新增内容（两篇文章均已在历史 ingest 中编译入 wiki）
- **归档**: 2 篇重复剪藏副本处理完毕
  - `DeepSeek员工：Harness开始内测...md` — archive 中已存在同名文件，直接删除 01-articles 中的副本（原摄取记录见 2026-08-06，source [[摘要-deepseek-harness内测]]）
  - `ReAct、Function Calling、Skills.md` — 为 `面试官皱眉："让你负责一个生产级 Agent，你会怎么设计？"...md` 的短文件名副本，内容完全相同，已移动至 archive（原摄取记录见 2026-07-24，source [[摘要-生产级Agent设计]]）
- **冲突**: 无
- **结果**: raw/01-articles/ 已清空，raw/02-papers/ 和 raw/03-transcripts/ 无待处理文件

## [2026-08-13] ingest | 整理 6 篇待摄取文档入 wiki
- **变更**: 新增 sources [[摘要-ruoyi-ai平台]] [[摘要-多agent统一UI工具]] [[摘要-多模型横评-evox]] [[摘要-手搓claude-code-面试]] [[摘要-loop-vs-prompt-engineering]] [[摘要-skills-vs-prompt-辨析]]; 新增 entities [[RuoYiAI]] [[AionUi]] [[EvoX]] [[RuoYi-Vue-Plus]]; 更新 [[index.md]]（Sources +6 / Entities +4）
- **归档**: 6 篇 raw/01-articles → raw/09-archive（RuoYi AI / AionUi 多Agent UI / EvoX 多模型横评 / 手搓Claude Code / Loop vs Prompt / Skills vs Prompt）
- **附带修复**: fix_sources.py 升级正则版（支持单行 sources 格式），回写 sources 路径 462 处（旧版仅回写 195 处，漏单行格式 267 处）；补建 [[RuoYi-Vue-Plus]] 消除 RuoYiAI 引入的死链
- **冲突**: 无

## [2026-08-13] lint | 修复 lint 报告全部问题
- **sources 回写**: 脚本 scripts/fix_sources.py，65 文件 195 处 raw/01-articles→raw/09-archive（前缀修正后批量回写）
- **误链去双链**: 7 处（multi-agent-collaboration 的 skill-creator；java-skills-openspec-integration 的 java-dev/java-spring-framework/spring-boot-skill；codex-operation-manual 的 把Codex用到极致/automations×2）
- **补建概念/实体页**: 9 个 [[Drools]] [[Shiro]] [[Zeebe]] [[HNSW]] [[分布式锁]] [[JavaBean规范]] [[Remotion]] [[HyperFrames]] [[brainstorming]]，已收录 [[index.md]]（Entities +5 / Concepts +4）
- **结果**: 死链 43→31（剩余全为 log.md 历史噪音，保留）；sources 缺失 208→13（剩余 archive 真无同名文件，待确认原文件去向）；健康度 95.7%→96.9%

## [2026-08-13] lint | 全局 wiki 健康扫描
- **工具**: 新增 scripts/lint_wiki.py（可复用 lint 脚本，扫描孤岛/死链/sources缺失/stem冲突）
- **结果**: 998 页；孤岛 0；死链 43（log 噪音 ~25 + 内容页真死链 ~15）；同名 stem 冲突 0；frontmatter sources 缺失 208（根因：ingest 归档 raw/01-articles→raw/09-archive 后未回写路径，已抽查验证）；健康度 95.7%
- **待修**: 内容页真死链（Drools/HNSW/JavaBean规范/Remotion/Shiro/Zeebe/分布式锁等需补建）；sources 路径批量回写 archive

## [2026-08-13] ingest | 整理「Agent 架构辨析三连问」入 wiki
- **变更**: 新增 syntheses [[agent-architecture-landscape]]（五层全景）、[[loop-vs-hermes]]（方法论vs产品）、[[loop-vs-harness]]（Loop⊂Harness）；更新 [[index.md]]（Syntheses 段 +3）；三页互链并回链相关概念页
- **冲突**: 无
- **来源**: 本次会话三问沉淀——①当下 Agent 架构与区别 ②Loop vs Hermes ③Loop vs Harness

## [2026-08-13] query | 解析「Loop Engineering 与 Harness Engineering 区别」
- **输出**: 综合回答 + 嵌套关系图（Harness 大框含八组件，Loop 高亮流程编排+安全护栏两块），点明 Loop ⊂ Harness：Loop 是方法论（窄）、Harness 是基础设施层（宽），公式 Model+Harness=Agent
- **引用**: [[LoopEngineering]], [[摘要-loop-engineering-guide]], [[Harness]], [[AgentHarness]], [[摘要-deepseek-harness内测]], [[ClaudeCode]], [[DeepSeekHarness]], [[ReAct_Agent]]

## [2026-08-13] query | 解析「Loop 与 Hermes 区别」
- **输出**: 综合回答 + 六维对比图（性质/载体/循环/驱动/技能/护栏），点明 Loop=方法论理念层、Hermes=开源产品实现层，二者是"理念→产品化"关系
- **引用**: [[LoopEngineering]], [[摘要-loop-engineering-guide]], [[摘要-loop-engineering-pitfalls]], [[HermesAgent]], [[摘要-hermes-agent-complete-guide]], [[hermes-agent-tutorial]], [[ClaudeCode]], [[Codex]], [[NousResearch]]

## [2026-08-13] query | 解析「当下 Agent 架构都有什么，区别是什么」
- **输出**: 综合回答 + 全景分层图（基础单元→执行循环→工作流编排→多Agent协作→自主智能体五层），区分 Workflow 直线 vs Agent 圆环两大阵营
- **引用**: [[augmented-llm]], [[四层架构]], [[ReAct_Agent]], [[react-vs-plan-execute]], [[ToolPipeline]], [[摘要-agent-tools-workflow区别]], [[摘要-agent-engineering]], [[prompt-chaining]], [[routing-workflow]], [[parallelization-workflow]], [[orchestrator-workers]], [[evaluator-optimizer]], [[multi-agent-collaboration]], [[mixture-of-agents]], [[kanban-swarm]], [[autonomous-agent]], [[摘要-生产级Agent设计]]

## [2026-08-12] ingest | 摄入「【Pi Agent】源码剖析：4 个工具的极简主义」
- **变更**: 新增 source [[摘要-pi-agent-4工具极简主义]]; 新增 entities [[ArminRonacher]], [[Flask]]; 新增 concepts [[极简工具集]], [[YOLO模式]], [[安全剧场]], [[自扩展]], [[多模型混合会话]], [[会话树]]; 增量更新 [[PiAgent]]（补充与 Armin Ronacher 的 Pi Agent 的区分说明，现已有三方区分）、[[OpenClaw]]（补充 Pi Agent 作为其 Agent 运行时的关系）; 更新 [[index.md]]（1 source + 2 entities + 6 concepts）
- **冲突**: [[PiAgent]] 已存在且已区分 Mario Zechner 的 Pi，本次新增 Armin Ronacher 的 Pi Agent（pi-mono）为第三个同名项目，已在 PiAgent.md 中补充三方区分说明
- **归档**: raw/01-articles/【Pi Agent】 源码剖析：4 个工具的极简主义——为什么更少反而更好.md → raw/09-archive/

## [2026-08-12] ingest | 摄入「推荐一个节省token的AI编程神器」与「常见内网穿透工具」
- **变更**: 新增 sources [[摘要-推荐一个节省token的AI编程神器]], [[摘要-常见内网穿透工具]]; 新增 entities [[MarioZechner]], [[libGDX]], [[Nps]], [[Frp]], [[Ngrok]], [[EarthWorm]]; 新增 concepts [[内网穿透]], [[端口转发]], [[反向代理]]; 增量更新 [[PiAgent]]（补充与 Pi 终端编码代理的区分说明）; 更新 [[index.md]]（2 sources + 6 entities + 3 concepts）
- **冲突**: [[PiAgent]] 已存在但指向不同的 pi-agent 框架（70K Star），文章1的 Pi（87.3k Stars 极简终端编码代理）为独立项目，已在 PiAgent.md 中添加三方区分说明
- **归档**: raw/01-articles/推荐一个节省token的AI编程神器！.md, raw/01-articles/常见内网穿透工具，收好了！.md → raw/09-archive/

## [2026-08-12] ingest | 摄入「SpringBoot 中获取真实客户端 IP 的终极方案」
- **变更**: 新增 source [[摘要-springboot获取真实客户端ip]]; 新增 concepts [[X-Forwarded-For]], [[代理链路]], [[IP伪造防护]], [[IP限流]]; 增量更新 [[小哈]]（补充第 4 篇已收录文章与新 source）、[[SpringBoot]]（追加新 source 路径）、[[Tomcat]]（补充 RemoteIpValve 代理信任配置章节与 4 条新关联连接）; 更新 [[index.md]]（1 source + 4 concepts）
- **冲突**: 无
- **归档**: raw/01-articles/SpringBoot 中获取真实客户端 IP 的终极方案，99% 的人都没做对！.md → raw/09-archive/

## [2026-08-11] ingest | 摄入京东 JoyCoder Agent 面试题与AI产品线文章
- **变更**: 新增 source [[摘要-京东-agent面试题]]; 新增 entities [[京东]], [[JoyCoder]], [[JoyAgent]]; 新增 concept [[提示词注入防御]]; 增量更新 [[沉默王二]]（补充新来源）; 更新 [[index.md]]（1 source + 3 entities + 1 concept）
- **冲突**: 无
- **归档**: raw/01-articles/京东员工...md, raw/01-articles/终于找到一个好用的Nginx日志分析工具了.md, raw/01-articles/coze工作流学习-Day1笔记.md.md, raw/01-articles/coze-workflow-learning-notes.md → raw/09-archive/

## [2026-08-05] ingest | 摄入「面试经典：高并发短链接系统设计」
- **变更**: 新增 source [[摘要-高并发短链接系统设计]]; 新增 concepts [[短链接系统]], [[分布式发号器]], [[Base62编码]], [[布隆过滤器]], [[哈希碰撞]], [[HTTP重定向]], [[缓存雪崩]]; 新增 entities [[Caffeine]], [[Leaf]]; 增量更新 [[雪花算法]]（补充发号器场景与 Leaf 关联）、[[sharding]]（补充短链分库分表场景关联）; 更新 [[index.md]]（1 source + 7 concepts + 2 entities）
- **冲突**: 无
- **归档**: raw/01-articles/面试经典：如何设计高并发短链接系统.md -> raw/09-archive/

## [2026-08-05] ingest | 摄入「携程二面：什么是熔断」面试文章
- **变更**: 新增 source [[摘要-携程二面-熔断]]; 新增 concepts [[熔断]], [[雪崩效应]], [[限流]], [[降级]]; 新增 entities [[Hystrix]], [[Resilience4j]]; 增量更新 [[Sentinel]]（补充熔断三态、关键参数、与 Hystrix 差异）; 更新 [[index.md]]（1 source + 4 concepts + 2 entities）
- **冲突**: 无

## [2026-08-06] ingest | 摄入 DeepSeek Harness 内测与 Agent 工程化面试题深度解析
- **变更**: 新增 source [[摘要-deepseek-harness内测]]; 新增 concepts [[Harness]]（Model + Harness = Agent 核心概念）, [[混合检索]]（KNN + BM25 混合检索技术）; 增量更新 [[DeepSeekHarness]]（覆盖旧定义，重新定义为用户端 Agent 产品，评测框架降级为次要用途）, [[PaiCLI]]（补充 Agent 完整流程/审批机制/工具 Schema 约束/容错等）, [[ReAct_Agent]]（补充完整 ReAct 流程 5 步骤与局限性）, [[context-compression]]（补充 200K 窗口触发阈值公式与三步压缩流程）, [[DeepSeek]]（补充 DSH 内测信息）, [[沉默王二]]（补充新来源）; 更新 [[index.md]]（1 source + 2 concepts + 6 updates）
- **冲突**: [[DeepSeekHarness]] 定义冲突（评测框架 vs 用户端 Agent 产品），用户选择 B) 用新知识覆盖，已更新定义并标注处理记录
- **归档**: raw/01-articles/DeepSeek员工：Harness开始内测...md → raw/09-archive/
- **变更**: 新增 source [[摘要-多Agent协作开发框架]]; 新增 concepts [[role-isolation]], [[adversarial-review]]; 增量更新 [[multi-agent-collaboration]]（新增模式 B：Planner/Coder/Reviewer 三角色框架 + 文件交接 + 防包容机制，与既有 Skill 驱动分工模式并列）; 更新 [[index.md]]（1 source + 2 concepts + 1 update）
- **冲突**: 无（新内容与既有页面互补，无冲突）
- **归档**: raw/01-articles/multi-agent-collaboration.md -> raw/09-archive/
- **输出**: 引用 [[oh-my-vs-kick-开源项目命名差异]]; 知识库已有直接对应的 synthesis 页面，直接引用回答（全家桶配置 vs 极简起步模板）；即时回答未保存

## [2026-08-06] query | oh-my-* 项目与 kickstart.* 项目的区别
- **输出**: 引用 [[oh-my-vs-kick-开源项目命名差异]]; 用户反馈原总结不完整，经 exa 联网搜索（oh-my-zsh 命名起源/Robby Russell 访谈、oh-my-posh 历史、oh-my-bash/oh-my-fish/oh-my-tmux 家族、kickstart.nvim 官方定位、kickstart vs LazyVim/NvChad distribution 对比）后，重写 synthesis 页面：新增命名起源章节、家族成员图谱、"反 distribution"路线、distribution 生态对照表；新增实体 [[RobbyRussell]]（oh-my-zsh 创建者/curator）；更新 [[index.md]]（1 entity + 1 synthesis 描述）
- **冲突**: 无

## [2026-08-05] query | 推荐 pi 工作开发的扩展安装清单
- **输出**: 引用 [[pi-扩展生态与开发指南]], [[PiAgent]], [[MCP]]; 按三档给出推荐（必装安全类/工作流类/按需类）；已补充进 [[pi-扩展生态与开发指南]] 新增"六、工作开发推荐安装清单"章节
- **冲突**: 无

## [2026-08-05] query | Pi 现成扩展查找渠道与扩展开发规范
- **输出**: 引用 [[PiAgent]], [[Skill]], [[Agent]], [[MCP]], [[OpenCode]]; 知识库无扩展生态内容，经 web 综合（官方 docs/extensions.md、examples 目录、pi.dev、npm registry）；已固化为 [[pi-扩展生态与开发指南]]（更新 index.md）
- **冲突**: 无

## [2026-08-05] query | 解释"个人高手/要掌控一切/省钱/多模型适合 Pi"的画像含义
- **输出**: 引用 [[PiAgent]], [[OpenCode]], [[ClaudeCode]]; 展开四特质含义（原语组合哲学/控制权/零订阅+低token/多模型按任务分配），并给出反例画像（开箱即用党不适合）; 即时回答未保存

## [2026-08-05] query | 确认 pi 是否适合非高手用于工作开发（选型确认）
- **输出**: 引用 [[PiAgent]], [[OpenCode]], [[ClaudeCode]], [[Codex]]; 确认"求稳用成熟工具"成立，并补充 pi 是"毛坯房非危房"、OpenCode 为务实折中选择；即时回答未保存

## [2026-08-05] query | pi-agent 对 Node.js 的最低版本要求
- **输出**: 引用 [[PiAgent]]; 知识库无版本要求记录，降级声明后经 web 验证（earendil-works/pi changelog + npm EBADENGINE + Pi Agent Platform 发布文档）——最低 Node.js >= 22.19.0; 即时回答未保存

## [2026-08-05] query | 验证 cc-switch / Codex++ 对 Codex 桌面版多模型与插件支持的说法
- **输出**: 引用 [[Codex]]; 知识库无 cc-switch/Codex++/插件市场 专门页面，经 web 验证（cc-switch issue #3340/#3605、openai/codex issue #21959/#16903、CodexPlusPlus GitHub、Codex 官方插件文档）；已固化为 [[codex-desktop-多模型与插件支持现状]]（更新 index.md）
- **冲突**: 无

## [2026-08-05] ingest | 摄入「面试官皱眉：superpowers 和 grill-me 怎么选」苏三文章
- **变更**: 新增 source [[摘要-superpowers-grill-me怎么选]]; 新增 entity [[GrillMe]]（编码前需求澄清 skill，追问设计分支至共识）; 增量更新 [[Superpowers]]（补充"与 grill-me 的配合"章节、组合工作流、关联连接）、[[MattPocock]]（补充新来源与 GrillMe 关联）、[[苏三]]（补充新来源与提炼实体）; 更新 [[index.md]]（1 source + 1 entity）
- **冲突**: [[GrillMe]] 与 [[MattPocock]] 记载的"作者已撤下 /grill-me 从默认推荐位"表述并存——前者讲作者对自家 skill 编排的调整，后者讲 grill-me 相对 superpowers 的定位差异，已在 [[GrillMe#知识冲突]] 区块标注，非覆盖性冲突
- **归档**: raw/01-articles/面试官皱眉：你懂 Vibe Coding，那你说superpowers和grill-me怎么选？，我：小孩才做选择，我全都要！.md → raw/09-archive/

## [2026-08-04] ingest | 批量摄入 5 篇已处理文章（补充索引同步）
- **变更**: 补充注册 6 个已存在但未同步索引的摘要到 [[index.md]]：[[摘要-通用万能Prompt模板]], [[摘要-提示词三大原则-定角色明任务给素材]], [[摘要-java-boolean-is-naming-pitfall]], [[摘要-java-boolean-is-serialization-pitfall]], [[摘要-pi-agent-core-principles]], [[摘要-pi-agent-production-guide]]
- **冲突**: 无（所有摘要、实体、概念页面此前已创建，本次仅同步索引）
- **归档**: raw/01-articles/ 下 5 个文件 → raw/09-archive/

## [2026-08-04] query | mvnd 完全讲解教程
- **输出**: 已保存至 [[mvnd-complete-guide]]（web 搜索 + 综合整理）
- **冲突**: 无（知识库此前无 mvnd 相关内容）

## [2026-08-04] ingest | 摄入 Sa-Token 权限认证框架深度解析文章
- **变更**: 新增摘要 [[摘要-为什么越来越多人用Sa-Token]]; 新增实体 [[Sa-Token]]; 新增概念 [[权限认证框架]], [[分布式会话]], [[核心-插件-适配器模型]]; 增量更新 [[SpringSecurity]]（补充与 Sa-Token 对比表）; 增量更新 [[sa-token-vs-jwt-spring-security]]（补充来源）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: raw/01-articles/为什么越来越多人用Sa-Token？.md → raw/09-archive/

## [2026-08-03] ingest | 摄入 LangChain4j 入门指南（苏三）
- **变更**: 新增摘要 [[摘要-LangChain4j入门指南-苏三]]; 增量更新 [[LangChain4j]]（补充 ChatMessage 五种类型、优缺点总结、与 Spring AI 对比表、生产避坑指南6条）; 增量更新 [[ChatMemory]]（补充"记忆 vs 历史记录"关键区分）; 增量更新 [[AIService]]（补充支持的能力列表：静态/动态系统消息/共享记忆/多用户记忆/RAG检索增强）; 增量更新 [[RAG]]（补充进阶版 RAG 流水线化特性）; 更新 [[index.md]]
- **冲突**: 无（LangChain4j 版本 1.15.1 为过时快照，已有统一版本 1.17.2，未产生冲突）
- **归档**: raw/01-articles/LangChain4j 入门指南.md → raw/09-archive/

## [2026-08-03] ingest | 批量摄入 5 篇新文章（book-to-skill / DeepSeek V4-Flash / Embabel / OKF / MCP 第五版）
- **变更**: 新增摘要 [[摘要-book-to-skill]], [[摘要-deepseek-v4-flash发布]], [[摘要-embabel]], [[摘要-okf]], [[摘要-mcp-v5-openclaw-net]]; 新增实体 [[BookToSkill]], [[DeepSeekHarness]], [[崔添翼]], [[Embabel]], [[RodJohnson]], [[OKF]], [[OpenWiki]], [[OpenClawNET]]; 新增概念 [[DiscoveryLoopTax]], [[后训练]], [[GOAP]], [[UtilityAI]], [[LLMWiki]], [[MRTR]]; 增量更新 [[DeepSeek]]（补充 V4-Flash 正式版/后训练案例）, [[SpringAI]]（补充与 Embabel 分层关系）, [[MCP]]（补充第五版无状态化/MRTR/扩展）, [[OpenClaw]]（补充 OpenClaw.NET 关联）, [[程序员追风]]（补充 book-to-skill 来源）; 更新 [[index.md]]
- **冲突**: 无（注意到 4 个 raw 文件内容完全重复为同一篇 book-to-skill 文章，合并为单一摘要）
- **归档**: raw/01-articles 下 8 个文件 → raw/09-archive/

## [2026-07-31] ingest | 摄入 Spring Boot JSON 安全性排行文章
- **变更**: 新增 [[摘要-spring-boot-json-security]]; 新增实体 [[Gson]], [[FastJson2]], [[JSON-B]]; 新增概念 [[AutoType]], [[SafeMode]], [[多态反序列化]]; 增量更新 [[Jackson]]（补充 Jackson 3/2026 CVE）, [[FastJson]]（补充 FastJson2 分代/多轮 CVE）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: raw/01-articles/Spring Boot 中使用 JSON：安全性排行推荐.md → raw/09-archive/

## [2026-07-31] ingest | 摄入 Spring Boot 4 模块化架构文章
- **变更**: 新增 [[摘要-springboot4-模块化架构]]; 增量更新 [[SpringBoot]]（补充"SpringBoot 4 模块化架构"章节：模块拆分、测试 Starter 模块化、迁移指南、Classic Starters 过渡方案）; 更新 [[index.md]]
- **冲突**: 无（本文模块化架构与已有 Undertow 移除/4.1.0 特性为互补视角）
- **归档**: raw/01-articles/SpringBoot4 新特性：模块化架构.md → raw/09-archive/

## [2026-07-29] ingest | 摄入 Spring Boot 4.0 弃用 Undertow 文章
- **变更**: 新增 [[摘要-spring-boot-4-0-removes-undertow]]; 新增实体 [[Undertow]], [[Jetty]], [[RedHat]], [[JakartaEE]]; 新增概念 [[servlet-6-1]]; 增量更新 [[SpringBoot]]（补充 Spring Boot 4.0 Servlet 6.1 强制依赖与 Undertow 移除）、[[Servlet]]（补充 Servlet 6.1 章节）、[[Tomcat]]（补充 Tomcat 11 Servlet 6.1 支持）；更新 [[index.md]]
- **冲突**: 无

## [2026-07-29] lint | 修正 OpenSpec synthesis 页面中 explore 自动比对的错误表述
- **变更**: 更新 [[openspec-archive-modify-and-token-tradeoff]]（"explore 阶段先做差异核对"->"手动要求差异核对"，明确 explore 是纯对话工具不会自动扫描代码；修正实践建议中"必做 explore 差异核对"->"主动要求 AI 做差异核对"）
- **冲突**: 无（纠正本会话之前的表述不精确）

## [2026-07-29] query | 澄清 explore 命令不会自动比对代码与 spec
- **输出**: 引用 [[OpenSpec]]; 即时回答未保存（等待用户确认是否修正已有 synthesis）

## [2026-07-29] synthesis | 更新 OpenSpec 权衡分析，补充 spec rot 风险与补录机制
- **变更**: 更新 [[openspec-archive-modify-and-token-tradeoff]]（新增"三、跳过流程的代价：未记录小改动与 spec rot"章节，补全"小活儿别用"结论的边界条件）；补充 tags 增加 SpecRot
- **引用**: [[OpenSpec]], [[delta-spec]], [[openspec-brownfield-usage-guide]], [[摘要-spec-superflow-融合工作流]], [[SpecSuperflow]]
- **冲突**: 无

## [2026-07-29] query | 解析 OpenSpec 未记录小改动的 spec rot 风险与补录机制
- **输出**: 引用 [[OpenSpec]], [[delta-spec]], [[openspec-brownfield-usage-guide]], [[摘要-spec-superflow-融合工作流]], [[SpecSuperflow]]; 即时回答未保存（等待用户确认是否更新已有 synthesis）

## [2026-07-29] synthesis | 固化 OpenSpec 归档修改流程与 Token 成本权衡分析
- **变更**: 新增 [[openspec-archive-modify-and-token-tradeoff]]；更新 [[index.md]] Syntheses 分类；更新 [[openspec-brownfield-usage-guide]]（补充反向关联链接）
- **引用**: [[OpenSpec]], [[delta-spec]], [[规范驱动开发]], [[摘要-claude-code-best-practice-苏三视角]], [[ContextEngineering]], [[VibeCoding]], [[SpecSuperflow]], [[摘要-OpenSpec规范驱动AI编程框架]], [[摘要-spec-superflow-融合工作流]]
- **冲突**: 无

## [2026-07-29] query | 解析 OpenSpec 已归档需求的修改流程及 token 消耗权衡分析
- **输出**: 引用 [[OpenSpec]], [[delta-spec]], [[摘要-OpenSpec规范驱动AI编程框架]], [[摘要-spec-superflow-融合工作流]], [[规范驱动开发]], [[摘要-claude-code-best-practice-苏三视角]], [[ContextEngineering]], [[VibeCoding]], [[SpecSuperflow]]; 即时回答未保存（等待用户确认是否固化为 synthesis）

## [2026-07-24] ingest | 摄入 Maven 4 重构文章与生产级 Agent 设计面试文章
- **变更**: 更新 [[摘要-maven-4-重构]]（补充 Artifact 类型、Tree-based Lifecycle、条件表达式等）；更新 [[Maven]]（补充核心架构调整细节）；新增 [[摘要-生产级Agent设计]]；更新 [[PaiCLI]]（补充三种运行模式、记忆系统、上下文压缩等）；更新 [[context-compression]]（补充 Map-Reduce 分片摘要）；更新 [[渐进式披露]]（补充三阶段实现）；更新 [[沉默王二]]（补充来源）；新增 [[指数退避重试]]；新增 [[记忆系统-时间衰减加权]]；新增 [[智能客服Agent设计]]；新增 [[电商流量尖峰处理]]；更新 [[index.md]]
- **冲突**: 无

## [2026-07-27] ingest | 批量摄入 4 篇技术文章（SkyWalking Agent/Druid 优化/OnlyOffice 集成/AI Agent 项目推荐）
- **变更**: 新增 [[摘要-skywalking-java-agent-使用]]、[[摘要-druid-连接池极致优化]]、[[摘要-springboot-onlyoffice-在线编辑]]、[[摘要-推荐5个AI-Agent项目]]；新增 [[Halo]]、[[OnlyOffice]]、[[Apdex]]；更新 [[SkyWalking]]（补充 Java Agent 配置与 Web 界面功能）；更新 [[Druid]]（补充参数调优/监控/安全/泄漏检测）；更新 [[在线文档处理]]（补充 OnlyOffice 方案）；更新 [[index.md]]
- **冲突**: 无

## [2026-07-27] lint | 自动修复死链和未同步索引
- **变更**: 修复 `[[marka.md]]`→`[[marka]]`（3 处概念页面 + index.md）；修复大小写 `[[Claude-code-best-practice]]`→`[[claude-code-best-practice]]`、`[[LM Studio]]`→`[[LM_Studio]]`、`[[Context Tray]]`→`[[ContextTray]]`；注册 13 个未同步索引文件到 [[index.md]]（Entities: ArchitectureDiagramGenerator, CocoonAI, JetBrainsMono, RadixUI, React, TailwindCSS; Concepts: AI终端, Checkpoint, Protobuf, ToolCalling, auto-mode, gRPC, 知识图谱）
- **冲突**: 无
- **变更**: 新增 [[摘要-skywalking-java-agent-使用]]、[[摘要-druid-连接池极致优化]]、[[摘要-springboot-onlyoffice-在线编辑]]、[[摘要-推荐5个AI-Agent项目]]；新增 [[Halo]]、[[OnlyOffice]]、[[Apdex]]；更新 [[SkyWalking]]（补充 Java Agent 配置与 Web 界面功能）；更新 [[Druid]]（补充参数调优/监控/安全/泄漏检测）；更新 [[在线文档处理]]（补充 OnlyOffice 方案）；更新 [[index.md]]
- **冲突**: 无

## [2026-07-23] synthesis | 固化 Agent 与 RAG 通信方式对比
- **变更**: 新增 [[agent-rag-communication-comparison]]；更新 [[index.md]] Syntheses 分类
- **引用**: [[MCP]], [[FunctionCalling]], [[RAG]], [[Agent]], [[Skill]], [[知识库-skill-solutions]], [[摘要-RAG-KAG双引擎知识库系统]], [[摘要-rag-api-call]], [[摘要-codegraph-mcp-gateway]], [[LangChain4j]], [[SpringAI]]
- **冲突**: 无

## [2026-07-23] query | Agent 与 RAG 通信方式对比
- **输出**: 引用 [[MCP]], [[FunctionCalling]], [[知识库-skill-solutions]], [[RAG]], [[Agent]], [[摘要-RAG-KAG双引擎知识库系统]], [[摘要-rag-api-call]], [[摘要-codegraph-mcp-gateway]]; 即时回答未保存（待用户确认是否固化为 synthesis）
- **结论**: 通信方式不止 MCP，至少四种——Function Calling/@Tool（进程内）、MCP（标准化跨进程）、HTTP API（独立服务）、Skill（轻量文件检索）

## [2026-07-23] query | 解释 RAG 概念
- **输出**: 引用 [[RAG]], [[摘要-为什么Claude-Code不用RAG检索代码]], [[AgenticSearch]]; 即时回答未保存
- **引用**: [[RAG]], [[AgenticSearch]], [[AgenticRAG]], [[GraphRAG]], [[ContextEngineering]]

## [2026-07-23] query | 对比 Trae 智能体与 Claude Code 智能体功能
- **输出**: 即时回答未保存
- **引用**: [[ClaudeCode]], [[动态工作流]], [[Command-Agent-Skill编排]], [[子Agent编排]], [[Skill]]

## [2026-07-23] synthesis | 保存 Trae vs Claude Code 智能体对比
- **变更**: 新增 [[trae-vs-claude-code-agent-comparison]]；更新 [[index.md]]
- **冲突**: 无

## [2026-07-23] query | 知识库优先检索的 Skill 实现方案
- **输出**: 即时回答未保存
- **引用**: [[Skill]], [[CLAUDEmd]], [[AutoMemory]], [[RAG]], [[Hooks]]

## [2026-07-23] synthesis | 保存知识库优先检索方案
- **变更**: 新增 [[knowledge-base-skill-solutions]]；更新 [[index.md]]
- **冲突**: 无
- **变更**:
  - 新增 source [[摘要-git-撤回已push代码]]（小哈学Java，Git 撤回已 push 代码的四种方法对比）
  - 增量更新 entity [[Git]]（补充"撤回已 Push 代码的四种方法"章节：手动恢复/git revert/新建分支/git reset+force push，含四种 reset 模式 Soft/Mixed/Hard/Keep 对比表）
  - 更新 [[index.md]] 加入 1 个新 source 条目
- **冲突**: 无
- **归档**: raw/01-articles/面试官：Git 如何撤回已 Push 的代码？问倒一大片。。。.md -> raw/09-archive/

## [2026-07-08] ingest | 摄入 Gateway 网关、Agent/Tools/Workflow 区别、无人图书柜 3 篇文章
- **变更**:
  - 新增 sources: [[摘要-gateway网关]], [[摘要-agent-tools-workflow区别]], [[摘要-无人图书柜项目]]
  - 新增 entities: [[Zuul]], [[程序汪]], [[UniApp]]
  - 新增 concepts: [[网关]], [[AI工作流]], [[MQTT协议]]
  - 增量更新 entity [[SpringCloudGateway]]（补充网关五大核心作用、Route/Predicate/Filter 三核心概念、Gateway vs Zuul 对比、自定义鉴权过滤器）
  - 增量更新 concept [[Agent]]（补充 Tools/Workflow/Agent 层级递进关系与 Anthropic "简单胜于复杂"选型原则）
  - 增量更新 concept [[FunctionCalling]]（补充 Tools 概念：离散函数、description 字段决定工具选择）
  - 更新 [[index.md]] 加入 9 个新条目（3 source + 3 entity + 3 concept）
- **冲突**: 无（[[AI工作流]] 与已有 [[dynamic-workflow]] 为不同概念，已在页面中明确区分标注）

## [2026-07-08] ingest | 批量摄入 8 篇 raw/01-articles 技术资料 + 2 篇补归档
- **变更**:
  - 新增 sources: [[摘要-powerjob-分布式任务调度]], [[摘要-双亲委派模型]], [[摘要-aot-vs-jit编译]], [[摘要-springboot脚手架搭建]], [[摘要-springboot3.2-graalvm上手]], [[摘要-logback-vs-log4j2]], [[摘要-ponytail-ai减代码]], [[摘要-gsd-core-ai工作流]]
  - 新增 entities: [[PowerJob]], [[XXL-JOB]], [[Quartz]], [[GraalVM]], [[HotSpot]], [[MapStruct]], [[Golang]], [[Rust]], [[ActixWeb]], [[Logback]], [[Log4j2]], [[SLF4J]], [[Ponytail]], [[GSDCore]]
  - 新增 concepts: [[双亲委派模型]], [[类加载器]], [[SPI机制]], [[AOT编译]], [[JIT编译]], [[任务调度]], [[日志框架]], [[过度工程化]]
  - 更新 [[index.md]] 加入 30 个新条目（8 source + 14 entity + 8 concept）
- **冲突**: 无
- **归档**: raw/01-articles/ 11 个源文件至 raw/09-archive/；补归档 2 个已有 source 对应的文件

## [2026-07-08] ingest | 摄入 Transformer 与训练-微调范式科普文章
- **变更**:
  - 新增 source [[摘要-transformer-训练微调范式]]（博客园橙子家，Transformer 架构 + 训练-微调范式系统讲解）
  - 新增 entities: [[Transformer]], [[Google]], [[Sora]], [[AlphaFold2]], [[FigureAI]], [[Tesla]], [[LlamaFactory]]
  - 新增 concepts: [[自注意力机制]], [[QKV]], [[预训练]], [[基座模型]], [[SFT]], [[RLHF]], [[PEFT]], [[合成数据]], [[CNN]], [[RNN]]
  - 增量更新 entity [[LoRA]]（补充行业占比 95%+、参数占比 0.1%~1%、消费级显卡 RTX 4090 支持、成本骤降数据）
  - 增量更新 concept [[微调]]（补充微调三阶段分类体系 SFT→RLHF→PEFT、行业趋势、合成数据与端侧微调）
  - 更新 [[index.md]] 加入 18 个新条目（1 source + 7 entity + 10 concept）
- **冲突**: 无
- **归档**: raw/01-articles/2026-07-07-Transformer...md + raw/_daily_digest.md → raw/09-archive/

## [2026-07-07] query | 解析 CC + 国产模型组合的泄露风险
- **输出**: 引用 [[ClaudeCode]], [[AI中转站]], [[摘要-AI中转站盈利与风险分析]], [[摘要-AI-agent工具应该怎么使用]], [[摘要-沉默王二-claude-code-底层深扒]], [[摘要-codex-vs-claude-code-对比]], [[OpenCode]], [[Codex]], [[Ollama]], [[DeepSeek]], [[摘要-Ollama+DeepSeek本地部署]]; 即时回答未保存（待用户确认是否固化为 synthesis）
- **结论**: 风险分三层——CC 必然把上下文发给 Provider / 国产厂商收到全部上下文 / 中转站叠加明文泄露与模型偷换风险；CC 非开源不可审计，建议敏感场景用开源 Harness 或离线模型

## [2026-07-07] query | 解析 OpenCode vs ClaudeCode 能力差距、隐写术风险与 IDEA 迁移方案
- **输出**: 引用 [[OpenCode]], [[ClaudeCode]], [[摘要-codex-vs-claude-code-对比]], [[摘要-沉默王二-claude-code-底层深扒]], [[沉默王二]], [[摘要-claude-code-learning-roadmap]], [[摘要-ECC-OpenCode-使用指南]], [[ECC]], [[MiMoCode]], [[AI中转站]], [[摘要-AI-agent工具应该怎么使用]]; 即时回答未保存（待用户确认是否固化为 synthesis）
- **降级**: 知识库无"隐写术/水印"专门页面，仅 [[摘要-沉默王二-claude-code-底层深扒]] 记录"阿里 7 月 10 日全面禁用 Claude"事件未明原因；该部分已按降级策略声明并以通用知识补充

## [2026-07-07] query | 解析 Redis/MySQL 双写一致性问题
- **输出**: 引用 [[Redis]], [[MySQL]], [[transaction-management]], [[idempotency]], [[distributed-lock]], [[Redisson]], [[RocketMQ]], [[RabbitMQ]], [[摘要-rabbitmq-idempotency]]; 即时回答未保存（待用户确认是否固化为 synthesis）
- **降级**: 知识库无专门讨论"Redis/MySQL 双写一致性"的页面，已按降级策略声明并基于通用知识 + 本库相关概念综合回答

## [2026-07-07] lint | 死链修复 + 索引同步 + 知识冲突解决
- **变更**:
  - 修复 2 个死链：[[Obsidian]] 中 `[[wikilink]]` → `` `[[wikilink]]` ``；[[自生长知识库]] 中 `[[ingest]]` → `` `ingest` ``
  - 注册 synthesis [[sa-token-vs-jwt-spring-security]] 到 [[index.md]] Syntheses 分类（此前文件存在但未同步索引）
  - 联网查证 [[LangChain4j]] GitHub 最新 Release 为 1.17.2，将 `## 知识冲突` 区块升级为 `## 版本信息（已统一）`，确认旧知识 1.15.1（2026-05）和新资料 1.11.0（2026-02-04）均为不同时间点真实快照，非事实冲突，已统一为 1.17.2
- **冲突**: [[LangChain4j]] 版本冲突已解决（联网核实 GitHub Release 1.17.2）
- **关联**: 与同日 [[#修复 69 个孤儿页面的反向链接]] 合计完成本轮 lint 全部修复

## [2026-07-07] lint | 修复 69 个孤儿页面的反向链接
- **变更**:
  - 扫描 wiki/ 全目录，定位 69 个无入站链接的孤儿页面（59 source + 7 synthesis + 重复项）
  - 读取每个孤儿的 `## 关联连接`，按"优先 entity、其次 concept"规则选择 1 个目标，在目标页面的 `## 关联连接` 末尾追加 `- [[孤儿]] — 简短描述`
  - 修改 34 个 entity/concept 页面，共追加 67 条反向链接（含修正首次因数组取下标 bug 误截 chosen 首字符导致的 6 项漏处理）
  - 修正 58 条因描述提取正则 bug 而误写为"核心摘要"的描述，重新基于 `## 核心摘要` 首段或正文标题生成 10-20 字描述
  - 清理 36 个文件中相邻列表项间多余空行，保持列表格式一致
- **跳过**:
  - [[摘要-追番]]：关联连接区域为"无"，无任何技术 entity/concept 关联，无法匹配目标
- **冲突**: 无
- **结果**: 剩余孤儿页面从 69 降至 1（仅剩 [[摘要-追番]]，属个人记录无技术关联）

## [2026-07-07] ingest | 摄入 4 种消息队列选型对比文章
- **变更**:
  - 新增 source [[摘要-4种消息队列如何选型]]（Kafka/RabbitMQ/RocketMQ/ActiveMQ 全面对比）
  - 新增 entity [[ActiveMQ]]（Apache JMS 消息中间件，已边缘化）
  - 增量更新 entity [[Kafka]]（补充重要概念/分区策略/优缺点/选型建议）
  - 增量更新 entity [[RabbitMQ]]（补充 AMQP 模型/交换器类型/优缺点/选型建议）
  - 增量更新 entity [[RocketMQ]]（补充架构细节/优缺点/选型建议）
  - 增量更新 concept [[message-queue]]（补充两大模式：点对点/发布订阅，六大应用场景：解耦/异步/削锋/日志/通信/广播）
  - 更新 [[index.md]]
- **冲突**: 无
- **归档**: raw/01-articles/4 种消息队列，如何选型？.md → raw/09-archive/

## [2026-07-07] ingest | 摄入 3 篇 raw/01-articles 技术资料 + 1 篇每日摘要归档
- **变更**:
  - 新增 sources: [[摘要-ai大模型学习路线]], [[摘要-maven-4-重构]], [[摘要-codex-97percent-技巧]]
  - 新增 entities: [[冰河]], [[小锋]], [[Coze]], [[Dify]]
  - 新增 concepts: [[提示词工程]], [[思维链]], [[幻觉]], [[微调]], [[Build POM 与 Consumer POM 分离]], [[计划模式]], [[Worktree]]
  - 增量更新 entities: [[Maven]]（补充 Maven 4 变化）, [[Codex]]（补充 10 条技巧）, [[苏三]]（补充新来源）
  - 增量更新 concept: [[CLAUDEmd]]（补充 AGENTS.md 四块关键内容写作方法）
  - 更新 [[index.md]]
  - 归档 raw/01-articles/ 3 个源文件 + raw/_daily_digest.md 至 raw/09-archive/
- **冲突**: 无

## [2026-07-07] query | 解析 Maven *.lastUpdated 文件用途
- **变更**: 新增 synthesis [[maven-lastUpdated-file]]；更新 [[index.md]] Syntheses 分类
- **输出**: 引用 [[摘要-maven]]，固化 synthesis 页面，包含失败缓存机制、副作用分析与清理脚本

## [2026-07-06] ingest | 摄入 LangGraph ReAct 循环手写实现文章
- **变更**: 新增 [[摘要-构建你的第一个Tool-Agent-从零理解ReAct循环]]; 新增实体 [[LangGraph]], [[LangChain]]; 新增概念 [[StateGraph]]; 增量更新 [[ReAct_Agent]]（补充实现结构：2节点+1条件边、add_messages reducer、双重安全阀、ToolMessage 失忆 Bug）; 更新 [[index.md]]
- **冲突**: 无（本文从 Python LangGraph 实现角度补充 ReAct 细节，与现有 Java 框架视角为互补）
- **归档**: raw/01-articles/构建你的第一个 Tool Agent：从零理解 ReAct 循环.md → raw/09-archive/

## [2026-06-30] ingest | 摄入 5 篇 raw/01-articles 技术资料
- **变更**:
  - 新增 sources: [[摘要-reader-filterreader-pushbackreader源码]], [[摘要-casebook-ai-native-testcase-workflow]], [[摘要-langchain4j-langgraph4j-comparison]], [[摘要-step-3-7-flash-agent横评]], [[摘要-claude-code-learning-roadmap]]
  - 新增 entities: [[Reader]], [[FilterReader]], [[PushbackReader]], [[Casebook]], [[LangGraph4j]], [[Step3Flash]], [[Qwen]]
  - 新增 concepts: [[AI原生测试用例工程化]], [[Agent工作流编排]]
  - 增量更新 entities: [[ClaudeCode]], [[LangChain4j]], [[DeepSeek]], [[Gemini]], [[Java]]
  - 增量更新 concepts: [[AICoding]], [[Agent]], [[Skill]], [[MCP]], [[RAG]], [[FunctionCalling]], [[multi-agent-collaboration]], [[装饰器模式]]
  - 更新 [[index.md]]
  - 归档 raw/01-articles/ 5 个源文件至 raw/09-archive/
- **冲突**: [[LangChain4j]] 最新版本信息存在差异（旧知识 1.15.1/2026-05，新资料 1.11.0/2026-02-04），已按用户选择保留两种说法并标注在“知识冲突”区块


- **变更**: 新增 source [[摘要-doubao-seed2-1-pro-douyin]]（秋芝2046 对豆包 Seed2.1 Pro 的办公 Agent、前端生成、视频转文字与多工具调用实测）；更新 [[index.md]] Sources 分类
- **冲突**: 无

## [2026-07-06] query | 讲解 ReAct 循环的概念与工作原理
- **输出**: 即时回答 + 已保存为 [[react-loop-explanation]]
- **引用**: [[ReAct_Agent]], [[ReActAgent]], [[Agent]], [[ToolPipeline]], [[HarnessAgent]], [[SpringAI_Alibaba]], [[SolonAI]], [[AgentScope_Java]]

## [2026-07-30] query | OpenSpec 在已有项目的安装步骤
- **输出**: 引用 [[OpenSpec]], [[openspec-brownfield-usage-guide]], [[openspec-archive-modify-and-token-tradeoff]], [[摘要-OpenSpec规范驱动AI编程框架]]; 即时回答未保存

## [2026-07-29] ingest | 摄入 AgentBro 多 Agent Skill 治理工具文章
- **变更**:
  - 新增 source [[摘要-agentbro-skill-management]]（程序员追风/石人闯的 AgentBro macOS 多 Agent Skill 治理工具详解）
  - 新增 entity [[AgentBro]]（macOS 多 Agent Skill 治理工具，中心库唯一事实源 + 技能包开关 + 扫描接管 + 远程管理）
  - 新增 entity [[AgentBroRemote]]（远程管理组件，SSH 隧道远程服务器 Agent 统一管理）
  - 新增 entity [[AgentBroMarket]]（内置技能市场，按创作者分组）
  - 新增 entity [[ShirenChuang]]（程序员追风，AgentBro 作者）
  - 新增 concept [[SkillCentralLibrary]]（中心库唯一事实源）
  - 新增 concept [[SkillPackage]]（技能包开关机制）
  - 新增 concept [[SkillSoftLink]]（软链接分发机制）
  - 新增 concept [[SkillScanTakeover]]（扫描接管存量机制）
  - 新增 concept [[SkillConflictResolution]]（同名冲突解决）
  - 新增 concept [[SkillTestPackage]]（测试包观察期）
  - 新增 concept [[AgentSpecificSkillPackages]]（Agent 维度技能包隔离）
  - 新增 concept [[RemoteAgentManagement]]（远程 Agent 管理）
  - 更新 [[index.md]]
- **冲突**: 无

## [2026-07-28] ingest | 摄入分库分表分页查询面试文章
- **变更**: 新增 [[摘要-分库分表分页查询]]; 新增实体 [[得物]], [[Canal]]; 新增概念 [[游标分页]], [[异构索引]], [[CQRS]]; 增量更新 [[小哈]]（补充新来源）; 增量更新 [[sharding]]（展开分页查询四大方案详解）; 更新 [[index.md]]
- **冲突**: 无

## [2026-07-28] ingest | 补充归档 Matt Pocock 文章
- **变更**: 源文件 `Matt Pocock...grill-me...这几个.md` 此前已完整编译为 [[摘要-mattpocock-skills]] 和 [[MattPocock]]，仅遗漏归档步骤，本次补齐
- **冲突**: 无
- **归档**: raw/01-articles/Matt Pocock... → raw/09-archive/

## [2026-07-06] query | 对比 ReAct 与 Plan-and-Execute 的区别
- **输出**: 即时回答 + 已保存为 [[react-vs-plan-execute]]
- **引用**: [[ReAct_Agent]], [[Research-Plan-Execute-Review-Ship]], [[Agent]], [[AICoding]], [[VibeEngineering]], [[claude-code-best-practice]]

# Wiki 操作日志

## [2026-08-05] query | 汇总 Pi Agent 完全教程
- **输出**: 引用 [[PiAgent]], [[摘要-pi-agent-core-principles]], [[摘要-pi-agent-production-guide]], [[pi-扩展生态与开发指南]], [[CLAUDEmd]], [[ContextEngineering]]; 知识库无完整教程，经 web 补充（官方 docs quickstart/usage）后综合成十八章节教程；已固化为 [[pi-agent-complete-guide]]（更新 index.md）
- **冲突**: 无

## [2026-06-29] ingest | 摄入双 Token 续签设计文章 + 补归档 Token-Redis 面试文
- **变更**:
  - 新增 source [[摘要-jwt-双token续签设计]]（胖虎《一个 Token 就够了，JWT 续签为什么要搞 Access Token + Refresh Token 双 Token？》）
  - 新增 concept [[refresh-token-rotation]]（轮换 + Token Family 重放检测 + 前端 401 并发刷新坑 + 退出/改密/封禁场景）
  - 增量合并 [[dual-token-mechanism]]：补充"单 Token 根本矛盾"、"Refresh Token 不应做成 JWT 的可撤销登录态"、"存储位置建议"、"不适合双 Token 的场景"四节
  - 已存在的 [[摘要-token-redis-interview]] 对应源文件 `面试中被嘲笑Token放在Redis里？.md` 此次仅归档
  - 更新 [[index.md]] 加入 2 个新条目（1 source + 1 concept）
  - 归档 raw/01-articles/ 2 个文件至 raw/09-archive/
- **冲突**: 无（两篇文章为互补视角，token-redis-interview 偏"是什么/怎么做"，本次新文偏"为什么/工程边界"）

## [2026-06-29] ingest | 补归档 4 个已编译源文件
- **变更**: 将 raw/01-articles/ 下 4 个文件移入 raw/09-archive/，对应 sources [[摘要-codex-vs-claude-code-对比]]、[[摘要-fastapi-入门教程]]、[[摘要-国产大模型实战横评]]、[[摘要-二维码扫码登录原理]] 此前已创建并注册到 [[index.md]]，仅遗漏归档步骤本次补齐
- **冲突**: 无

## [2026-06-26] query | 解答 ECC 是什么、能干什么、怎么用
- **输出**: 即时回答未保存；引用 [[ECC]], [[摘要-ECC使用教程]]，对比 [[Superpowers]] / [[OpenSpec]] / [[SpecKit]] / [[规范驱动开发]]

## [2026-06-26] synthesis | 横向对比 4 套 Claude Code 增强框架
- **输出**: 新增 [[claude-code-增强框架对比]]（synthesis 页），覆盖 [[ECC]] / [[Superpowers]] / [[OpenSpec]] / [[SpecKit]] 的定位、关键差异、选型指南、组合实践；更新 [[index.md]] Syntheses 分类

## [2026-06-26] ingest | 摄入 Spring Boot 4.1 与 AI 编程治理三方对比
- **变更**:
  - 新增 sources: [[摘要-spring-boot-4.1-发布]], [[摘要-superpowers-openspec-speckit对比]], [[摘要-superpowers到底是什么]], [[摘要-程序员AI画图技巧]], [[摘要-claude-code-best-practice-苏三视角]]
  - 新增 entities: [[Superpowers]], [[SpecKit]], [[Mermaid]], [[PlantUML]], [[Graphviz]], [[draw-io]], [[ObsidianCanvas]], [[SVG]]
  - 新增 concepts: [[文本绘图]], [[规范驱动开发]]
  - 更新 [[SpringBoot]] 加入 4.1.0 章节；更新 [[OpenSpec]] 关联三方对比来源；更新 [[claude-code-best-practice]] 补充三条实战技巧与跨模型组合
  - 更新 [[index.md]]
  - 归档 raw/01-articles/ 全部 9 个待处理文件（含 4 个已处理的二次剪藏副本，以 `.duplicate-2026-06-25.md` 后缀保存）
- **冲突**: 无

## [2026-06-08] ingest | 摄入 MinIO 介绍与 2 篇 ES 深度文章
- **变更**: 新增 [[摘要-minio-intro]], [[摘要-elasticsearch-8.10-install]], [[摘要-elasticsearch-comprehensive-guide]]; 新增实体 [[MinIO]]; 新增概念 [[BM25]]; 更新 [[Elasticsearch]], [[analyzer]], [[inverted-index]], [[full-text-search]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-19] ingest | 批量摄入 raw/01-articles/ 全部 71 个文件到知识库
- **变更**: 新增 71 篇 source 摘要; 新增 24 个实体页面; 新增 6 个概念页面; 更新 [[index.md]]
- **冲突**: 无（知识库首次构建）

## [2026-05-19] query | MyBatis-Plus 是否需要 MySQL 驱动包
- **输出**: 引用 [[摘要-springboot整合mybatisPlus]], [[MyBatisPlus]], [[MySQL]]

## [2026-05-19] ingest | 摄入 Elasticsearch 入门教程
- **变更**: 新增 [[摘要-elasticsearch-quick-start]]; 新增实体 [[Elasticsearch]], [[Kibana]], [[Lucene]], [[Solr]]; 新增概念 [[inverted-index]], [[full-text-search]], [[analyzer]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-19] query | Solr vs ES 对比及技术选型
- **输出**: 引用 [[Solr]], [[Elasticsearch]], [[elasticsearch-disadvantages]]

## [2026-05-19] query | ES 使用缺点分析
- **输出**: 已保存至 [[elasticsearch-disadvantages]]

## [2026-05-19] ingest | 摄入 Spring Boot 集成 LangChain4j 教程
- **变更**: 新增 [[摘要-如何在Spring-Boot中无缝集成LangChain4j]]; 更新 [[LangChain4j]], [[AIService]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-19] ingest | 摄入 DeepSeek TUI 编程神器介绍
- **变更**: 新增 [[摘要-推荐deepseek-v4-编程神器]], [[DeepSeek]], [[DeepSeekTUI]]; 更新 [[Agent]], [[MCP]], [[index.md]]
- **冲突**: 无

## [2026-05-20] ingest | 引入字节跳动百亿级消息队列设计解析
- **变更**: 新增 [[摘要-bytedance-mq-design]], [[Kafka]], [[RabbitMQ]], [[Pulsar]], [[BookKeeper]]; 新增概念 [[message-queue]], [[sequential-io]], [[tiered-storage]], [[consistent-hashing]], [[isr]]; 更新 [[RocketMQ]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-20] ingest | 摄入 skill-creator 使用与优化指南
- **变更**: 新增 [[摘要-skill-creator-guide]], [[SkillCreator]], [[meta-skill]]; 更新 [[ClaudeCode]], [[Skill]], [[index.md]]
- **冲突**: 无

## [2026-05-20] ingest | 摄入 Claude Code 不用 RAG 检索代码的分析文章
- **变更**: 新增 [[摘要-为什么Claude-Code不用RAG检索代码]], [[AgenticSearch]], [[Ripgrep]], [[Cursor]], [[BorisCherny]]; 更新 [[ClaudeCode]], [[RAG]], [[index.md]]
- **冲突**: 无

## [2026-05-20] ingest | 摄入 JWT+Redis 认证分析文章
- **变更**: 新增 [[摘要-token-redis-interview]], [[JWT]], [[jwt-stateless]], [[token-blacklist]], [[dual-token-mechanism]]; 更新 [[Redis]], [[index.md]]
- **冲突**: 无

## [2026-05-20] ingest | 摄入 SpringBoot 4 + Spring Security 7 + Vue3 前后端分离最佳实践
- **变更**: 新增 [[摘要-springboot4-security7-vue3-best-practice]], [[Vue3]], [[Pinia]], [[Axios]], [[ElementPlus]], [[frontend-backend-separation]], [[rbac]], [[cors]]; 更新 [[SpringBoot]], [[SpringSecurity]], [[Redis]], [[index.md]]
- **冲突**: 无

## [2026-05-20] ingest | 摄入高并发防重复下单文章
- **变更**: 新增 [[摘要-prevent-duplicate-order]], [[idempotency]], [[distributed-lock]]; 更新 [[Redis]], [[RocketMQ]], [[index.md]]
- **冲突**: 无

## [2026-05-20] ingest | 摄入 Java 泛型详解文章
- **变更**: 新增 [[摘要-java-generics-explained]], [[generics]]; 更新 [[Java]], [[index.md]]
- **冲突**: 无

## [2026-05-22] ingest | 摄入 Claude Code Spring Boot Skills 实战文章
- **变更**: 新增 [[摘要-claude-code-springboot-skills]]; 新增实体 [[dr-jskill]], [[agent-skill-java-spring-framework]], [[sivalabs-agent-skills]], [[spring-testing-skills]]; 新增概念 [[ai-agent-skill]]; 更新 [[ClaudeCode]], [[index.md]]
- **冲突**: 无

## [2026-05-22] query | 查询4个Spring Skill的使用时机
- **输出**: 引用 [[dr-jskill]], [[agent-skill-java-spring-framework]], [[sivalabs-agent-skills]], [[spring-testing-skills]], [[摘要-claude-code-springboot-skills]]

## [2026-05-22] ingest | 固化Spring Skill使用指南为synthesis
- **变更**: 新增 [[spring-skill-usage-guide]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-22] query | Spring AI vs LangChain4J 企业级选型对比
- **输出**: 引用 [[LangChain4j]], [[摘要-LangChain4j-Java-AI智能体开发]], [[sivalabs-agent-skills]], [[spring-testing-skills]]; 即时回答未保存

## [2026-05-22] ingest | 固化 Spring AI vs LangChain4J 对比为 synthesis
- **变更**: 新增 [[spring-ai-vs-langchain4j]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-22] ingest | 摄入 raw/01-articles/ 全部 5 篇技术资料
- **变更**: 新增 [[摘要-jenkins]], [[摘要-spring-ai]], [[摘要-spring-security]], [[摘要-maven]], [[摘要-java-ai-langchain4j]]; 新增实体 [[Jenkins]], [[GitLab]], [[Maven]], [[SpringAI]], [[Ollama]], [[Nexus]]; 新增概念 [[CI-CD]], [[ChatClient]]; 更新 [[SpringSecurity]], [[LangChain4j]], [[RAG]], [[FunctionCalling]], [[MCP]], [[index.md]]
- **冲突**: 无

## [2026-05-22] ingest | 批量摄入 raw/02-papers/ 全部 46 个 PDF 文件
- **变更**: 新增 10 篇 source 摘要（[[摘要-mysql-course]], [[摘要-alibaba-product-manual]], [[摘要-frontend-engineering]], [[摘要-microservice-governance]], [[摘要-cherry-studio-knowledge-base]], [[摘要-java-concurrency]], [[摘要-java-mycat]], [[摘要-java-performance-tuning]], [[摘要-spring-cloud-alibaba]], [[摘要-springboot3]]）; 新增实体 [[Mycat]], [[CherryStudio]]; 更新 [[MySQL]], [[SpringBoot]], [[jvm-tuning]], [[microservices]], [[frontend-backend-separation]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-22] lint | 知识库健康巡检与自动修复
- **变更**: 修复 28 处命名不一致断链（Claude Code→ClaudeCode 等 6 类）；修复 log.md 笔误（摘2要→摘要）；注册 30 个未同步文件到 index.md（4 Entities + 26 Concepts）；移动 [[message-queue]] 从 Entities 到 Concepts；移除 Entities 中重复的 [[AgenticSearch]]
- **冲突**: 无

## [2026-05-22] query | MySQL 存储引擎对比与底层架构
- **输出**: 引用 [[MySQL]], [[摘要-mysql-course]]; 知识库中无存储引擎的详细文本内容，基于通用知识回答

## [2026-05-25] ingest | 摄入 raw/01-articles/ 4篇技术文章
- **变更**: 新增 [[摘要-rabbitmq-idempotency]], [[摘要-springboot-startup-flow]], [[摘要-sharding-database-table]], [[摘要-singleton-pattern]]; 新增实体 [[ShardingSphere]]; 新增概念 [[sharding]], [[singleton-pattern]]; 更新 [[RabbitMQ]], [[idempotency]], [[SpringBoot]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-25] query | Kubernetes (K8s) 详细介绍
- **输出**: 知识库无 K8s 相关内容，基于通用知识回答；引用 [[Docker]], [[microservices]]

## [2026-05-25] ingest | 固化 Kubernetes 介绍为 synthesis
- **变更**: 新增 [[kubernetes-introduction]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-25] query | K8s 与 Docker 的依赖关系澄清
- **输出**: 纠正 K8s 不依赖 Docker，使用 CRI/containerd；更新 [[kubernetes-introduction]]

## [2026-05-25] query | 生成详细 K8s 教程与注意事项
- **输出**: 已保存至 [[kubernetes-detailed-guide]]; 引用 [[Docker]], [[microservices]], [[SpringBoot]], [[CI-CD]], [[Jenkins]], [[Nginx]]

## [2026-05-25] query | n8n 详细介绍与使用教程
- **输出**: 引用 [[摘要-使用n8n搭建Agent项目笔记]]; 即时回答未保存

## [2026-05-25] ingest | 固化 n8n 介绍为 synthesis
- **变更**: 新增 [[n8n-complete-guide]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-25] ingest | 摄入 Spring 设计模式详解文章
- **变更**: 新增 [[摘要-spring-design-patterns]]; 新增实体 [[BeanFactory]], [[ApplicationContext]], [[JdbcTemplate]], [[ApplicationEvent]], [[HandlerAdapter]], [[Resource]], [[Filter]], [[Interceptor]], [[BeanWrapper]], [[HttpRequestDecorator]], [[DefaultSingletonBeanRegistry]], [[DispatcherServlet]]; 新增概念 [[设计模式]], [[工厂模式]], [[代理模式]], [[模板方法模式]], [[观察者模式]], [[适配器模式]], [[策略模式]], [[责任链模式]], [[装饰器模式]]; 更新 [[Spring]], [[singleton-pattern]], [[index.md]]
- **冲突**: 无

## [2026-05-26] query | 查询 Claude Code 执行过程中纠正 AI 的方法
- **输出**: 即时对话纠正、/rewind 回滚、Git 版本管理、Auto Memory 反馈、CLAUDE.md 永久规则；引用 [[ClaudeCode]], [[摘要-60分钟全面掌握Claude-Code]], [[CLAUDEmd]]

## [2026-05-26] ingest | 摄入"AI 正在重新定义程序员"深度分析文章
- **变更**: 新增 [[摘要-vibe-engineering-era]]; 新增实体 [[AndrejKarpathy]], [[PeterSteinberger]], [[SimonWillison]], [[RomainHuet]], [[AaronFriel]], [[CSDN]], [[Greptile]]; 新增概念 [[VibeCoding]], [[VibeEngineering]], [[cognitive-offloading]], [[silicon-time]], [[ai-schizophrenia]]; 更新 [[OpenAI]], [[Anthropic]], [[BorisCherny]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-26] query | AI 时代程序员如何提升核心竞争力
- **输出**: 引用 [[摘要-vibe-engineering-era]], [[VibeEngineering]], [[VibeCoding]], [[cognitive-offloading]], [[AaronFriel]], [[RomainHuet]]; 已保存至 [[ai-programmer-survival-guide]]

## [2026-05-28] ingest | 摄入 PostgreSQL vs MySQL 技术对比文章
- **变更**: 新增 [[摘要-PostgreSQL-vs-MySQL]]; 新增实体 [[PostgreSQL]], [[TDSQL]], [[PolarDB]], [[GaussDB]], [[openHalo]], [[TimescaleDB]], [[Citus]], [[PgAdmin]]; 新增概念 [[MVCC]], [[WAL]], [[流复制]], [[逻辑复制]], [[Sequence]], [[JSONB]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-28] ingest | 摄入 Anthropic 工程师 Skills 经验分享文章
- **变更**: 新增 [[摘要-anthropic-engineer-skills]]; 新增实体 [[Thariq]]; 新增概念 [[渐进式披露]], [[Gotchas]], [[Hooks]]; 更新 [[Anthropic]], [[ClaudeCode]], [[Skill]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-05-29] lint | 知识库健康巡检与批量修复
- **变更**:
  - 修复 `[[单例模式]]` → `[[singleton-pattern]]` 链接映射（4 个文件）
  - 为 10 个孤儿页面补充关联链接（ai-schizophrenia, sharding, singleton-pattern, Greptile, 6 个 syntheses）
  - 新增 28 个实体页面：GitHub, Gitee, DockerDesktop, Ubuntu, CentOS, Tomcat, VMware, Windows, Hyper-V, WSL2, MyBatis, PageHelper, Lombok, Hikari, Druid, Jackson, FastJson, Hutool, SpringCloudGateway, Sentinel, Redisson, RedisTemplate, SpringDataRedis, Jedis, FreeMarker, CompletableFuture, JHipster, SpringTesting
  - 新增 6 个概念页面：IoC, CGLIB代理, JDK动态代理, duplicate-submit, code-review, api-compatibility
  - 清理 68 处死链：28 个创建页面解决，40 个去掉双链格式
  - 更新 [[index.md]] 注册所有新页面
- **冲突**: 无

## [2026-06-01] ingest | 摄入 ECC 使用教程
- **变更**: 新增 [[摘要-ECC使用教程]]; 新增实体 [[ECC]], [[OpenCode]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-02] ingest | 摄入 Claude Code 官方插件开源与 Codex 极致用法两篇文章
- **变更**: 新增 [[摘要-claude-code-plugins-official]], [[摘要-把Codex用到极致]]; 新增概念 [[durable-threads]], [[steering]], [[queuing]], [[automations]], [[goals]]; 更新 [[ClaudeCode]], [[Codex]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-02] ingest | 摄入字节面试官 RAG 解析文章
- **变更**: 新增 [[摘要-字节面试官什么是RAG为什么需要RAG]]; 新增概念 [[AgenticRAG]], [[GraphRAG]], [[ContextEngineering]]; 新增实体 [[Chroma]], [[LoRA]], [[Gemini]]; 更新 [[RAG]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-02] lint | 为 64 个孤儿来源页补充双向关联连接
- **变更**: 为 64 个 wiki/sources/ 页面的 `## 关联连接` 区域补充了指向已存在 entity/concept 的双链，每个页面至少 2-3 个关联连接；移除了引用不存在页面的死链
- **冲突**: 无

## [2026-06-05] ingest | 摄入 Java 开发栈 Skills 全面指南
- **变更**: 新增 [[摘要-java-stack-skills-guide]]; 新增实体 [[PatternsDev]], [[VercelLabs]]; 新增概念 [[multi-agent-collaboration]]; 更新 [[Skill]], [[ai-agent-skill]], [[index.md]]
- **冲突**: 无

## [2026-06-05] ingest | 摄入 Codex 高效工作流方法论文章
- **变更**: 新增 [[摘要-再见吧-codex]]; 更新 [[Codex]], [[AICoding]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-02] lint | 知识库健康巡检与批量修复
- **变更**:
  - 修复 9 个死链：大小写修正（[[Goals]]→[[goals]], [[Automations]]→[[automations]]）、前缀修正（[[docker安装及使用-windows环境]]→[[摘要-docker安装及使用-windows环境]]）、重定向（[[Kubernetes]]→[[kubernetes-introduction]]）、移除无效链接（[[QoderCLI]]、[[Java-Collections]]、[[Grep]] 改为有效引用）、创建缺失页面（[[Servlet]], [[RestClient]]）
  - 补建 3 个缺失文件：[[ECC]], [[OpenCode]], [[摘要-ECC使用教程]]
  - 清理残留测试文件：test.md
  - 为 64 个孤儿来源页补充双向关联连接
  - 更新 [[index.md]] 注册新页面
- **冲突**: 无

## [2026-06-08] query | 创建 Hermes Agent 完整教程
- **变更**: 新增 [[HermesAgent]], [[NousResearch]], [[hermes-agent-tutorial]]; 更新 [[index.md]]; 从 raw/09-archive 提取资料
- **冲突**: 无

## [2026-06-08] query | 补充 Windows 安全部署章节
- **变更**: 更新 [[hermes-agent-tutorial]] — 新增"Windows 安全部署方案"章节（WSL2+Docker 分层隔离架构、/mnt/c 控制、浏览器操作安全）
- **输出**: 即时回答未保存

## [2026-06-08] ingest | 摄入 AI Agent 工具使用技巧文章
- **变更**: 新增 [[摘要-AI-agent工具应该怎么使用]], [[PaiCLI]]; 更新 [[Codex]], [[AICoding]], [[CLAUDEmd]], [[index.md]]
- **冲突**: 无

## [2026-06-08] ingest | 摄入 Java AI 框架选型指南
- **变更**: 新增 [[摘要-java-ai框架选型指南-2026]]; 新增实体 [[SpringAI_Alibaba]], [[SolonAI]], [[JBoltAI]], [[AgentScope_Java]], [[DashScope]]; 新增概念 [[ReAct_Agent]], [[A2A]], [[Skill_Registry]]; 更新 [[SpringAI]], [[LangChain4j]], [[MCP]], [[AgentHarness]], [[ai-agent-skill]], [[Skill]]; 更新 [[index.md]]
- **冲突**: 标注冲突 [[SpringAI#知识冲突]]（Spring AI Alibaba 定位新旧说法差异，用户选择用新说法覆盖，已移除冲突标注）

## [2026-06-08] query | Spring Security + JWT + Redis 最佳实践

## [2026-06-09] query | 补充 Docker 命令参数知识
- **变更**: 更新 [[Docker]] — 新增 `docker logs -f` 和 `docker rm -f` 参数详解
- **输出**: 即时回答未保存

## [2026-06-09] query | 创建 Kafka 完整教程
- **变更**: 新增 [[kafka-complete-tutorial]]; 更新 [[Kafka]], [[index.md]]
- **输出**: 引用 [[Kafka]], [[message-queue]], [[摘要-bytedance-mq-design]], [[sequential-io]], [[isr]], [[Docker]]

## [2026-06-09] query | Kafka 创建主题方法
- **输出**: 引用 [[kafka-complete-tutorial]]

## [2026-06-09] ingest | 摄入 Docker 和 K8s 核心概念比喻式讲解
- **变更**: 新增 [[摘要-同事一个比喻，让我搞懂了Docker和k8s的核心概念]]; 新增概念 [[Pod]]; 更新 [[Docker]]（补充 Dockerfile/docker-compose/镜像容器关系）; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-09] ingest | 摄入 Ollama+DeepSeek 本地部署教程
- **变更**: 新增 [[摘要-Ollama+DeepSeek本地部署]]; 更新 [[Ollama]]（补充安装步骤/环境变量/CLI使用）; 更新 [[DeepSeek]]（补充 R1 模型系列）; 归档 [[摘要-elasticsearch-8.10-install]] 对应的原始文件
- **冲突**: 无

## [2026-06-09] ingest | 摄入全链路灰度发布8步实战教程
- **变更**: 新增 [[摘要-全链路灰度发布-8步实战教程]]; 新增实体 [[OpenFeign]], [[Prometheus]], [[Grafana]]; 新增概念 [[grayscale-release]], [[gray-tag-propagation]]; 更新 [[Nacos]], [[SpringCloudGateway]]; 更新 [[index.md]]
- **冲突**: 无
- **变更**: 新增 [[spring-security-jwt-redis-best-practice]]; 更新 [[index.md]]
- **输出**: 引用 [[SpringSecurity]], [[JWT]], [[jwt-stateless]], [[token-blacklist]], [[dual-token-mechanism]], [[摘要-springboot4-security7-vue3-best-practice]], [[摘要-token-redis-interview]], [[SpringBoot]], [[Redis]], [[frontend-backend-separation]]

## [2026-06-10] ingest | 整理 URule 规则引擎文章并补充知识网络
- **变更**: 增量更新 [[URule]]（补充注解机制、API 用法、Pro 版功能对比）; 增量更新 [[规则引擎]]（补充决策表对比、职级晋升实战案例）; 注册 [[摘要-Spring-Boot-URule-规则引擎]], [[URule]], [[规则引擎]] 到 [[index.md]]
- **冲突**: 无

## [2026-06-10] ingest | 摄入 MyBatis-Plus SqlSession 复用机制深度解析文章
- **变更**: 新增 [[摘要-spring-mybatis-plus-sqlsession-reuse]]; 增量更新 [[MyBatisPlus]]（补充缓存机制、SqlSession 复用、JPA 对比）; 增量更新 [[transaction-management]]（补充 SqlSession 与事务绑定）; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-11] query | 双 Token 安全设计分析
- **输出**: 已保存至 [[dual-token-security-analysis]]

## [2026-06-11] query | 生成双 Token 设计完整案例文档
- **变更**: 新增 [[dual-token-design-complete]]; 更新 [[index.md]]
- **输出**: 引用 [[dual-token-mechanism]], [[dual-token-security-analysis]], [[token-blacklist]], [[jwt-stateless]], [[JWT]], [[spring-security-jwt-redis-best-practice]]

## [2026-06-11] ingest | 摄入最强AI设计智能体Lovart入门教程
- **变更**: 新增 [[摘要-最强AI设计智能体Lovart入门教程]]; 新增实体 [[Lovart]]; 新增概念 [[AI设计智能体]], [[五要素法]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-11] ingest | 摄入小米 MiMo Code 发布与 Harness 架构解析文章
- **变更**: 新增 [[摘要-mimo-code发布]], [[MiMoCode]], [[Xiaomi]], [[max-mode]], [[dynamic-workflow]], [[checkpoint-rebuild]]; 增量更新 [[goals]], [[AgentHarness]], [[ContextManagement]], [[OpenCode]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入用Codex制作仙侠塔防游戏全流程文章
- **变更**: 新增 [[摘要-用Codex制作仙侠塔防游戏]], [[Godot4]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 Codex 必装 skill 推荐文章
- **变更**: 新增 [[摘要-codex必装skill推荐]], [[Web-access]], [[Agent-Reach]], [[HumanizerZh]], [[GitNexus]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 AI 中转站盈利与风险分析文章
- **变更**: 新增 [[摘要-AI中转站盈利与风险分析]], [[AI中转站]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入用 Codex 制作中国风文字冒险游戏全流程文章
- **变更**: 新增 [[摘要-用Codex制作中国风文字冒险游戏]], [[RenPy]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 OpenClaw 小龙虾教程汇总文章
- **变更**: 新增 [[摘要-OpenClaw小龙虾教程汇总]], [[OpenClaw]], [[WorkBuddy]], [[QoderWork]], [[QClaw]], [[ClawBot]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 GPT-image-2 儿童画风玩法文章
- **变更**: 新增 [[摘要-GPT-image-2儿童画风玩法]], [[GPT-image-2]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 GPT-image-2 服装设计玩法文章
- **变更**: 新增 [[摘要-GPT-image-2服装设计玩法]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 Hermes Agent 小白入门指南文章
- **变更**: 新增 [[摘要-HermesAgent小白入门指南]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 Obsidian 保姆级入门教程文章
- **变更**: 新增 [[摘要-Obsidian保姆级入门教程]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 Claude Skills 保姆级教程文章
- **变更**: 新增 [[摘要-ClaudeSkills保姆级教程]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 Claude Code 小白入门教程文章
- **变更**: 新增 [[摘要-ClaudeCode小白入门教程]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 Codex 保姆级入门教程文章
- **变更**: 新增 [[摘要-Codex保姆级入门教程]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 Docker 部署 OmnoBox 文章
- **变更**: 新增 [[摘要-Docker部署OmnoBox]], [[OmnoBox]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 批量摄入 raw/01-articles/ 全部 13 个文件
- **变更**: 新增 13 篇 source 摘要; 新增 13 个实体页面; 新增 1 个概念页面; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-23] ingest | 摄入 AgentScope Java 2.0 发布文章
- **变更**: 新增 [[摘要-AgentScopeJava2.0发布]]; 增量更新 [[AgentScope_Java]]; 新增概念 [[ReActAgent]], [[HarnessAgent]], [[Middleware]], [[分布式部署]], [[多租户隔离]], [[Workspace]], [[事件流]], [[子Agent编排]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-24] ingest | 摄入 OpenSpec 规范驱动 AI 编程框架文章
- **变更**: 新增 [[摘要-OpenSpec规范驱动AI编程框架]], [[OpenSpec]]; 增量更新 [[AICoding]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-24] ingest | 摄入 Claude Code 一键配置插件 claude-code-setup
- **变更**: 新增 [[摘要-claude-code-setup-plugin]], [[claude-code-setup]], [[claude-automation-recommender]], [[claude-plugins-official]]; 增量更新 [[ClaudeCode]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-24] ingest | 摄入 Claude Code 最佳实践开源仓库 claude-code-best-practice (57k+ Star)
- **变更**: 新增 [[摘要-claude-code-best-practice]], [[claude-code-best-practice]]; 新增概念 [[Command-Agent-Skill编排]], [[Research-Plan-Execute-Review-Ship]], [[跨模型工作流]]; 增量更新 [[ClaudeCode]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-26] ingest | 摄入 ECC + OpenCode 使用指南文章
- **变更**: 新增 [[摘要-ECC-OpenCode-使用指南]]; 新增概念 [[TDD]]; 增量更新 [[ECC]]（补充三种安装方式对比、核心工作流速查表）; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-26] ingest | 摄入 MyBatis Plus 12 个性能优化技巧文章
- **变更**: 新增 [[摘要-mybatis-plus-12-optimization-tips]]; 新增概念 [[ORM]], [[逻辑删除]], [[乐观锁]]; 增量更新 [[MyBatisPlus]]（补充最佳实践）; 更新 [[index.md]]
- **冲突**: 无

## [2026-06-29] ingest | 摄入 4 篇 raw/01-articles 技术资料
- **变更**:
  - 新增 sources: [[摘要-ai-agent-抓包协作]], [[摘要-Spring-Cloud-Gateway-War-Tomcat]], [[摘要-Claude-Code-Workflows-vs-MetaSKILL]], [[摘要-Spring-Boot-to-Solon-注解迁移]]
  - 增量更新 entities: [[SpringCloudGateway]]（补充 War 包部署外置 Tomcat 方案）, [[ClaudeCode]]（补充 Dynamic Workflows 章节）, [[OpenClaw]]（补充 MetaSKILL 编排引擎章节）, [[SolonAI]]（补充 Spring Boot → Solon 注解迁移章节）
  - 增量更新 concepts: [[dynamic-workflow]]（补充 Claude Code Workflows 实现与 MetaSKILL 对比）, [[meta-skill]]（补充 OpenClaw.NET MetaSKILL 声明式 DAG 编排）
  - 更新 [[index.md]]
- **冲突**: 无

## [2026-06-29] ingest | 摄入 4 篇 raw/01-articles 文章（Codex/FastAPI/国产模型/QR登录）
- **变更**:
  - 新增 sources: [[摘要-codex-vs-claude-code-对比]], [[摘要-fastapi-入门教程]], [[摘要-国产大模型实战横评]], [[摘要-二维码扫码登录原理]]
  - 新增 entities: [[FastAPI]], [[Pydantic]], [[Uvicorn]], [[Kimi]], [[MiniMax]], [[GLM]]
  - 新增 concepts: [[ASGI]], [[QR码登录]], [[Token认证机制]]
  - 增量更新 entities: [[ClaudeCode]]（补充与 Codex 2026-06 对比小节）, [[Codex]]（补充 Harness 架构与对比小节）, [[DeepSeek]]（补充 V4 Pro 2026-06 实战横评表现）
  - 更新 [[index.md]]
- **冲突**: 无
- **归档**: 4 篇原始文章移动到 raw/09-archive/

## [2026-06-29] ingest | 摄入抖音视频《Vibe Coding实战篇总结：开发全流程（上）》
- **变更**:
  - 新增 source [[摘要-vibe-coding-实战篇总结-上]]（抖音创作者敲代码的小虾米的 Vibe Coding 实战工作流上篇）
  - 新增 entity [[敲代码的小虾米]]（抖音 Vibe Coding 实战教学创作者）
  - 增量更新 concept [[VibeCoding]]（补充实战工作流四步法：立项/选技术栈/搭架构/写 Agent 宪法）
  - 更新 [[index.md]] 加入 2 个新条目（1 source + 1 entity）
- **冲突**: 无（[[VibeCoding]] 原页面仅含 Karpathy 定义和 Vibe Engineering 对比，实战工作流为互补视角）
## [2026-06-29] ingest | 摄入抖音视频《Vibe Coding实战篇总结：开发全流程（下）》
- **变更**:
  - 新增 source [[摘要-vibe-coding-实战篇总结-下]]（敲代码的小虾米的 Vibe Coding 实战工作流下篇：立真源/落文档/敲代码/阶段验收）
  - 增量更新 concept [[VibeCoding]]（补充执行方法论：拆真源文档、分阶段推进、逐阶段验收；合并上下篇为完整工作流）
  - 更新 [[index.md]] 加入 1 个新 source 条目
- **冲突**: 无（与上篇互补，合在一起构成完整开发全流程）

## [2026-07-01] ingest | 摄入《谁再说 try catch 必须放 for 循环外面，直接走人！》
- **变更**:
  - 新增 source [[摘要-try-catch-异常边界]]（胖虎 Java专栏，try catch 内外之争的本质）
  - 新增 concept [[异常边界]]（Exception Boundary：失败停在哪里 + 事务/性能/catch 纪律三坑）
  - 新增 entity [[胖虎]]（公众号作者，同时关联既有 [[摘要-jwt-双token续签设计]]）
  - 更新 [[index.md]] 加入 3 个新条目（1 source + 1 entity + 1 concept）
- **冲突**: 无（[[transaction-management]] 已有事务回滚/REQUIRES_NEW/自调用失效知识，本文从异常边界视角互补引用，未覆盖）

## [2026-07-01] ingest | 摄入《RocketMQ 已正式接入 AI ！》
- **变更**:
  - 新增 source [[摘要-rocketmq-接入ai]]（苏三说技术，RocketMQ 5.5.0 面向 AI 的升级）
  - 新增 concept [[LiteTopic]]（轻量主题：百万级/自动创建/TTL/断点续传，支撑 Multi-Agent 异步通信）
  - 新增 entity [[苏三]]（公众号作者，连接既有 6+ 篇 source 引用，消除孤岛）
  - 增量更新 entity [[RocketMQ]]（补充 RocketMQ for AI 章节：LiteTopic/异步通信/会话管理/智能调度/MCP+A2A 生态）
  - 更新 [[index.md]] 加入 3 个新条目（1 source + 1 entity + 1 concept）
- **冲突**: 无（[[RocketMQ]] 原页面为传统消息队列能力，AI 能力为新增章节互补）

## [2026-07-02] ingest | 摄入《测评国内多模态大模型，到底哪个更省事？》
- **变更**:
  - 新增 source [[摘要-多模态大模型横评-苏三]]（Step 3.7 Flash / MiniMax M3 / Qwen3.6-flash 在流程图与发票两个生产场景下的三维度横评）
  - 新增 concept [[多模态大模型]]（Multimodal LLM 定义 + 生产可用性三维评估：质量/速度/成本）
  - 增量更新 entity [[Step3Flash]]（补充多模态横评综合胜出的两场景实测数据）
  - 增量更新 entity [[MiniMax]]（补充 M3 多模态实测：质量达标但 Token 消耗与耗时偏高）
  - 增量更新 entity [[Qwen]]（补充 3.6-flash 多模态实测：稳定但速度和 Token 居中偏后，流程图少 1 步）
  - 增量更新 entity [[苏三]]（补充横评方法论与新收录 source/concept）
  - 更新 [[index.md]] 加入 2 个新条目（1 source + 1 concept）
- **冲突**: 无（既有 Step3Flash / MiniMax / Qwen 页面此前只覆盖 Coding Agent 或长上下文视角，多模态视角为互补新增）
- **归档**: raw/01-articles/测评国内多模态大模型，到底哪个更省事？.md → raw/09-archive/

## [2026-07-02] ingest | 摄入《干掉 if...else，推荐一个小而美的规则引擎》
- **变更**:
  - 新增 source [[摘要-easy-rules-规则引擎]]（苏三说技术，用规则对象干掉 if...else）
  - 新增 entity [[EasyRules]]（j-easy 轻量级 Java 规则引擎：四大抽象/四种定义方式/两种引擎/三种复合规则/优缺点/选型）
  - 新增 entity [[MartinFowler]]（规则引擎朴素定义提出者，Easy Rules 设计灵感来源）
  - 增量更新 concept [[规则引擎]]（把 EasyRules 从列表一句话扩展为双链实体条目，补充 Drools/Easy Rules/URule 三者选型路径与关联连接）
  - 增量更新 entity [[苏三]]（新增本文 source 与提炼实体，补充 sources frontmatter）
  - 更新 [[index.md]] 加入 3 个新条目（1 source + 2 entity）
- **冲突**: 无（[[规则引擎]] 原页面以 URule 可视化路线为主，Easy Rules 为代码/注解路线的互补新增）
- **归档**: raw/01-articles/干掉if...else，推荐一个小而美的规则引擎.md → raw/09-archive/

## [2026-07-06] ingest | 批量摄入 4 篇 raw/01-articles 技术资料
- **变更**:
  - 新增 sources: [[摘要-solon-chatmodel-java-llm]], [[摘要-ai-agent-day10-tool-pipeline]], [[摘要-loop-engineering-guide]], [[摘要-spring-ai-2-agent-tips]]
  - 新增 concepts: [[ChatSession]], [[DialectPattern]], [[ToolPipeline]], [[LoopEngineering]], [[AdvisorChain]]
  - 增量更新 entities: [[SolonAI]]（补充 ChatModel API、方言模式、ChatSession 三种实现、Providers 表）, [[SpringAI]]（补充 Spring AI 2.0 Agent 最佳实践：@Tool/AdvisorChain/ToolCallingAdvisor/流式/可观测性）, [[ClaudeCode]]（补充 Loop Engineering 引用）, [[Codex]]（补充 Loop Engineering 引用）
  - 增量更新 concepts: [[ChatClient]]（补充 Spring AI 2.0 @Tool/ToolCallingAdvisor/Advisor 链/记忆集成）, [[ChatMemory]]（补充 Spring AI 2.0 MessageChatMemoryAdvisor）, [[FunctionCalling]]（补充 Spring AI 2.0 @Tool 注解）, [[distributed-lock]]（补充 Agent 会话锁场景）, [[ReAct_Agent]]（补充 ToolPipeline 对比）
  - 更新 [[index.md]]
  - 归档 raw/01-articles/ 4 个源文件至 raw/09-archive/
- **冲突**: 无（所有内容为互补新增，未与现有知识冲突）

## [2026-07-03] ingest | 摄入 Claude Code 底层深扒文章与 Codex+Obsidian 自生长知识库教程
- **变更**:
  - 新增 sources: [[摘要-沉默王二-claude-code-底层深扒]], [[摘要-codex-obsidian-自生长知识库]]
  - 新增 entities: [[沉默王二]], [[Obsidian]], [[Xuan_酱]]
  - 新增 concept: [[自生长知识库]]
  - 增量更新 entity [[ClaudeCode]]（补充底层架构：Query Loop 异步生成器/StreamingToolExecutor 推测执行/自声明工具系统/7 级权限模式含 auto LLM 分类器/子 Agent 作为独立 Query Loop 实例/Hook 优先级覆盖）
  - 更新 [[index.md]]
- **冲突**: 无（ClaudeCode 权限模式新旧为用户视角与源码视角的互补，非冲突）

## [2026-07-14] ingest | 归档 Kaku 终端文章（已处理）
- **变更**: 源文件 `又一个神级终端诞生了！让 Claude Code和Codex 用得更爽！.md` 此前已完整编译到 [[Kaku]]（实体）和 [[摘要-kaku-ai-terminal]]（来源），但遗漏归档步骤，本次补齐
- **冲突**: 无
- **归档**: raw/01-articles/又一个神级终端诞生了！让 Claude Code和Codex 用得更爽！.md → raw/09-archive/；raw/_daily_digest.md → raw/09-archive/_daily_digest_2026-07-13.md

## [2026-07-08] query | 解析 IntelliJ IDEA 中 AI agents 选项的 Junie
- **输出**: 即时回答未保存（本地知识库无 Junie 条目，引用 JetBrains/junie GitHub 仓库与 IDEA 2026.1 官方文档）

## [2026-07-08] query | 追问 Junie 是否支持国产模型 API
- **输出**: 即时回答未保存（引用 JetBrains/junie registry-staging.json ACP 注册表与 README BYOK 说明）

## [2026-07-08] query | 查询 OpenCode 使用教程
- **输出**: 引用 [[OpenCode]]、[[ECC]]、[[摘要-ECC-OpenCode-使用指南]]；知识库主要为 ECC+OpenCode 配合教程，OpenCode 本体安装需补官方文档

## [2026-07-08] ingest | 整理 Junie 及国产模型配置指南
- **变更**: 新增 [[Junie]]、[[junie-国产模型配置指南]]；更新 [[index.md]]、[[IntelliJIDEA]]
- **冲突**: 无

## [2026-07-08] query | 查询 IDEA 的 AI Assistant 能做什么
- **输出**: 引用 [[IntelliJIDEA]]、[[Junie]]、[[junie-国产模型配置指南]]；即时回答未保存（待用户决定是否固化为 synthesis）

## [2026-07-08] query | 整理 IDEA AI Assistant 三次提问（能力/ACP/补全/免费方案）
- **输出**: 已固化为 synthesis [[idea-ai-assistant-guide]]；更新 [[index.md]] Syntheses 分类
- **冲突**: 无（代码补全部分为通用知识，已在页面中标注）

## [2026-07-08] query | IDEA 自带热更新报错 schema change not implemented
- **输出**: 即时回答未保存；知识库无 HotSwap 专门条目（现有"热更新"均指 K8s/OSGi），引用 [[IntelliJIDEA]]、[[JVM]]、[[HotSpot]] 作为关联实体；回答内容为通用知识（JVM 标准 HotSwap 仅支持方法体替换，schema change 需 DCEVM/JRebel/DevTools）

## [2026-07-09] ingest | 摄入 3 篇 AI 编程工作流与 Spring AI 文章
- **变更**: 新增来源 [[摘要-spec-superflow-融合工作流]]、[[摘要-spring-ai-2-对话记忆实战]]、[[摘要-spring-ai-2-vs-alibaba选型]]；新建实体 [[SpecSuperflow]]、[[FissionAI]]、[[MageByte-Zero]]、[[程序员追风]]；新建概念 [[execution-contract]]、[[seven-state-machine]]、[[delta-spec]]、[[review-gate]]、[[subagent-driven-development]]；增量更新 [[OpenSpec]]、[[Superpowers]]、[[SpringAI]]、[[SpringAI_Alibaba]]、[[苏三]]、[[ChatMemory]]；同步 [[index.md]]
- **冲突**: [[SpringAI]] 版本基线更新——旧记「Spring Boot 3.x+」，新文（2026-07-09）明确 Spring AI 2.0 GA 基于 Spring Boot 4.1 + Spring Framework 7.0，已据更权威的新来源纠正

## [2026-07-09] ingest | 补注册 + 归档 2 篇已处理文章与每日摘要
- **变更**:
  - 注册 source [[摘要-architecture-diagram-generator]] 和 [[摘要-claude-code-实战防搞炸]] 到 [[index.md]] Sources 分类（此前页面已存在但索引缺失）
  - 归档: raw/01-articles/面试官坏笑...md → raw/09-archive/
  - 归档: raw/01-articles/又一个神级画图 Skill 开源...md → raw/09-archive/
  - 归档: raw/_daily_digest.md → raw/09-archive/_daily_digest_2026-07-09.md
- **冲突**: 无

- **冲突**: 无

## [2026-07-10] query | AI Agent 运行出错后的纠正方法
- **输出**: 引用 [[steering]], [[摘要-claude-code-实战防搞炸]], [[摘要-6条Claude-Code实践经验与思考]], [[摘要-claude-code-best-practice-苏三视角]], [[摘要-AI-agent工具应该怎么使用]], [[摘要-codex-97percent-技巧]]；即时回答未保存（待用户确认是否固化为 synthesis）
- **结论**: 纠正手段分即时（Steering 增量纠偏）+ 流程（Plan 模式先行/Plan-Execute 分 Session）+ 自动（Hooks 拦截/测试）+ 回退（小步 Git commit + diff）+ 协作（多模型交叉验证）五层

## [2026-07-10] synthesis | 固化"AI Agent 运行出错纠正策略"为 synthesis 页面
- **变更**: 新增 [[agent-error-correction-strategies]]（五层纠正体系：即时/流程/隔离/自动/回退），更新 [[index.md]] Syntheses 分类
- **引用**: [[steering]], [[Hooks]], [[计划模式]], [[CLAUDEmd]], [[Worktree]], [[ContextManagement]], [[code-review]], [[auto-mode]], [[ClaudeCode]], [[Codex]]

- **冲突**: 无

## [2026-07-10] ingest | 摄入诗词大模型本地微调全方案文章
- **变更**:
  - 新增 source [[摘要-开源诗词数据集poetry_dataset]]（poetry_dataset 开源项目 + shi-ci.cn 配套站点的诗词大模型本地微调全方案）
  - 新增 entities: [[poetry_dataset]], [[shi-ci.cn]]
  - 增量更新 entities: [[Qwen]]（新增本地微调章节，支持 Qwen2.5 系列底座模型）、[[LoRA]]（新增 MLX + poetry_dataset 实战案例）
  - 更新 [[index.md]]（1 source + 2 entities）
- **冲突**: 无
- **归档**: raw/01-articles/2026-07-09-开源诗词数据集poetry_dataset｜Mac本地微调诗词大模型全方案，配套诗词检索站shi-ci.cn - Java码界探秘.md → raw/09-archive/

## [2026-07-21] ingest | 摄入 Spring Cloud Stream 整合 RocketMQ 完全指南
- **变更**: 新增 [[摘要-spring-cloud-stream-rocketmq]]; 新增实体 [[SpringCloudStream]], [[SpringCloudAlibaba]]; 新增概念 [[死信队列]]; 增量更新 [[RocketMQ]]（补充 Spring Cloud Stream 集成章节、版本兼容对照表、函数式编程模型）
- **冲突**: 无
- **归档**: raw/01-articles/Spring Cloud Stream 整合 RocketMQ 完全指南.md → raw/09-archive/；raw/_daily_digest.md → raw/09-archive/_daily_digest_2026-07-21.md

## [2026-07-09] lint | 修复 7 个问题（4 死链 + 3 孤儿）
- **变更**: 修复死链 4 个--[[Obsidian]] 去除示例文本 [[wikilink]] 双链模式；[[SpringAI_Alibaba]] 与 [[摘要-spring-ai-2-vs-alibaba选型]] 的 [[spring-ai-vs-langchain4j]] 前缀笔误纠正为 [[spring-ai-vs-langchain4j]]；[[idea-ai-assistant-guide]] 的 [[ACP]] 改为普通文本。修复孤儿 3 个--[[Transformer]] 补 [[Tesla]]（inline 双链）与 [[FigureAI]]（关联连接）；[[Junie]] 补 [[idea-ai-assistant-guide]] 引用。[[摘要-追番]] 作为个人记录保留原样。
- **冲突**: 无

## [2026-07-13] ingest | 批量摄入 7 篇 raw/01-articles 技术资料
- **变更**:
  - 新增 sources: [[摘要-shadcn-ui介绍]], [[摘要-LangChain与LangGraph对比]], [[摘要-SolonAI-ReActAgent智能客服]], [[摘要-ShadcnUI构建Java桌面应用]], [[摘要-RAG-KAG双引擎知识库系统]]
  - 新增 entities: [[shadcn_ui]], [[JxBrowser]], [[Neo4j]]
  - 新增 concepts: [[KAG]], [[HITL]]
  - 增量更新 entities: [[FastAPI]], [[LangChain]], [[LangGraph]], [[SolonAI]]
  - 更新 [[index.md]] 加入 10 个新条目（5 source + 3 entity + 2 concept）
- **冲突**: 无
- **归档**: raw/01-articles/ 5 个源文件至 raw/09-archive/（2 篇已有摘要的 FastAPI/LangChain 文章仅增量更新，未重复创建 source）
## [2026-07-14] ingest | Claude Code 最佳实践最新版 + spec-superflow 源码级详解
- **变更**: 新增 [[摘要-claude-code-best-practice-最新版]], [[摘要-spec-superflow-融合工作流-源码级详解]]; 新增 [[计划模式]], [[DP-3]] concepts; 更新 [[ClaudeCode]], [[SpecSuperflow]], [[eight-state-machine]] entities; 更新 [[index.md]]
- **冲突**: 无（spec-superflow 七状态机 vs 八状态机为版本演化，已标注在 eight-state-machine 页面）

## [2026-07-14] ingest | 摄入 Kaku AI 终端介绍文章
- **变更**:
  - 新增 source [[摘要-kaku-ai-terminal]]（沉默王二，Kaku AI 终端：Rust+WezTerm 定制，Claude Code+Codex 双面板对决）
  - 新增 entities: [[Kaku]], [[WezTerm]], [[Lazygit]], [[Yazi]]
  - 增量更新 entity [[沉默王二]]（补充 2026-07-14 推荐 Kaku 新来源）
  - 更新 [[index.md]] 加入 5 个新条目（1 source + 4 entity）
- **冲突**: 无
- **归档**: ⚠️ 待手动归档 — raw/01-articles/又一个神级终端诞生了！让 Claude Code和Codex 用得更爽！.md → raw/09-archive/（checkpoint writer 无文件移动权限）

## [2026-07-14] ingest | 摄入 SpringBoot 电子文件签字盖章系统文章
- **变更**:
  - 新增 source [[摘要-springboot-电子文件签字盖章系统]]（小哈学Java，SpringBoot+Thymeleaf 实现电子文件在线签字盖章系统）
  - 新增 entities: [[PageOffice]], [[MobOffice]], [[ZhuozhengSoft]]
  - 新增 concepts: [[在线文档处理]], [[电子签名]], [[数字签名]]
  - 更新 [[index.md]] 加入 7 个新条目（1 source + 3 entity + 3 concept）
- **冲突**: 无
- **归档**: raw/01-articles/SpringBoot 实现电子文件签字+合同系统！.md → raw/09-archive/

## [2026-07-15] ingest | 摄入 Trellis 实践、Trellis 手册与 Codex Java 落地文章
- **变更**: 新增 [[摘要-从-vibe-coding-到-spec-coding]]、[[摘要-codex-从原理到-java落地]]、[[摘要-trellis使用手册]]；新增 [[Trellis]]、[[项目级AI工作流]]；增量更新 [[Codex]]、[[苏三]]、[[AgentHarness]]、[[规范驱动开发]]、[[VibeCoding]]；更新 [[index.md]]。
- **冲突**: 无。Codex 文章中的具体模型、基准、效率、资源与成本数据已保留为来源作者观点，未作为未经核验的通用事实合并。
- **原始资料**: 遵循 raw 不可变契约，未移动、修改或删除任何 `raw/` 文件；`raw/_daily_digest.md` 仅记录“无新增文章”，未生成知识页。

## [2026-07-15] archive | 补归档 3 篇已编译源文件 + 每日摘要
- **变更**:
  - 归档 raw/01-articles/ 3 个源文件至 raw/09-archive/（补全 2026-07-15 ingest 遗漏的归档步骤）
  - 归档 raw/_daily_digest.md → raw/09-archive/_daily_digest_2026-07-14.md（无新增文章）
- **冲突**: 无

## [2026-07-16] ingest | 批量摄入 5 篇 raw/01-articles 技术资料
- **变更**:
  - 新增 sources: [[摘要-aliyun-llms-txt]], [[摘要-sso-single-sign-on]], [[摘要-mysql-primary-key-strategy]], [[摘要-loop-engineering-pitfalls]]
  - 新增 entities: [[AlibabaCloud]], [[阶跃星辰]]
  - 新增 concepts: [[llms-txt协议]], [[两级索引架构]], [[CAS协议]], [[SSO]], [[Session]], [[Cookie]], [[OAuth2]], [[聚簇索引]], [[页分裂]], [[B+树]], [[可观测性]]
  - 增量更新 concept [[LoopEngineering]]（补充生产环境五大坑：硬隔离/原样转发/停止规则/状态落地/目标可验证）
  - 更新 [[index.md]] 加入 15 个新条目（4 source + 2 entity + 11 concept）
- **冲突**: 无（[[Session]] 与既有 [[ChatSession]] 为不同概念：前者是 Web 会话管理，后者是 AI 对话记忆）
- **归档**: raw/01-articles/ 5 个源文件 + raw/_daily_digest.md → raw/09-archive/

## [2026-07-16] ingest | 摄入 marka.md Rust Markdown 编辑器文章
- **变更**:
  - 新增 source [[摘要-markamd-rust-markdown-ai]]（小锋，marka.md 专为 AI 设计的轻量 Markdown 编辑器）
  - 新增 entities: [[marka.md]], [[Tauri]], [[CodeMirror]], [[Shiki]]
  - 新增 concepts: [[ContextTray]], [[本地优先]], [[AI就绪上下文包]]
  - 增量更新 entities: [[Rust]]（补充 marka.md 应用案例）、[[小锋]]（补充新来源）、[[Mermaid]]（补充 marka.md 使用场景）、[[Obsidian]]（补充同类工具对比）
  - 增量更新 concept [[AICoding]]（补充 AI 就绪上下文包概念）
  - 更新 [[index.md]] 加入 8 个新条目（1 source + 4 entity + 3 concept）
- **冲突**: 无

## [2026-07-17] ingest | 摄入 CodeGraph MCP 网关部署与 Claude Code 状态栏工具 2 篇文章
- **变更**:
  - 新增 sources: [[摘要-codegraph-mcp-gateway]], [[摘要-claude-code-statusline]]
  - 新增 entities: [[CodeGraph]], [[ccstatusline]], [[claude-hud]]
  - 更新 [[index.md]] 加入 5 个新条目（2 source + 3 entity）
- **冲突**: 无

## [2026-07-20] ingest | 批量摄入 3 篇 raw/01-articles 技术资料
- **变更**:
  - 新增 sources: [[摘要-spring-why-abandon-feign]], [[摘要-rag-api-call]], [[摘要-ai-agent-cognitive-navigation]]
  - 新增 entities: [[FAISS]]
  - 新增 concepts: [[HttpExchange]], [[CognitiveNavigation]]
  - 增量更新 entities: [[苏三]]（补充 Spring Feign 来源）、[[OpenFeign]]（补充 @HttpExchange 对比章节）、[[DashScope]]（补充 API 兼容模式与 RAG 实践）、[[Qwen]]（补充三层模型选型）
  - 增量更新 concept: [[Agent]]（补充 CognitiveNavigation 运行时健康诊断引用）
  - 更新 [[index.md]] 加入 8 个新条目（3 source + 1 entity + 2 concept + 2 关联更新）
- **冲突**: 无

## [2026-07-20] ingest | 摄入 FastCode 代码库理解框架文章
- **变更**:
  - 新增 source [[摘要-fastcode-hkuds-codebase-understanding]]（港大 HKUDS 开源的代码库理解神器，Scouting-First 策略）
  - 新增 entities: [[FastCode]], [[HKUDS]]
  - 新增 concept: [[Scouting-First]]
  - 更新 [[index.md]] 加入 4 个新条目（1 source + 2 entity + 1 concept）
- **冲突**: 无

## [2026-07-20] ingest | 摄入画图 Skill 推荐文章（苏三）
- **变更**:
  - 增量更新 source [[摘要-architecture-diagram-generator]]（补充苏三来源，6.3k Star 数据，Claude Desktop 安装方式）
  - 增量更新 entities: [[ArchitectureDiagramGenerator]]（补充 6.3k Star、Claude Desktop 安装方式）、[[CocoonAI]]（补充新来源）
  - 新增 entity [[ProcessFlowDiagramGenerator]]（CocoonAI 流程图生成 Skill）
  - 更新 [[index.md]] 加入 1 个新 entity 条目
- **冲突**: 无

## [2026-07-20] ingest | 摄入 CodeGraph 深度解析文章（苏三）
- **变更**:
  - 新增 source [[摘要-codegraph-deep-dive]]（苏三全面介绍 CodeGraph：tree-sitter 构建代码知识图谱）
  - 新增 entity [[TreeSitter]]（高性能增量 AST 解析库）
  - 增量更新 entity [[CodeGraph]]（补充完整架构/性能数据/CLI 命令/MCP 工具/安装方式）
  - 更新 [[index.md]] 加入 3 个新条目（1 source + 2 entity）
- **冲突**: 无

## [2026-07-21] ingest | 摄入 Apache PDFBox 全面解析文章
- **变更**:
  - 新增 source [[摘要-apache-pdfbox]]（苏三说技术，Apache PDFBox 开源 Java PDF 处理库全解析）
  - 新增 entity [[Apache_PDFBox]]（Apache 基金会维护的 Java PDF 处理库）
  - 新增 concepts: [[PDFBox-双层架构]]（COS 层与 PD 层设计）、[[Apache-2.0协议]]（对商业友好的开源协议）
  - 增量更新 entity [[苏三]]（补充 PDFBox 来源与提炼的实体/概念）
  - 更新 [[index.md]] 加入 5 个新条目（1 source + 1 entity + 2 concept + 1 关联更新）
- **冲突**: 无
- **归档**: raw/01-articles/为什么越来越多人使用PDFBox？.md → raw/09-archive/

## [2026-07-22] ingest | 批量摄入 5 篇 raw/01-articles 技术资料
- **变更**:
  - 新增 sources: [[摘要-dataway-dataql]], [[摘要-minio-rustfs]], [[摘要-skywalking-install]], [[摘要-agent-engineering]], [[摘要-hermes-agent-complete-guide]]
  - 新增 entities: [[Dataway]], [[DataQL]], [[Hasor]], [[IT码徒]], [[RustFS]], [[AiStor]], [[SkyWalking]], [[OpenJDK]], [[Rivet]], [[Vellum]], [[OpenAIAgentsSDK]]
  - 新增 concepts: [[distributed-object-storage]], [[open-source-commercialization]], [[distributed-tracing]], [[augmented-llm]], [[prompt-chaining]], [[routing-workflow]], [[parallelization-workflow]], [[orchestrator-workers]], [[evaluator-optimizer]], [[autonomous-agent]], [[guardrails]], [[context-compression]], [[persistent-memory]], [[mixture-of-agents]], [[kanban-swarm]], [[gateway-messaging]], [[task-delegation]]
  - 增量更新 entities: [[MinIO]]（覆盖社区版已移除 Web 界面 + 商业化信息）、[[HermesAgent]]（大幅扩展：上下文文件/持久记忆/技能系统/Kanban 多 Agent 协作/MoA 等）、[[NousResearch]]（补充 Skills Hub 生态建设）
  - 更新 [[index.md]] 加入 33 个新条目（5 source + 11 entity + 17 concept）
- **冲突**: [[MinIO]] Web 控制台信息冲突（旧文称有控制台/2024 年后社区版已移除），用户选择用新知识覆盖
- **归档**: raw/01-articles/ 5 个源文件至 raw/09-archive/

## [2026-07-22] query | 手搓 Agent 完整指南
- **输出**: 引用 [[Agent]], [[ReAct_Agent]], [[构建你的第一个Tool-Agent-从零理解ReAct循环]], [[摘要-agent-tools-workflow区别]], [[LangGraph]], [[ToolPipeline]]; 已保存为 [[hand-craft-agent-guide]]
- **变更**: 新增 synthesis [[hand-craft-agent-guide]]；更新 [[index.md]] Syntheses 分类

## [2026-07-22] query | RocketMQ 重复消费问题
- **输出**: 引用 [[摘要-rabbitmq-idempotency]], [[idempotency]], [[摘要-spring-cloud-stream-rocketmq]], [[摘要-prevent-duplicate-order]]; 已保存为 [[重复消费解决方案]]
- **变更**: 新增 synthesis [[重复消费解决方案]]；更新 [[index.md]] Syntheses 分类

## [2026-07-23] ingest | 批量摄入 6 篇 raw/01-articles 技术资料
- **变更**:
  - 新增 sources: [[摘要-从winforms到vue-ds-ui-gui框架]], [[摘要-skywalking-docker-compose-install]], [[摘要-dyad-ai全栈构建器]], [[摘要-胖虎-skill教程]], [[摘要-jeandle-llvm-jit编译器]], [[摘要-分库分表六大痛点]]
  - 新增 entities: [[ds-ui]], [[Dyad]], [[Supabase]], [[LM_Studio]], [[Jeandle]], [[蚂蚁集团]], [[小哈]], [[Seata]]
  - 新增 concept: [[LLVM]]
  - 增量更新 entity [[SkyWalking]]（补充 Docker Compose 部署方式与健康检查配置）
  - 增量更新 entity [[胖虎]]（补充 Skill 教程新文章）
  - 增量更新 concept [[sharding]]（补充六大痛点详解：跨库 Join/分页排序/分布式事务/全局ID/数据迁移/聚合统计）
  - 增量更新 concept [[JIT编译]]（补充 Jeandle 基于 LLVM 的 JIT 编译器新发展）
  - 更新 [[index.md]] 加入 15 个新条目（6 source + 8 entity + 1 concept）
- **冲突**: 无
- **归档**: raw/01-articles/ 6 个源文件 + raw/_daily_digest.md → raw/09-archive/

## [2026-07-23] query | Loop/Prompt/Skill 区别与最佳实践
- **输出**: 引用 [[LoopEngineering]], [[Skill]], [[提示词工程]], [[ClaudeCode]], [[Codex]], [[ECC]], [[Superpowers]], [[摘要-loop-engineering-guide]], [[摘要-loop-engineering-pitfalls]], [[摘要-胖虎-skill教程]]; 已保存为 [[loop-prompt-skill-guide]]
- **变更**: 新增 synthesis [[loop-prompt-skill-guide]]；更新 [[index.md]] Syntheses 分类

## [2026-07-23] synthesis | 固化 Loop 最佳实践（Java 全栈版）
- **变更**: 新增 synthesis [[loop-best-practice-java-fullstack]]（16 章：三种循环机制对比/五大设计原则源自生产坑/STATE.md 六段规范/CLAUDE.md 配置/8 个场景模板含分诊与迁移/Java 测试金字塔分层/四种编排模式含 builder-checker 隔离/L1-L3 渐进信任/停止规则与中断恢复/Token 预算/12 坑对策/反模式/2 端到端实战案例）
- **关联**: 补充 [[LoopEngineering]] 五大坑的工程落地、[[ClaudeCode]] 权限与子Agent隔离、[[TDD]] 嵌套循环、[[计划模式]] 先对齐后执行
- **冲突**: 无（与现有 [[LoopEngineering]] 和 [[loop-prompt-skill-guide]] 互补，不冲突）

## [2026-07-22] ingest | 摄入 AgentScope 入门指南（苏三）
- **变更**: 
  - 新增 source [[摘要-AgentScope入门指南]]（苏三撰写的 AgentScope-Java 2.0 入门实战指南）
  - 增量更新 entity [[AgentScope_Java]]（新增入门开发要点：@Tool 注解系统/Hello World 三步骤/MCP 集成/子Agent 文件驱动/与 Spring AI Alibaba 定位对比）
  - 增量更新 entity [[苏三]]（补充 AgentScope 入门指南新来源）
  - 增量更新 concept [[HarnessAgent]]（补充工程能力一览表/MCP 自动集成/子Agent 两种定义方式）
  - 增量更新 concept [[ReActAgent]]（补充适用场景与实践建议）
  - 增量更新 concept [[MCP]]（补充 AgentScope 集成方式：tools.json/三种传输协议/常用 Server）
  - 增量更新 concept [[子Agent编排]]（补充两种定义方式/orchestrator+workers 模式/实战示例）
  - 增量更新 concept [[Workspace]]（补充新来源引用）
  - 更新 [[index.md]] 加入 1 个新 source 条目
- **冲突**: 无（所有内容为互补新增，未与现有知识冲突）

## [2026-07-24] ingest | 摄入程序汪肉鸽小游戏二期项目
- **变更**: 新增 [[摘要-程序汪-肉鸽小游戏二期]]; 新增 [[CocosCreator]], [[Netty]]; 新增 [[roguelike-game]], [[jsbridge]]; 增量更新 [[程序汪]]（新增代表项目与来源）
- **冲突**: 无
- **归档**: raw/01-articles/程序汪4万20天接的肉鸽类小游戏，二期项目.md → raw/09-archive/

## [2026-07-29] query | 解答 ECC 是什么、类似框架对比及使用方式
- **输出**: 引用 [[ECC]], [[ClaudeCode]], [[摘要-ECC-OpenCode-使用指南]], [[claude-code-增强框架对比]], [[Superpowers]], [[OpenSpec]], [[SpecKit]], [[规范驱动开发]], [[VibeCoding]]; 知识库已有完整合成页面 [[claude-code-增强框架对比]]，未另存 synthesis

## [2026-07-29] query | 棕地项目选型及 AI 遗忘原始决策的解决方法
- **输出**: 引用 [[OpenSpec]], [[claude-code-增强框架对比]], [[delta-spec]], [[规范驱动开发]], [[ContextManagement]], [[persistent-memory]]; 未另存 synthesis

## [2026-07-29] query | 棕地项目 OpenSpec 详细使用方案
- **输出**: 引用 [[OpenSpec]], [[delta-spec]], [[SpecSuperflow]], [[规范驱动开发]], [[摘要-OpenSpec规范驱动AI编程框架]], [[摘要-spec-superflow-融合工作流-源码级详解]], [[摘要-claude-code-best-practice-最新版]], [[ClaudeCode]], [[Superpowers]]; 已固化 synthesis [[openspec-brownfield-usage-guide]]

## [2026-07-29] query | OpenSpec init --tools 是否支持多工具
- **输出**: 引用 [[OpenSpec]]; 联网查证官方 CLI 文档确认 --tools 支持逗号分隔多工具/all/none，共 31 个工具 ID；增量更新 [[OpenSpec]] 安装与初始化章节

## [2026-07-30] ingest | Hutool Sftp.upload 不会自动创建目录踩坑
- **变更**: 增量更新 [[Hutool]]（新增「踩坑记录」章节，记录 Sftp.upload 与 Ftp.upload 差异及解决方式）
- **冲突**: 无

## [2026-07-30] ingest | 批量摄入 4 篇 raw/01-articles 文章
- **变更**:
  - 新增 sources: [[摘要-写好提示词的三大原则]], [[摘要-前端转全栈-36行规则]], [[摘要-Docker部署Keycloak]], [[摘要-HermesAgent-0基础教程]]
  - 新增 entities: [[舒克无良]], [[JeecgBoot]], [[Keycloak]], [[Let's Encrypt]], [[秋芝2046]]
  - 新增 concepts: [[SuperProgramming开发流程]], [[OIDC]], [[SAML]], [[辅助模型]]
  - 增量更新 [[提示词工程]]（补充三大原则：简洁/框架/迭代）
  - 增量更新 [[SSO]]（补充 OIDC/SAML/Keycloak 关联连接）
  - 增量更新 [[HermesAgent]]（补充秋芝2046零基础教程来源、辅助模型关联）
  - 更新 [[index.md]] 加入 13 个新条目（4 source + 5 entity + 4 concept）
- **冲突**: 无
- **归档**: raw/01-articles/ 4 个源文件至 raw/09-archive/

## [2026-08-03] lint | 修复全库健康检查问题
- **变更**: 修复 34 处正文死链，注册 2 个未同步索引页，新增 14 个缺失概念/实体页
  - 改写 11 处指向错名页面: [[CentralLibrary]]->[[SkillCentralLibrary]], [[SoftLinkDistribution]]->[[SkillSoftLink]], [[CAS]]->[[CAS协议]], [[知识库-skill-solutions]]->[[knowledge-base-skill-solutions]], [[构建你的第一个Tool-Agent-从零理解ReAct循环]]->[[摘要-构建你的第一个Tool-Agent-从零理解ReAct循环]], [[多Agent协作]]->[[multi-agent-collaboration]], [[multi-agent-orchestration]]->[[multi-agent-collaboration]], [[zero-code-api-configuration]]->[[Dataway]], [[dataql-query-language]]->[[DataQL]]
  - 改写 5 处 [[摘要-又一个神级终端诞生了让-codex-用得更爽]]->[[摘要-kaku-ai-terminal]]（AI终端/JetBrainsMono/Lazygit/WezTerm/Yazi）
  - 新增 concepts: [[UUID]], [[雪花算法]], [[Token估算]], [[重试机制]], [[数据隐私]], [[EventSourcing]], [[spec-merger]], [[wikilink]], [[SSHTunnel]], [[code-first-orchestration]], [[binary-installation]]
  - 新增 entities: [[Node.js]], [[JetBrains]], [[markdown-it]]
  - 注册 2 个未同步页面: [[摘要-推荐5个AI-Agent项目]], [[MattPocock]]
  - 更新 [[index.md]] 共 16 个新条目
- **结果**: 正文死链 34 -> 0，未同步索引 2 -> 0，孤儿页面 0
- **保留**: log.md 中 20 处历史死链按 append-only 原则保留

## [2026-08-03] query | 查询 Agent 工具生成视频方案
- **输出**: 引用 [[Codex]], [[ClaudeCode]], [[Sora]], [[Lovart]], [[摘要-codex必装skill推荐]], [[摘要-codex-97percent-技巧]], [[摘要-最强AI设计智能体Lovart入门教程]]; 即时回答未保存（已询问是否固化 synthesis）

## [2026-08-03] query | 解析 opencode 生成视频的实现路径
- **输出**: 引用 [[OpenCode]], [[HyperFrames]], [[Remotion]], [[Sora]], [[Lovart]], [[摘要-codex必装skill推荐]], [[摘要-codex-97percent-技巧]], [[摘要-最强AI设计智能体Lovart入门教程]], opencode 官方 docs（tools/skills/mcp）; 提出三种途径（Skill 扩展 / bash+Remotion / MCP 接入视频模型），即时回答未保存（待用户确认是否固化 synthesis）

## [2026-08-03] ingest | 固化 synthesis 页面 opencode 生成视频三种途径
- **变更**: 新增 [[opencode-video-generation-paths]]（三途径对比表 + 选型建议）; 更新 [[index.md]] Syntheses 分类; 更新 [[log.md]]

## [2026-08-03] query | 查询 Gemini 2.5 Flash 编码水平
- **输出**: 引用 [[Gemini]], [[摘要-step-3-7-flash-agent横评]], [[Step3Flash]]; 知识库无专门评测，已声明降级并补充网络检索（混合推理/可控 Thinking/LiveCodeBench 超上一代 Flash/Flash Lite 428 tokens/s）; 即时回答未保存（待用户确认是否固化 synthesis）

## [2026-08-03] query | Gradle 与 Maven 的区别及为何不用 Gradle
- **输出**: 引用 [[Maven]], [[摘要-maven]], [[摘要-maven-4-重构]], [[Jenkins]], [[Nexus]]; 知识库无 Gradle 专门条目，Gradle vs Maven 对比基于通用知识回答；即时回答未保存

## [2026-08-05] ingest | 摄入苏三《为什么越来越多人用Nacos？》
- **变更**: 新增 [[摘要-为什么越来越多人用Nacos]]; 新增实体 [[Eureka]]; 新增概念 [[Distro协议]], [[AI Registry]], [[长轮询]]; 增量更新 [[Nacos]]（AP/CP 双模、JRaft、Distro、长轮询、2.0 gRPC 性能、3.0 AI Registry、四中心对比、优缺点、实战接入）; 更新 [[index.md]]; 归档源文件至 raw/09-archive/
- **冲突**: 无（Nacos 原"遵循 AP 原则"描述已被"AP/CP 双模按场景切换"补充细化）

## [2026-08-05] query | 联网复核 Codex 桌面版第三方模型与插件支持现状
- **输出**: 引用 [[codex-desktop-多模型与插件支持现状]], [[Codex]]; 百度/Bing 联网核实用户五条说法：①cc-switch 桌面模型门控 ✅（issue #3922 + 多篇排障文）②API Key 模式插件入口灰色锁定 ✅（知乎问题 + Codex++ 解锁文档）③"不能用 GitHub 插件市场" ⚠️ 不准确（CLI marketplace add 可用，桌面版为配置/目录 bug）④Codex++ 展示模型列表更稳 ✅（CDP 注入机制 + 无需路由）⑤官方订阅基本无问题 ✅（但接不了国产模型）
- **待确认**: Codex++ 仓库名存疑（知识库记 BigPizzaV3/CodexPlusPlus，百度检索见 hkxiaoyao/CodexPlusPlus）；GitHub 本次不可达，issue 编号与 v3.16.5 修复细节未能逐条直连核实
- **输出**: 即时回答未保存（已存在 synthesis 页面，待用户确认是否并入新证据）

## [2026-08-05] query | GitHub 上 oh-my-* 与 kick-* 系列项目命名差异
- **输出**: 知识库无相关页面，降级为通用知识回答（oh-my-* = 全家桶增强配置框架，kick-* = 极简起步模板，如 oh-my-zsh vs kickstart.nvim）；即时回答未保存
- **冲突**: 无

## [2026-08-05] query | GitHub 上 oh-my-* 与 kick-* 系列项目命名差异（固化）
- **输出**: 已保存至 [[oh-my-vs-kick-开源项目命名差异]]（通用知识总结，含核心对比表与一句话记忆）；更新 [[index.md]] Syntheses 分类
- **冲突**: 无

## [2026-08-06] query | 生成 Codex 操作手册并保存
- **输出**: 新增 synthesis [[codex-operation-manual]]; 更新 [[index.md]]（1 synthesis）
- **冲突**: 无

## [2026-08-06] ingest | 归档已摄取源文件
- **变更**: 归档两个已完整摄取的源文件至 raw/09-archive/ — [[摘要-LangChain4j入门指南-苏三]]（源: LangChain4j 入门指南.md）、[[摘要-40分钟学会Codex零基础教程]]（源: 40分钟学会Codex零基础终级教程.md）
- **冲突**: 无
- **备注**: 两文件此前已分别于 2026-08-03、2026-05-19 完成知识摄取（sources/entity/concept 页面已创建，index.md 已注册），本次仅补完步骤6归档操作

## [2026-08-06] sync | 补充苏三对比文章摘要的组合拳实践
- **变更**: [[摘要-codex-vs-claude-code-对比]] 新增"最佳实践(组合拳)"区块,补充 Claude Code 复杂重构 + Codex 批量并行的互补用法,新增双链至 [[摘要-AI-agent工具应该怎么使用]],并标注异步串行接力特性
- **冲突**: 无
- **备注**: 该摘要页已于 2026-06-29 完成 ingest(index.md 已登记,Codex/ClaudeCode entity 已双链),本次为内容完善。另:sources frontmatter 路径仍为 raw/01-articles/,实际文件已归档至 raw/09-archive/,留待后续 lint 统一修正

## [2026-08-06] ingest | 摄入「为什么越来越多人使用 Flowable」工作流引擎文章
- **变更**: 新增 source [[摘要-为什么越来越多人使用Flowable]]; 新增 entities [[Flowable]], [[Activiti]], [[Camunda]], [[jBPM]]; 新增 concepts [[工作流引擎]], [[流程实例]], [[任务服务]], [[运行时服务]], [[嵌入式设计]], [[异步执行器]], [[BPMN 2.0]], [[CMMN]], [[DMN]]; 更新 [[index.md]]（1 source + 4 entities + 9 concepts）
- **冲突**: 无
- **归档**: raw/01-articles/为什么越来越多人使用 Flowable  ？.md → raw/09-archive/

## [2026-08-10] ingest | 摄入《微服务架构设计模式》第三章读书笔记（进程间通信）
- **变更**: 新增 source [[摘要-微服务架构-进程间通信]]; 新增 concepts [[进程间通信]], [[同步RPC]], [[异步消息]], [[服务发现]], [[事务性发件箱]]; 增量更新 [[idempotency]]（补消息幂等两方案）, [[api-compatibility]]（补语义化版本+API优先设计）, [[gRPC]]（补 REST vs gRPC 对比）, [[microservices]]（补通信选型原则）, [[message-queue]]（补三大难题与选型）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: raw/01-articles/2026-08-06-《微服务架构设计模式》第三章读书笔记：微服务架构中的进程间通信 - LY双土.md → raw/09-archive/

## [2026-08-10] ingest | 摄入 LangChain RAG 构建知识库（理论）
- **变更**: 新增 source [[摘要-langchain-rag构建知识库-理论]]; 新增 concepts [[DocumentLoader]], [[TextSplitter]], [[Embeddings]], [[VectorStore]], [[Retriever]]; 新增 entity [[MinerU]]; 增量更新 [[LangChain]]（补 RAG 组件集）, [[Chroma]]（补集成与 search 类型）, [[Ollama]]（补 OllamaEmbeddings）, [[DashScope]]（补 text-embedding 系列）, [[Qwen]]（补 Qwen3-Embedding）, [[RAG]]（补 LangChain 组件流程段）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: raw/01-articles/2026-08-07-LangChain — RAG 构建知识库（理论） - VipSoft.md → raw/09-archive/

## [2026-08-10] ingest | 摄入一线大厂的 Git 规范
- **变更**: 新增 source [[摘要-一线大厂Git规范]]; 新增 concepts [[GitFlow]], [[GitHubFlow]], [[TrunkBasedDevelopment]], [[ConventionalCommits]], [[语义化版本]], [[FeatureToggle]]; 新增 entities [[Commitlint]], [[Husky]]; 增量更新 [[Git]]（补分支模型/提交规范/审查门禁）; 增量更新 [[code-review]]（补分支保护/PR模板/审查清单）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: raw/01-articles/一线大厂的Git规范.md → raw/09-archive/

## [2026-08-10] ingest | 摄入《用好 Agent，先从这4招开始！》
- **变更**: 新增 source [[摘要-用好Agent四招]]; 新增 concept [[Agent四类任务]]; 新增 entity [[DuMate]]; 增量更新 [[秋芝2046]]（补来源与 DuMate 测评）, [[persistent-memory]]（关联 DuMate 长期记忆）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: raw/01-articles/用好Agent，先从这4招开始！【小白教程】.md → raw/09-archive/

## [2026-08-10] ingest | 摄入 OpenCode 架构演进剖析
- **变更**: 新增 source [[摘要-opencode-架构演进剖析]]; 新增 concept [[渐进式重构]], [[FeatureToggle]]（关联支撑）; 增量更新 [[OpenCode]]（补 2.0 插件 API/Skill/SDK、Desktop v1→v2 演进、MCP 深度集成、兼容迁移策略）; 更新 [[index.md]]
- **冲突**: 无
- **归档**: raw/01-articles/OpenCode架构演进剖析.md → raw/09-archive/

## [2026-08-11] ingest | 摄入「为什么Skill才是未来的资产」
- **变更**: 新增 source [[摘要-为什么Skill才是未来的资产]]（Agent/Skill/Prompt 三角色定位 + Skill 是未来资产论点）; 新增 concept [[四层架构]]; 增量更新 [[Agent]]（补充闭环执行系统与项目经理类比）、[[Skill]]（补充行业专家角色/四类注入/三角色对比表/未来资产结论）; 更新 [[index.md]]（1 source + 1 concept + 2 updates）
- **冲突**: 无（新内容补充代理关系，与既有 Skill 定义互补）
- **归档**: raw/01-articles/为什么Skill才是未来的资产.md -> raw/09-archive/

## [2026-08-11] ingest | 摄入 Coze 工作流学习双笔记 + NginxPulse 日志分析工具
- **变更**: 新增 sources [[摘要-coze-workflow-learning]], [[摘要-coze-workflow-day1]], [[摘要-nginxpulse]]; 新增 entity [[NginxPulse]]; 增量更新 [[Coze]]（补工作流能力/Text-to-Workflow/手动搭建经验/设计哲学）; 更新 [[index.md]]（3 sources + 1 entity）
- **冲突**: 无
- **归档**: raw/01-articles/coze-workflow-learning-notes.md, raw/01-articles/coze工作流学习-Day1笔记.md.md, raw/01-articles/终于找到一个好用的 Nginx 日志分析工具了.md → raw/09-archive/

## [2026-08-12] query | Java 开发 Skills 与 OpenSpec 配合使用查询
- **输出**: 引用 [[OpenSpec]]、[[java-dev]] 等多个 Skills，即时回答未保存

## [2026-08-12] synthesis | 固化 Java 开发 Skills 与 OpenSpec 配合使用指南
- **变更**: 新增 synthesis [[java-skills-openspec-integration]]（Java 开发 Skills 列表、OpenSpec 工作流、集成方式与应用场景）; 更新 [[index.md]] Syntheses 分类
- **引用**: [[OpenSpec]], [[java-dev]], [[java-spring-framework]], [[dr-jskill]], [[spring-boot-skill]], [[jspecify-skill]], [[规范驱动开发]], [[Superpowers]], [[SpecKit]]
- **冲突**: 无

## [2026-08-12] query | 解析 Agent 工具是否放弃 RAG
- **输出**: 引用 [[摘要-为什么Claude-Code不用RAG检索代码]], [[摘要-字节面试官什么是RAG为什么需要RAG]], [[摘要-agent-tools-workflow区别]], [[摘要-RAG-KAG双引擎知识库系统]], [[摘要-langchain-rag构建知识库-理论]], [[摘要-codegraph-deep-dive]], [[摘要-ai-agent-cognitive-navigation]], [[摘要-agent-engineering]], [[摘要-AI-agent工具应该怎么使用]]; 即时回答未保存

## [2026-08-18] ingest | 摄入《面试官：什么是冷备、热备，暖备？》
- **变更**: 新增 source [[摘要-冷备暖备热备]]（三备对比表+RTO/RPO+选型原则+记忆口诀）; 新增 concepts [[冷备暖备热备]]、[[RTO]]、[[RPO]]、[[高可用]]、[[脑裂]]; 增量更新 [[小哈]]（补来源与提炼概念）; 更新 [[index.md]]（1 source + 5 concepts）
- **冲突**: 无
- **归档**: raw/01-articles/面试官：什么是冷备、热备，暖备？.md → raw/09-archive/


## [2026-08-18] ingest | 引入 kkFileView 文件预览方案 + DeepSeek Harness 命令大全
- **变更**: 新增 sources [[摘要-为什么越来越多人用kkFileView]], [[摘要-deepseek-harness命令大全]]; 新增 entities [[kkFileView]], [[LibreOffice]]; 更新 entity [[DeepSeekHarness]]（追加命令速查表与参数顺序铁律）; 更新 [[index.md]]（2 sources + 2 entities）
- **冲突**: 无。DeepSeek Harness 命令大全与 [[DeepSeekHarness]] 实体中"官方 Entry modes（2026-08-18 核对）"完全一致，相互印证
- **归档**: raw/01-articles/2026-08-17 - 为什么越来越多人用 kkFileView？.md, raw/01-articles/2026-08-18 - DeepSeek Harness 命令大全.md -> raw/09-archive/

## [2026-08-18] query | 解答 Harness 概念、架构分类与适用场景
- **输出**: 引用 [[Harness]]、[[AgentHarness]]、[[DeepSeekHarness]]、[[HarnessAgent]]、[[BetterHarness]]、[[MiMoCode]]、[[max-mode]]、[[dynamic-workflow]]、[[loop-vs-harness]]

## [2026-08-18] ingest | 固化 Harness 架构综合页
- **变更**: 新增 [[harness-architecture-comparison]]；更新 [[index.md]] Syntheses 分类
- **冲突**: 无
## [2026-08-19] query | 安卓项目测试是否必须连接手机
- **输出**: 即时回答未保存（本地知识库无相关内容，使用通用知识回答）

## [2026-08-21] ingest | 引入 RenoPit 运行层 + LangGraph 会话记忆持久化
- **变更**: 新增 sources [[摘要-renopit-demo-healthcheck-docker]]、[[摘要-langgraph-postgresql-会话记忆持久化]]; 新增 entities [[RenoPit]]、[[fthux]]、[[lyshark]]、[[PostgresSaver]]、[[PostgresStore]]、[[pgvector]]、[[InMemoryStore]]、[[InMemorySaver]]、[[Celery]]、[[Vite]]、[[SSE]]; 新增 concepts [[Checkpointer]]、[[AgentMemory]]、[[DemoMode]]、[[HealthCheck]]; 更新 [[LangGraph]]（新增记忆持久化体系段落）、[[PostgreSQL]]（新增 AI Agent 记忆载体段落）; 更新 [[index.md]]（2 sources + 11 entities + 4 concepts）
- **冲突**: 无
- **归档**: raw/01-articles/2026-08-20-装闭 RenoPit 源码解析（14）：Demo模式、健康检查与Docker部署 - fthux.md, raw/01-articles/2026-08-20-LangGraph+PostgreSQL 会话记忆持久化存储 - lyshark.md -> raw/09-archive/

## [2026-08-21] query | 解析 OpenSpec 工作原理
- **输出**: 引用 [[OpenSpec]], [[delta-spec]], [[摘要-OpenSpec规范驱动AI编程框架]], [[摘要-superpowers-openspec-speckit对比]], [[摘要-spec-superflow-融合工作流]], [[摘要-spec-superflow-融合工作流-源码级详解]]

## [2026-08-21] query | 保存 OpenSpec 工作原理综合页
- **变更**: 新增 synthesis [[openspec-working-principle]]; 更新 [[index.md]]（新增 Syntheses 分类 + 1 条目）
- **冲突**: 无

## [2026-08-24] query | 大模型部署框架对比与企业/个人选型
- **输出**: 引用 [[Ollama]], [[LlamaCpp]], [[LM_Studio]], [[Dify]], [[Coze]], [[CherryStudio]], [[LlamaFactory]], [[Dyad]], [[本地Agent工作站]], [[摘要-Ollama+DeepSeek本地部署]], [[摘要-人类智力基线与2张显卡]]; 即时回答未保存

## [2026-08-24] query | 保存大模型部署框架对比综合页
- **变更**: 新增 synthesis [[大模型部署框架对比与选型]]; 更新 [[index.md]]（Syntheses +1）
- **冲突**: 无

## [2026-08-31] query | 解析 Spring AI 是否以 RAG 为最主要应用场景
- **输出**: 引用 [[摘要-spring-ai]]、[[摘要-spring-ai-2-agent-tips]]、[[摘要-spring-ai-2-vs-alibaba选型]]、[[摘要-字节面试官什么是RAG为什么需要RAG]]、[[摘要-推荐5个AI-Agent项目]]、[[摘要-为什么Claude-Code不用RAG检索代码]]、[[摘要-RAG-KAG双引擎知识库系统]]、[[摘要-动物医院的rag落地路径]]、[[摘要-劝退客户做知识库的案例]]、[[摘要-langchain-rag构建知识库-理论]]

## [2026-08-31] query | 固化 Spring AI 应用分布综合分析为 synthesis
- **变更**: 新增 [[synthesis-spring-ai-rag-vs-agent]]; 更新 [[index.md]] Syntheses 分类
- **冲突**: 无
## [2026-08-31] ingest | 批量摄入 8 篇 2026-08-29/30 文章
- **变更**: 新增 8 个 sources：[[摘要-DeepSeek-Harness任务管理方法]], [[摘要-留学生旅行Agent产品构思]], [[摘要-产品经理如何搭建CMS]], [[摘要-大厂补harness-agent从模型转向运行时]], [[摘要-AGENTS.md只该管边界]], [[摘要-HiPaw-MVP收敛复盘]], [[摘要-Anthropic-AI-Native-SDLC手册]], [[摘要-AI编码Agent从原理到可运行代码]]; 更新 [[index.md]]（Sources +8）
- **冲突**: 无。本次仅创建 sources 摘要页面，未创建/更新 entities 和 concepts 页面（相关实体如 [[DeepSeekHarness]]/[[Codex]]/[[ClaudeCode]]/[[Harness]]/[[VibeCoding]]/[[ContextEngineering]]/[[ReAct_Agent]] 已存在且内容详尽，新 sources 通过双链关联，未触发内容冲突）
- **归档**: 8 个源文件待移动至 raw/09-archive/
- **说明**: 8 篇文章主题集中在 Agent 工程化（Harness/AGENTS.md/SDLC）、AI 编码 Agent 原理、产品方法论（CMS/MVP/旅行 Agent），与现有知识库高度互补，未发现需要新建的实体/概念

## [2026-09-02] ingest | 摄入 ES 数据类型与 MySQL 映射关系文章
- **变更**: 新增 source [[摘要-es-data-types-mysql-mapping]]; 增量更新 [[Elasticsearch]]（+ES 数据类型五大类/text与keyword区别/scaled_float/dynamic mapping/关联连接）; 增量更新 [[MySQL]]（+Schema→Mapping/SQL→Query DSL 映射）; 新增 entities [[Flink]], [[Logstash]]; 新增 concepts [[text]], [[keyword]], [[scaled_float]], [[动态映射]], [[nested]], [[object]], [[Mapping]], [[Type]]; 更新 [[index.md]]（Sources +1 / Entities +2 / Concepts +8）
- **冲突**: 无
- **归档**: raw/01-articles/ES 支持哪些数据类型，和 MySQL 之间的映射关系是怎么样的？.md → raw/09-archive/


## [2026-09-03] query | 对比 Agent 使用的类 OpenSpec 规范驱动框架
- **输出**: 引用 [[摘要-superpowers-openspec-speckit对比]]、[[摘要-OpenSpec规范驱动AI编程框架]]、[[摘要-superpowers到底是什么]]、[[openspec-working-principle]]、[[optimal-framework-combination-heavy-project]]、[[摘要-gsd-core-ai工作流]]、[[摘要-trellis使用手册]]、[[摘要-spec-superflow-融合工作流]]、[[摘要-从-vibe-coding-到-spec-coding]]、[[摘要-loop-engineering-guide]] 及实体页 [[OpenSpec]]/[[Superpowers]]/[[SpecKit]]/[[GSDCore]]/[[Trellis]]/[[SpecSuperflow]]; 即时回答未保存（已询问用户是否固化为 synthesis）

## [2026-09-03] query | 解答 Matt Pocock 的 mattpocock/skills 是什么
- **输出**: 引用 [[MattPocock]], [[mattpocock-skills]], [[摘要-mattpocock-skills]], [[摘要-agent-skills-经济学-月增5万星]], [[GrillMe]], [[GSDCore]], [[SpecKit]], [[摘要-强模型时代删掉Superpowers该怎么选]]; 即时回答未保存

## [2026-09-03] query | 给出用 Matt Pocock Skills 在现有 Java 项目开发中型功能的完整流程
- **输出**: 引用 [[摘要-mattpocock-skills]], [[MattPocock]], [[optimal-framework-combination-heavy-project]], [[GrillMe]], [[TDD]], [[code-review]], [[流程税]], [[OpenSpec]]; 即时回答未保存

## [2026-09-03] query | 固化三次对话为 synthesis
- **变更**: 新增 [[agent-spec-framework-comparison-and-matt-skills-workflow]]; 更新 [[index.md]]（Syntheses +1）
- **冲突**: 无
- **内容**: 整合 ①类 OpenSpec 规范驱动框架对比 ②Matt Pocock mattpocock/skills 介绍 ③用 Matt Skills 在现有 Java 后端开发中型功能的 7 步流程

## [2026-09-03] query | 给出 OpenSpec + Matt Pocock Skills 完整执行流程（含安装）
- **输出**: 引用 [[openspec-brownfield-usage-guide]], [[openspec-codegraph-usage-guide]], [[optimal-framework-combination-heavy-project]], [[摘要-mattpocock-skills]], [[OpenSpec]], [[MattPocock]], [[TDD]], [[code-review]], [[SpecSuperflow]], [[delta-spec]]; 即时回答未保存

## [2026-09-03] query | 固化 OpenSpec + Matt Skills 配合执行流程对话
- **变更**: 新增 [[openspec-matt-skills-execution-workflow]]; 更新 [[index.md]]（Syntheses +1）; 增量更新 [[agent-spec-framework-comparison-and-matt-skills-workflow]]（+1 交叉双链）
- **冲突**: 无
- **内容**: 整合 ①OpenSpec "不管执行纪律" 的准确含义（执行 vs 执行纪律区别）②OpenSpec + Matt Skills 完整安装与配合执行流程 ③/opsx:apply 与 /tdd 三种配合方式 + 叫停机制 ④棕地补录 + 归档后变更流程

## [2026-09-03] query | 解答 Matt Skills 安装方式（项目级 vs 全局）
- **输出**: 引用 [[摘要-mattpocock-skills]] 及 raw 来源; 即时回答未保存

## [2026-09-03] lint | 补充 Matt Skills 安装方式细节到 synthesis
- **变更**: 增量更新 [[openspec-matt-skills-execution-workflow]]（安装章节补充两种方式对比 + 与 OpenSpec 安装模式区别 + 关键提醒 + 核心问题追加安装维度）
- **冲突**: 无
## [2026-09-05] query | Matt Pocock skills 全局安装方法查询
- **输出**: 引用 [[摘要-mattpocock-skills]], [[mattpocock-skills]]; 即时回答未保存
## [2026-09-05] query | Matt Pocock review 与 OpenCode review 区别对比
- **输出**: 引用 [[code-review]], [[ECC]], [[OpenCode]], [[摘要-mattpocock-skills]]; 即时回答未保存
## [2026-09-05] query | 使用 Matt Pocock Skills 开发功能的完整流程教程
- **输出**: 引用 [[agent-spec-framework-comparison-and-matt-skills-workflow]]、[[摘要-mattpocock-skills]]、[[GrillMe]]、[[TDD]]、[[code-review]]、[[MattPocock]]、[[流程税]]、[[DDD]]
## [2026-09-05] query | Matt Pocock Skills vs OpenSpec 规划能力对比
- **输出**: 引用 [[agent-spec-framework-comparison-and-matt-skills-workflow]]、[[openspec-working-principle]]、[[optimal-framework-combination-heavy-project]]、[[摘要-mattpocock-skills]]、[[摘要-superpowers-openspec-speckit对比]]、[[MattPocock]]、[[OpenSpec]]、[[流程税]]
## [2026-09-05] query | OpenSpec + Matt Pocock Skills 配合开发需求流程整理
- **输出**: 引用 [[openspec-matt-skills-execution-workflow]]、[[optimal-framework-combination-heavy-project]]、[[OpenSpec]]、[[MattPocock]]、[[TDD]]、[[code-review]]、[[GrillMe]]、[[diagnosing-bugs]]

## [2026-09-05] ingest | 摄入 Matt Pocock Skills 与 OpenSpec 配合开发完整教程
- **变更**: 新增 [[摘要-matt-openspec配合开发教程]]; 新增 Concepts: [[diagnosing-bugs]]; 更新 [[index.md]]（Sources +1 / Concepts +1）
- **冲突**: 无
- **归档**: 1 个源文件待移动至 raw/09-archive/
## [2026-09-05] ingest | 摄入 Matt Pocock Skills 与 OpenSpec 配合开发完整教程
- **变更**: 新增 [[摘要-matt-openspec配合开发教程]]; 新增 Concepts: [[diagnosing-bugs]]; 更新 [[index.md]]（Sources +1 / Concepts +1）
- **冲突**: 无
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-09-07] ingest | 摄入 3 篇文章：数字员工落地 / OpenRouter CEO 对谈 / GPT-6 Astra 技术栈
- **变更**:
  - 新增 Sources: 3 个摘要页面：[[摘要-数字员工落地第一步]]、[[摘要-对话OpenRouter-CEO-Harness取代超级App]]、[[摘要-GPT-6-Astra改变技术栈]]
  - 新增 Entities: 2 个：[[OpenSea]]、[[AlexAtallah]]
  - 新增 Concepts: 12 个：[[数字员工]]、[[交接单]]、[[AgentRuntime]]、[[TaskConsole]]、[[AIControlPlane]]、[[杰文斯悖论]]、[[模型路由]]、[[多模型并用]]、[[蒸馏]]、[[多层记忆]]、[[ToolSearch]]、[[任务级成本]]
  - 增量更新已存在页面: [[OpenRouter]]（+Alex Atallah CEO 对谈核心判断/OpenSea 经验迁移/收费模式/Stripe 收购传闻）、[[GPT-6]]（+技术栈影响章节：AgentRuntime/TaskConsole/AIControlPlane/ResponsesApi/ToolSearch/任务级成本）、[[OpenAI]]（+GPT-6 Astra 技术栈影响条目）、[[Anthropic]]（+Building effective agents 建议被引用）、[[Harness]]（+Harness vs App：Alex Atallah 视角）、[[HarnessEngineering]]（+Alex Atallah 视角）、[[AgentHarness]]（+Harness 不会消失）、[[ResponsesApi]]（+GPT-6 Astra 时代关键变化）、[[ChatCompletionsAPI]]（+GPT-6 Astra 不再支持）、[[RAG]]（+百万上下文不结束 RAG）、[[Skills]]（+GPT-6 Astra 时代 Skills）、[[MCP]]（+GPT-6 Astra 时代远程 MCP）
  - 更新 [[index.md]]: Sources +3 / Entities +2 / Concepts +12
- **冲突**: 无
- **归档**: 3 个源文件已移动至 raw/09-archive/

## [2026-09-09] ingest | 摄入 5 篇文章：小米 MiMo Desktop 邀测 / HarmonyOS 7.0 十大升级（一）/ Codex 重置真正原因 / FastThreadLocal / 日志分析命令组合拳
- **变更**:
  - 新增 Sources: 5 个摘要页面：[[摘要-小米mimo-desktop邀测]]、[[摘要-harmonyos-7十大升级一]]、[[摘要-codex重置的真正原因]]、[[摘要-fastthreadlocal为啥快]]、[[摘要-日志分析命令组合拳]]
  - 新增 Entities: 15 个：[[MiMoDesktop]]、[[MiMo-X]]、[[HarmonyOS]]、[[Tibo]]、[[ArkUI]]、[[ArkWeb]]、[[VCard]]、[[FastThreadLocal]]、[[InternalThreadLocalMap]]、[[FastThreadLocalThread]]、[[PoolThreadLocalCache]]、[[ThreadLocal]]、[[tail]]、[[less]]、[[Figma]]
  - 新增 Concepts: 12 个：[[Smart调度]]、[[桌面Agent]]、[[局部编辑]]、[[上下文缓存]]、[[事件营销]]、[[个人IP]]、[[竞品迁移窗口]]、[[模拟点击检测]]、[[Exif元数据]]、[[线性探测]]、[[内存池化]]、[[日志分析]]
  - 增量更新已存在页面: [[Claude]]（+2026-06 至 08 封号风波与地区识别争议章节）、[[Codex]]、[[OpenAI]]、[[Xiaomi]]、[[Netty]]
  - 更新 [[index.md]]: Sources +5 / Entities +15 / Concepts +12
- **冲突**: 无
- **归档**: 5 个源文件已移动至 raw/09-archive/

## [2026-09-14] ingest | 批量摄入 29 篇文章（09-09 至 09-13）
- **变更**:
  - 新增 Sources: 29 个摘要页面（09-09 批次 6 个、09-10 批次 2 个、09-11 批次 7 个、09-12 批次 6 个、09-13 批次 8 个）
  - 新增 Entities: 4 个：[[Filebeat]]、[[AgentMemory]]、[[GavinBaker]]、[[HashMap]]
  - 新增 Concepts: 10 个：[[向量检索引擎]]、[[ELK日志系统]]、[[短剧广告变现]]、[[AI客服]]、[[AI文案工具]]、[[批量数据插入]]、[[上下文数据库]]、[[输入法入口]]、[[产品经理行业差异]]、[[PromptSkill做减法]]
  - 跳过 1 个：`2026-09-11 - 使用 Shadcn UI 构建 Java 桌面应用.md`（已存在 [[摘要-ShadcnUI构建Java桌面应用]]）
  - 更新 [[index.md]]: Sources +29 / Entities +4 / Concepts +10
- **冲突**: 无
- **归档**: 29 个源文件待移动至 raw/09-archive/

## [2026-09-14] query | TDD 在无测试基础设施项目/纯声明式 UI 改动场景下如何处理测试 seam
- **输出**: 即时回答未保存
- **内容**: 回答 TDD skill 要求先确认测试 seam 但项目无前端测试框架且改动是 Vue 模板 v-if/:disabled 表达式条件调整时的处理策略——TDD skill 原文明确 seam 是公共接口边界，纯声明式 UI 代码无独立可测 seam，应跳过 TDD 改用人工验证+code-review
- **引用**: [[TDD]]、[[mattpocock-skills]]、[[openspec-matt-skills-execution-workflow]]、[[agent-spec-framework-comparison-and-matt-skills-workflow]]、[[openspec-matt-lightweight-setup-faq]]


## [2026-09-14] ingest | 整理 Matt Skills 边界判断实操经验
- **变更**: 新增 [[matt-skills-boundary-judgment]]; 更新 [[index.md]]（Syntheses +1）
- **内容**: 整理三个实操问题为一个 synthesis——(1) TDD 无 seam 场景（纯声明式 UI/无测试基础设施）应跳过 TDD 改用人工验证+code-review，附进阶方案：抽纯函数造 seam; (2) /implement 是编排层按规格执行不强制测试，/tdd 是纪律层强制 red-green，/implement 可内联 /tdd 纪律; (3) /implement 隐含前置规格对齐，直接让 AI 干活跳过对齐承担'对不齐'风险，简单活差别不大中型功能必须先对齐
- **冲突**: 无


## [2026-09-15] lint | 死链修复：页面重命名 + 链接改写 + 新建 104 页
- **变更**: 重命名 ES 相关 6 页消除命名冲突（keyword/nested/object/text/Type/Mapping -> ESKeyword, ESMapping, ESNested, ESObject, ESText, ESType）；全局改写 [[倒排索引]]、[[Claude Code]]、[[AgentSkill]]、[[多Agent]]、[[智谱AI]]、[[优雅关闭]]、[[--force-with-lease]] 七组旧链接；新建 104 个高频缺失概念页/实体页
- **内容**: 死链按引用次数≥2 的组新建页面（沙箱、Paxos、Raft、Marketplace、DPO 等），链接目标校验后写入，3 处无效链接改为有效目标或补建 OpaqueRecurrence
- **清理**: 删除 index.md 中 [[--force-with-lease]] 的错误登记行
- **冲突**: 无


## [2026-09-15] lint | 收尾：新建 AI产品、消除孤儿、补登记索引
- **变更**: 新增 [[AI产品]]（10 页引用的死链组）；删除重复页 AIProduct.md 并将其唯一引用改链；为 [[人人都是产品经理]] 补入链消除孤儿；index.md 补登记 31 页（含 ES 重命名的 6 页）
- **结果**: 排除 log.md 后死链引用≥2 的组为 0；孤儿页 0；index.md 未登记页 0
- **冲突**: 无


## [2026-09-15] lint | 统一 AIProduct / AI产品 命名
- **变更**: 删除 concepts\AIProduct.md 后，把 13 处 AIProduct 死链统一改链到 AI产品，含 index.md 登记行
- **冲突**: 无


## [2026-09-17] query | 生成 Java + Vue + SpringBoot 抽签系统技术方案
- **输出**: 已保存至 [[synthesis-springboot-vue-drawlottery-system]]

## [2026-09-18] ingest | 摄入滴滴二面 ES 数据一致性文章
- **变更**: 新增 [[摘要-滴滴二面-es数据一致性]]; 增量更新 [[Canal]]（+1 source + 版本号防乱序章节 + Debezium 对比 + 2 双链）, [[Elasticsearch]]（+1 source + 外部版本控制章节 + 2 双链）; 更新 [[index.md]]（Sources +1）
- **冲突**: 无（与已有 [[摘要-es-事务支持面试题]] 互补：前者聚焦 ES 事务支持，本文聚焦数据一致性方案演进与生产实践细节）
- **归档**: 1 个源文件待移动至 raw/09-archive/

## [2026-09-28] ingest | 批量摄入 42 篇文章（6 批并行 + 1 篇单独处理）
- **变更**: 新增 Sources 42（含 [[摘要-分库分表vs-newsql对比]]、[[摘要-tidb-newsql入门]]、[[摘要-meta-muse-个人ai助理体验]]、[[摘要-claude-code-skill-7大反模式]]、[[摘要-倦怠社会]]、[[摘要-面试官select-poll-epoll]] 等）；新增 Entities 37（含 [[TiDB]]、[[MetaMuse]]、[[AutoGen]]、[[Vigloo]]、[[韩炳哲]] 等）；新增 Concepts 42（含 [[newsql]]、[[htap]]、[[任务闭环]]、[[功绩社会]]、[[世界模型]]、[[IO多路复用]] 等）；增量更新既有页 50+（含 [[WorkBuddy]]、[[ClaudeCode]]、[[Jev]]、[[Nacos]]、[[OpenClawNET]]、[[小哈]] 等）；更新 [[index.md]]（新增 121 条注册）
- **冲突**: 无（1 篇《SpringBoot 电子文件签字+合同系统》与既有 [[摘要-springboot-电子文件签字盖章系统]] 重复，跳过建页）
- **归档**: 43 个源文件已移动至 raw/09-archive/

## [2026-10-08] ingest | 批量处理 71 篇新文章（09-29 至 10-07）
- **变更**: 新增 Sources 71（[[摘要-豆包Spell对标Muse]]、[[摘要-openai-devday-2026-gpt61sol-dots]]、[[摘要-workbuddy-vs-豆包工作-10维对比]] 等）；新增 Entities 39（[[Manus]]、[[Gemini4Argon]]、[[Dots]]、[[Spell]]、[[小豆]]、[[ClawGod]] 等）；新增 Concepts 46（[[默认委托权]]、[[意图路由]]、[[留存即分发]]、[[BitterLesson]]、[[多级缓存]] 等）；增量更新既有页面 100+；更新 [[index.md]]（新增 156 条登记）
- **冲突**: 6 处，均已在对应页面建立 `## 知识冲突` 区块并列保留：[[Manus]]（与 Meta 关系两说）、[[Gemini4Argon]]（100万 token 是输出还是上下文）、[[SpringAI_Alibaba]]（分层归属两说）、[[小豆]]（主导团队两说）、[[HandyBot]]（媒体盘点 vs 官方否认）、[[LightVela]]（上线时间线两说），待后续来源裁决
- **归档**: 71 个源文件已移动到 raw/09-archive/

## [2026-10-08] ingest | 补处理第 72 篇 OpenMuse 文章
- **变更**: 新增 [[摘要-openmuse-agent工位与浏览器接管]], [[OpenMuse]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-10-08] lint | 冲突裁决：6 处统一标记为待查（方案 C）
- **变更**: [[Manus]]、[[Gemini4Argon]]、[[SpringAI_Alibaba]]、[[小豆]]、[[HandyBot]]、[[LightVela]] 的 ## 知识冲突 区块均追加 **状态：⏳ 待查**，两种说法并列保留，待后续来源裁决

## [2026-10-08] lint | 修复了 50 个索引问题
- **变更**: 49 个未同步页面补登记至 [[index.md]]（Sources 16 / Entities 12 / Concepts 19 / Syntheses 1）；修正 [[synthesis-springboot-vue-drawlottery-system]] 错名（实际文件为 syntheses/springboot-vue-drawlottery-system.md，log.md 历史记录按 append-only 保留原样）

## [2026-10-08] lint | 修复了 699 个问题
- **索引修复 50**: 1 个注册指向缺失文件 + 49 个文件未注册（含 2026-09-01 lint 遗留），已全部同步至 [[index]]
- **死链修复 550**: 82 个高频目标（引用≥2）补建 80 个存根页并登记索引；15 处改指正确页面；348 个低频死链降级为纯文本
- **孤儿修复 99/100**: 批量补建双向链接；仅剩 [[摘要-追番]] 保留为孤儿（个人追番记录，与全库无语义关联，强行连接会污染语义）
- **误伤修复 2**: 升级版扫描误将 [[concepts/Hooks]] 代码块内 bash 语法当作死链降级，已从 git 恢复原文；扫描脚本已改为跳过代码块
- **冲突**: 无新增（6 处 ingest 冲突已按并列保留方案标注 **状态：⏳ 待查**）
- **最终状态**: 死链 0 / 注册缺失 0 / 未注册 0 / 孤儿 1（保留）/ 冲突页 12

## [2026-10-09] ingest | 批量摄取 11 篇 01-articles 文章
- **变更**: 新增 11 个来源页（[[摘要-sql八种性能陷阱写法]], [[摘要-openmuse-轻量muse复刻]], [[摘要-opencodereview-workbuddy代码体检]], [[摘要-走心差异化战略]], [[摘要-dsh-合成大鲸鱼插件]], [[摘要-agent信任与决策权100条]], [[摘要-personal-agent-技术内核与医疗落地]], [[摘要-ai转型一号位产品负责人]], [[摘要-token焦虑与agent入口分化]], [[摘要-zxing条码库]], [[摘要-podroid-安卓容器指南]]）；新增实体 [[ZXing]], [[PoDroid]], [[GeminiSpark]], [[DAXCopilot]], [[ClaudeCowork]]；新增概念 [[走心差异化战略]], [[AI原生组织转型]]
- **合并**: 增量更新 [[OpenMuse]], [[OpenCodeReview]], [[WorkBuddy]], [[DeepSeekHarness]], [[Instinct]], [[FDE]], [[personal-ai-agent]], [[Dots]]；同步 [[index.md]]
- **冲突**: 1 处待查——[[Instinct]] 融资轮次说法（前文"C 轮 10 亿" vs 新文"B 轮 2.5 亿 / 再融 10 亿"），已并列标注待核
- **归档**: 11 个源文件移动至 raw/09-archive/

## [2026-10-09] query | 联网核实 [[Instinct]] 融资轮次冲突
- **核实**: 一手来源 Instinct 官方 Business Wire 新闻稿（2026-09-28）+ WSJ/Reuters/TechCrunch——2026-08-26 Series B 2.5 亿美元（估值 25 亿，Index+Benchmark 领投）；2026-09-28 Series C 10 亿美元（估值 100 亿，Sequoia/Benchmark/Coatue）
- **结论**: 非真实冲突，两文分别描述 B、C 两轮，均正确
- **变更**: [[Instinct]] 新增"知识冲突（已解决）"区块统一为 B→C 时间线，移除待查标注；同步本日志

## [2026-10-09] ingest | 摄取 4 篇 01-articles 文章（WorkBuddy文件浏览器/医疗大模型落地/OpenAI math/工具选型）
- **变更**: 新增 4 个来源页（[[摘要-workbuddy文件浏览器]], [[摘要-医疗大模型院内落地四重障碍]], [[摘要-openai-math仓库722手稿]], [[摘要-2026年AI工具选型12款]]）；新增实体 [[讯飞医疗]], [[京东健康]], [[商汤医疗]]；新增概念 [[Agent文件入口反转]], [[医疗大模型落地四重障碍]], [[AI数学证明]], [[AI工具选型方法论]]
- **合并**: 增量更新 [[WorkBuddy]]（独立文件浏览器/人机双写/顺手入库）、[[OpenAI]]（math 仓库 722 手稿事件）；同步 [[index.md]]
- **冲突**: 无
- **归档**: 4 个源文件已移动到 raw/09-archive/

## [2026-10-09] query | 检索全网显示 IP 归属地相关文章
- **输出**: 即时回答未保存——wiki 中无「全网显示 IP 归属地」（评论区显示 IP 属地政策/功能）相关文章；仅有 [[NginxPulse]]、[[摘要-nginxpulse]] 涉及日志分析场景的 IP 归属地查询技术（ip2region/ip-api 三级策略），与提问话题不同

## [2026-10-10] ingest | 摄取 3 篇 01-articles 文章（ip2region 离线库/Claude Code 四步差距/Java 转 Python）
- **变更**: 新增 3 个来源页（[[摘要-ip2region离线ip库]], [[摘要-claude-code四步差距]], [[摘要-java转python决策]]）；新增实体 [[ip2region]]；新增概念 [[Java与Python分工]]；同步 [[index.md]]
- **合并**: 增量更新 [[ClaudeCode]]（四件套工程化与判断权边界小节）、[[CLAUDEmd]]（禁止事项优先原则小节）、[[苏三]]（Java转Python来源）、[[NginxPulse]]（ip2region 双链）
- **冲突**: 无
- **归档**: 3 个源文件已移动到 raw/09-archive/

## [2026-10-14] ingest | 摄入 REA 保姆级教程：DeepSeek Harness 实操（沉默王二）
- **变更**: 新增 Sources (1): [[摘要-rea保姆级教程-deepseek-harness实操]]; 新增 Entities (1): [[REA]]; 新增 Concepts (1): [[逆向工程]]; 增量合并既有页 (3): [[DeepSeekHarness]]（+MCP 接入方式：cordis.patch.yml YAML 补丁 vs mcpServers JSON 差异、+DSH 跑通 REA 恐龙游戏逆向实战）, [[MCP协议]]（+不同 Harness 的 MCP 配置格式差异与 REA 170 工具规模案例）, [[沉默王二]]（+REA 教程来源）; 更新 [[index.md]]（Sources +1 / Entities +1 / Concepts +1 / 更新 3 页）
- **冲突**: 无 — REA 为全新实体，DeepSeekHarness 的 MCP 接入（cordis.patch.yml）与既有 [[Cordis]] 页记录的补丁分层机制互相印证（用户 patch 层即 ~/.dsh/cordis.patch.yml），未产生矛盾
- **归档**: 1 个源文件（REA 保姆级教程：DeepSeek Harness 实操.md）已移动至 raw/09-archive/

## [2026-10-15] ingest | 摄取 6 篇 01-articles 文章（支付系统设计/Agent权限模式/Rena览财/豆包工作多Agent/WorkBuddy浏览器操控/Superpowers核心Skill）
- **变更**: 新增 Sources (6): [[摘要-支付系统流程拆解与结构设计]], [[摘要-agent-permission-mode深度解析]], [[摘要-腾讯rena览财个人投研agent]], [[摘要-豆包工作多agent并行实测]], [[摘要-workbuddy浏览器操控能力]], [[摘要-superpowers五大核心skill拆解]]; 新增 Entities (1): [[Rena览财]]; 新增 Concepts (2): [[权限模式]], [[支付系统设计]]; 更新 [[index.md]]（Sources +6 / Entities +1 / Concepts +1 / 更新 8 页）
- **合并**: 增量更新 [[ClaudeCode]]（用户视角六模式、auto 分类器内部机制、deny/ask/allow 规则体系）、[[auto-mode]]（Sonnet 5 分类器、剔除工具结果与自身输出、0.4% 误拦/17% 越权放行、3/20 次降级）、[[Superpowers]]（五大核心 Skill 源码级拆解：HARD-GATE 9 步/四阶段调试/2-5 分钟粒度/subagent vs executing/分支收尾）、[[WorkBuddy]]（浏览器操控 Beta：Chrome/Edge/QQ 扩展 + 标签页组 + 敏感操作人工接管）、[[DoubaoWork]] 与 [[豆包工作]]（多 Agents 并行 Organizer/跨对话写 PRD/录制回放+定时任务周报）、[[Qovest]]（Rena 览财竞品）、[[Pi]]（无内置权限系统的资源边界立场）、[[沉默王二]]（权限模式解析文章来源）
- **冲突**: 无（Claude Code "六种 vs 7 级权限模式"为用户视角与源码视角互补；Superpowers 星数 185k(2026-05) 与 238k(2026-06) 为不同时间快照；Pi 无权限系统与既有极简设计哲学一致）
- **归档**: 6 个源文件已移动到 raw/09-archive/

## [2026-10-16] query | SpecKit 使用教程（以 OpenSpec 为对照）
- **输出**: 即时回答未保存；引用 [[SpecKit]]、[[OpenSpec]]、[[摘要-superpowers-openspec-speckit对比]]、[[claude-code-增强框架对比]]、[[agent-spec-framework-comparison-and-matt-skills-workflow]]、[[规范驱动开发]]、[[delta-spec]]（wiki 无 SpecKit 分步教程页，步骤细节部分为通用知识补充并已在回答中声明）

## [2026-10-16] query | 固化 SpecKit 使用教程为 synthesis
- **变更**: 新增 [[speckit-usage-guide-with-openspec-comparison]]（syntheses 页，含 OpenSpec 命令对照表/安装/订单导出实战/选型建议）；更新 [[index.md]]（Syntheses +1）
- **冲突**: 无

## [2026-10-16] ingest | 摄入 MySQL 9.7 LTS 文章（苏三）
- **变更**: 新增 Sources (1): [[摘要-mysql-9-7-lts]]; 新增 Entities (2): [[Percona]], [[HeatWave]]; 新增 Concepts (3): [[HypergraphOptimizer]], [[ProfileGuidedOptimization]], [[JSONDualityViews]]; 增量更新既有页 (3): [[MySQL]]（+9.7.0 LTS 章节）、[[Oracle]]（+MySQL 出品方与 HeatWave 说明）、[[苏三]]（+文章来源）; 更新 [[index.md]]（Sources +1 / Entities +2 / Concepts +3 / 更新 3 页）
- **冲突**: 无（9.7 企业版功能下放与既有页无矛盾；"超图优化器可能退化"为新知识，已并入 [[MySQL]]、[[HypergraphOptimizer]]）
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-10-21] ingest | 摄取 8 篇 01-articles 文章（LLM Wiki 实战/提示语路由 skill/always-on agent/AI 对话五环节/RAG 性能优化 5 方案/xiaom Agent 面试题/Java main 方法/多 Agent 并发写冲突）
- **变更**: 新增 Sources (8): [[摘要-llm-wiki-实战管理数字分身]], [[摘要-提示语管理skill-老爷爷]], [[摘要-always-on-agent-斯坦福分享]], [[摘要-调教ai-prompt-五环节]], [[摘要-rag性能优化5方案]], [[摘要-xiaom-15升16-agent面试题]], [[摘要-java-main方法继承]], [[摘要-多agent并发改文件冲突]]; 新增 Entities (11): [[LeeRobinson]], [[Firecracker]], [[Temporal]], [[SpaceX]], [[Laoyeye]], [[AntDesign]], [[派聪明]], [[NativeAgentBench]], [[HySparse2]], [[长弓小子]], [[MiMo]]; 新增 Concepts (24): [[LLMWiki分层架构]], [[知识编译]], [[提示语路由]], [[苏格拉底式提问]], [[乔哈里视窗]], [[逆向思考法]], [[DurableWorkflow]], [[动态工具发现]], [[能力阶梯]], [[ThinClientThickServer]], [[AI对话五环节]], [[结构化感知分块]], [[元数据注入]], [[LostInTheMiddle]], [[Query重写与扩展]], [[RAG动态评估]], [[LLM-as-Judge]], [[位置偏见]], [[父块扩展]], [[记忆冲突治理]], [[前缀缓存稳定布局]], [[JavaMain方法]], [[Agent并发写冲突]], [[语义冲突]]; 增量更新既有页 (28): [[LLMWiki]], [[WeKnora]], [[AndrejKarpathy]], [[MattPocock]], [[卡尔的AI沃茨]], [[常驻智能体]], [[GrokBot]], [[提示词工程]], [[混合检索]], [[RRF]], [[Rerank]], [[RAG]], [[PaiCLI]], [[MiMoCode]], [[MiMoDesktop]], [[Xiaomi]], [[Worktree]], [[提示词注入防御]], [[钢人论证]], [[Pi (coding harness)]], [[KV Cache]], [[上下文压缩]], [[长期记忆]], [[渐进式披露]], [[苏三]], [[沉默王二]], [[小哈]], [[叶小钗]]; 更新 [[index.md]]（Sources +8 / Entities +11 / Concepts +24 / 更新 28 页）
- **冲突**: 1 处已按 AGENTS.md「矛盾处理原则」保留双方说法并加「知识冲突」区块——[[PaiCLI]] 的实现语言与 Java 版本：历史页面记为「Python 编写 + Java 21」，新素材记为「基于 Java 17 从零构建 + MCP 协议 + Docker」；且历史页面自身「Python 编写」与技术栈「Java 21」本已自相矛盾。已在 [[PaiCLI]] 页新增「知识冲突：Java 版本与实现语言」对比表，标注可能为同一项目两条实现线或早期原型描述，待后续素材确认，当前按说法 B 继续描述。其余无冲突：LLM Wiki 与 RAG 为互补非替代；WeKnora 的「图谱」经作者澄清为页面引用关系而非本体图谱，与既有 [[知识图谱]] 页不矛盾；MiMo 相关 Star 数/版本为不同时间快照
- **归档**: 8 个源文件已移动到 raw/09-archive/

## [2026-10-23] ingest | 全量扫描 raw/ 批量摄入 15 篇 01-articles 文章（browser-use 无障碍树 / Flutter+Dio+DeepSeek SSE / FunAsrNet / Nano Banana 2.1 电商实测 / Ribbi / 豆包工作评价改详情页 / vue3Admin / 从找场景到做 Skill / Vercel CEO / 四家 AI Bot 权限模型 / Kafka 顺序消费 / 王者荣耀 vs 微服务 / Netdata 监控 / OkHttp 5.5 / 支付系统重复文）
- **变更**: 新增 Sources (14): [[摘要-browser-use浏览器自动化]], [[摘要-flutter-dio-deepseek-sse]], [[摘要-funasrnet-纯csharp语音识别]], [[摘要-nano-banana-2.1-电商实测]], [[摘要-ribbi-内容创作agent]], [[摘要-豆包工作-电商评价改详情页]], [[摘要-vue3-admin-后台系统搭建]], [[摘要-从找场景到做skill]], [[摘要-vercel-ceo-agent部署]], [[摘要-四家ai-bot对比-权限模型]], [[摘要-kafka顺序消费]], [[摘要-王者荣耀-为什么不用微服务]], [[摘要-netdata-ai全栈监控]], [[摘要-okhttp-5.5]]; 新增 Entities (11): [[BrowserUse]], [[Flutter]], [[Dio]], [[FunAsrNet]], [[NanoBanana]], [[Ribbi]], [[Vercel]], [[GuillermoRauch]], [[Netdata]], [[OkHttp]], [[Cue]]; 新增 Concepts (6): [[无障碍树]], [[IPO原子化拆解]], [[认知劳动产品化]], [[AISlop]], [[Agent四层边界]], [[有状态服务]]; 增量合并既有页 (17): [[张善友]]（+FunAsrNet）, [[冰河]]（+Browser-Use 解读）, [[IT码徒]]（+Netdata）, [[小哈]]（+Kafka 顺序消费）, [[杜小虎]]（+备战双11 评价改详情页）, [[长弓小子]]（+Ribbi 实测）, [[GrokBot]]（+协作协议视角与四大工程问题）, [[Dots]]（+长任务视角与四类明确输入）, [[MetaMuse]]（+长期记忆视角与隐私底线四条）, [[Manus]]（+执行身份视角与支付四层控制）, [[豆包工作]]（+电商评价改详情页、同对话云/本地切换）, [[Kafka]]（+顺序消费完整章节）, [[DeepSeek-V4.1-Flash]]（+Flutter/Dio 移动端 SSE 接入）, [[WorkBuddy]]（+Skill/MCP 双形态、router 按需拉取 schema、ChatBI 读 models.json 安全反推、电商视觉设计总监 Skill）, [[Google]]（+Nano Banana 2.1 上线实测）, [[Gemini4Argon]]（+2026-10-22 开放进程佐证）; 更新 [[index.md]]（Sources +14 / Entities +11 / Concepts +6 / 更新 17 页）
- **去重**: 1 篇重复文不建新页——《公司新来一个技术总监，把支付系统设计得炉火纯青》为 CSDN 已摄入文章的公众号二次转载，[[摘要-支付系统流程拆解与结构设计]] 与 [[支付系统设计]] 已覆盖；仅随批次归档
- **冲突**: 无。Gemini4Argon 的"2026-10-22 上线"表述与既有"09 月底发布时分阶段开放"记录兼容（开放进程推进，非矛盾）；Kafka 顺序消费内容与既有"分区内保证顺序"一条为展开而非冲突，已并入 [[Kafka]] 完整章节
- **校验**: 新建 31 页的 Frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块逐一核查，4 处疑似死链拟链（[[yxybox]]、[[Benchmark]]、[[HTTP相关概念]]、[[运维监控]]）改为纯文本或删除；实体页 sources 路径统一指向 raw/09-archive/（经 Test-Path 验证）
- **归档**: 15 个源文件（14 篇摄入 + 1 篇重复文）已全部移动至 raw/09-archive/

## [2026-10-27] ingest | 摄取 1 篇 01-articles 文章（SpringBoot+Minio 高效文件存储方案）
- **变更**: 新增 Sources (1): [[摘要-springboot-minio文件存储]]; 新增 Entities (1): [[Apifox]]; 新增 Concepts (1): [[预签名URL]]; 增量更新既有页 (3): [[MinIO]]（+Spring Boot 集成章节：配置-工具-业务三层/minio-java 核心 API/工程要点）、[[IT码徒]]（+MinIO 转载来源）、[[ConfigurationProperties]]（+MinioProperties 实战案例）; 更新 [[index.md]]（Sources +1 / Entities +1 / Concepts +1 / 更新 3 页）
- **冲突**: 无。文章推荐"MinIO 适合中小项目替代云 OSS"与既有"社区版仓库归档、闭源商业化加速"记录为互补视角而非事实矛盾，已在 [[摘要-springboot-minio文件存储]] 标注选型张力并指向 [[RustFS]] 对照
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-10-29] ingest | 全量扫描 raw/ 摄入 3 篇 01-articles 文章（Cloudflare Pingora / SpringBoot 接口幂等 4 策略 / 索引优化 10 技巧）
- **变更**: 新增 Sources (3): [[摘要-cloudflare开源pingora]], [[摘要-springboot接口幂等性4种策略]], [[摘要-索引优化10个技巧]]; 新增 Entities (3): [[Pingora]], [[OpenResty]], [[章亦春]]; 新增 Concepts (3): [[覆盖索引]], [[索引优化]], [[索引下推]]; 增量更新既有页 (20): [[Nginx]]（+被替代叙事：可编程性与内存安全两条边界、反方意见、迁移结论）、[[Cloudflare]]（+Pingora 开源与战略含义）、[[Rust]]（+Pingora 案例与"内存安全=执行边界"）、[[反向代理]]、[[幂等性]]（重写：三来源/四方案/三步判据/落地清单）、[[幂等性设计]]、[[idempotency]]（+四方案横向对照与两个易踩坑）、[[分布式锁]]（+锁+幂等表双保险）、[[Redisson]]（+tryLock 幂等姿势）、[[distributed-lock]]、[[AOP]]（+@Idempotent 注解式幂等）、[[索引失效]]（+正反对照与 ICP 易混点）、[[最左匹配原则]]（+等值在左范围在右）、[[深度分页]]（+MySQL 深分页对照）、[[游标分页]]、[[聚簇索引]]（+回表小节）、[[BPlusTree]]（+两种"覆盖"语境）、[[query-optimization]]（+三层分工）、[[MySQL]]、[[苏三]]; 更新 [[index.md]]（Sources +3 / Entities +3 / Concepts +3 / 更新 20 页）
- **冲突**: 无。三处看似冲突之处已逐一核对并保留双方口径：① Pingora 与 Nginx 为"能力边界"而非"技术过时"关系，已在 [[Nginx]] 中同时记录官方动机与 [[章亦春]] 的"重造轮子/退步"批评，不裁定对错；② 幂等性已有 [[幂等性]]、[[幂等性设计]]、[[idempotency]]、[[duplicate-submit]] 四个重叠页，本次不新建第五页，选择把 [[幂等性]] 扩为总纲并在其余三页补互链，四方案与既有 Token/唯一标识/AOP 三方案为**展开关系而非矛盾**；③ 覆盖索引在 [[BPlusTree]] 与 [[索引失效]] 中原有"全扫更小的树"语境，与新页"有序定位后免回表"语境不同，已在 [[BPlusTree]] 增加区分说明
- **去重**: 未发现重复文；两篇「终码一生」文章与既有 [[摘要-王者荣耀-为什么不用微服务]]、[[摘要-支付系统流程拆解与结构设计]] 同源公众号但主题不同，按惯例不建「终码一生」实体页（纯文本记录）
- **校验**: 新建 9 页的 Frontmatter 与「关联连接」区块逐一核查；修复编辑过程中 [[MySQL]] 第 58 行被误拼接的换行；[[Redisson]] 原有 [[distributed-lock]] 链接在替换时误删，已恢复并在 [[distributed-lock]] 页补反向链接，避免既有图谱断裂
- **归档**: 3 个源文件已移动至 raw/09-archive/
## [2026-10-29] ingest | 摄取 1 篇 01-articles 文章（为什么不能在 System Prompt 里放时间戳）
- **变更**: 新增 Sources (1): [[摘要-为什么不能在System-Prompt里放时间戳]]; 增量更新既有页 (4): [[前缀缓存稳定布局]]（+根节点机制/系统-用户提示词分工/日期降级/跨天与规则变更末尾追加/in-history 模式/Manus 比例数据）、[[KV Cache]]（+缓存命中量化依据：输入输出比 1:1 与 100:1、缓存价 1/10）、[[沉默王二]]（+2026-10-29 文章条目）、[[Manus]]（+输入输出比例数据）; 更新 [[index.md]]（Sources +1 / 更新 4 页）
- **冲突**: 无。本文的"系统提示词只放不变全局指令、变化信息进用户消息"与既有 [[前缀缓存稳定布局]] 的"按稳定度从高到低排列、动态内容推末尾"为**同一原则的两种表述**（稳定布局 vs 分工归属），已在 [[前缀缓存稳定布局]] 将本文作为机制细节补充并入，不新建第五个重叠概念页
- **校验**: 新建 1 页的 Frontmatter 与「关联连接」区块核查；4 个实体/概念页的增量小节均含双向链接；来源摘要页引用 raw/01-articles/（经 Test-Path 验证）
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-11-02] query | 解析 Orca 工作空间是否同步内容到项目文件夹
- **输出**: 引用 [[Orca]], [[Worktree]], [[摘要-orca-ade多agent协作]]。结论：Orca 不做自动同步，而是"挑一份最满意合并"——各 Agent 在独立 worktree 目录+分支改，跑完并排看 diff 人工挑选后 git 合并回项目文件夹，合并仍可能报冲突；知识库未记载"实时增量同步"机制
## [2026-11-02] ingest | 摄取 10 篇 01-articles 文章（Paperclip多智能体 / IP地址存储 / PI-Desktop / CAS单点登录 / DeepSeek开源版图 / ccstatusline / ZXing 3.5 / Arthas 4 / SpringDoc / Orca多模型桌面端）
- **变更**: 新增 Sources (10): [[摘要-paperclip-多智能体神器]], [[摘要-ip地址存储数据类型]], [[摘要-pi-desktop-桌面工作台]], [[摘要-cas-前后端分离单点登录]], [[摘要-deepseek-10个顶级开源项目]], [[摘要-ccstatusline-状态栏]], [[摘要-zxing-3.5-java版]], [[摘要-arthas-4]], [[摘要-springdoc-api文档]], [[摘要-orca-多模型桌面工作台]]; 新增 Entities (8): [[PI-Desktop]], [[SpringDoc]], [[Swagger]], [[CAS]], [[async-profiler]], [[锋哥]], [[终码一生]], [[我是程序汪]]; 新增 Concepts (5): [[IP地址存储]], [[OpenAPI规范]], [[墙钟时间采样]], [[上下文光学压缩]], [[CORDIS微内核]]; 增量更新既有页 (10): [[Paperclip]]（+10-30来源）、[[Orca]]（+112k Star版本+多模型调度）、[[ccstatusline]]（+中文安装版+功能细化）、[[Arthas]]（+Arthas 4全量升级）、[[ZXing]]（+3.5.4版本演进+包结构）、[[DeepSeek]]（+开源版图全链路解剖）、[[SSO]]（+方案对照表+CAS前后端分离适配）、[[CAS协议]]（+过滤器链+前后端分离改造）、[[苏三]]（+DeepSeek开源版图+Arthas 4）、[[小哈]]（+IP地址存储+CAS+SpringDoc）、[[程序员追风]]（+Paperclip+PI-Desktop）; 更新 [[index.md]]（Sources +10 / Entities +8 / Concepts +5 / 更新 10 页）
- **冲突**: 无。Orca 的新文章（112k Star）与旧文章（6.7万 Star）为同一项目不同时间快照，Star 数增长属正常演进非矛盾；DeepSeek 开源版图为新增维度（算子/通信/存储/模型/服务/应用六层）而非与既有记录矛盾
- **归档**: 10 个源文件已移动到 raw/09-archive/

## [2026-11-09] ingest | 全量扫描 raw/ 摄入 9 篇 01-articles 文章（AI漫剧平台 / DSH 创造模式 / DSH Go 安卓 / PI-Desktop 测评 / IQuestRT 推理引擎 / JavaAgent 实现 / IDEA 30 款插件 / DeepSeek Temperature / Spring 异步流式接口）
- **变更**: 新增 Sources (9): [[摘要-程序汪-ai漫剧平台项目]], [[摘要-dsh-创造模式插件教程]], [[摘要-dsh-go-安卓app]], [[摘要-pi-desktop-冰河测评]], [[摘要-iquestrt-推理引擎]], [[摘要-手把手实现java-agent-IT码徒]], [[摘要-idea-30款插件]], [[摘要-deepseek-temperature]], [[摘要-spring-异步流式接口]]; 新增 Entities (4): [[AI漫剧创作平台]], [[DSHGo]], [[IQuestRT]], [[IQuestQ1]]; 新增 Concepts (5): [[创造模式]], [[异步流式接口]], [[Temperature采样]], [[代理分销]], [[NaN同步]]; 增量合并既有页 (41): [[程序汪]]、[[冰河]]、[[苏三]]、[[程序员小灰]]、[[DeepSeekHarness]]、[[插件生态]]、[[投机解码]]、[[MoE]]、[[JavaAgent]]、[[字节码增强]]、[[Arthas]]、[[IntelliJIDEA]]、[[LLM]]、[[SSE流式输出]]、[[SSE]]、[[AI漫剧工作流]]、[[ClaudeCode]]、[[Codex]]、[[PI-Desktop]]、[[推理系统]]、[[NVIDIA]]、[[GPU架构]]、[[everything-is-a-plugin]]、[[FastAPI]]、[[Celery]]、[[Vue3]]、[[PostgreSQL]]、[[微短剧]]、[[LLM网关]]、[[静态代码检查]]、[[WebSocket]]、[[轮询]]、[[Subagent]]、[[多Agent]]、[[MCP]]、[[Pi (coding harness)]]、[[TRAE]]、[[AOP]]、[[Java]]、[[DeepSeek]]（[[程序员追风]]、[[小哈]]、[[IT码徒]]、[[沉默王二]]、[[异步流式接口]] 此前已含本轮来源，本次跳过重复回填）; 更新 [[index.md]]（Sources +9 / Entities +4 / Concepts +5 / 更新 41 页）
- **冲突**: 无硬性知识冲突。三处口径说明：① [[投机解码]] 与本文"推测解码"为同一概念（Speculative Decoding）的命名差异——已在 [[投机解码]] 与 IQuestRT/IQuestQ1 页互链并标注"推测解码=推测解码（同名异义）"；② IQuestRT 性能"911 tokens/s vs vLLM 2.94 倍"为官方自测口径，已在页内注明"仅自测、单请求解码阶段、不含输入处理与模型加载"，非用户拿成果全耗时，避免与通用推理基准误比；③ [[Temperature采样]] 的 DeepSeek 场景推荐值与各 Harness 实际处理（如 Codex 主对话无 temperature 字段、DeepSeek Harness 自动审批写死 0）为"理论值 vs 实现差异"，已并存不覆盖
- **校验**: 18 个新页面（9 Sources / 4 Entities / 5 Concepts）frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块全部校验通过；运行 scripts/_backlink_ingest.py 幂等回填 41 个既有页反向链接，复跑 scripts/lint_wiki.py：**孤岛 0 / 死链 0 / frontmatter sources 缺失 0 / 健康度 100.0%**；[[IQuestRT]] 误引 [[NVLink]] 已修正为 [[NVIDIA]]，[[摘要-dsh-go-安卓app]] 误引 [[远程审批]] 已修正为纯文本
- **归档**: 9 个源文件已移动至 raw/09-archive/（保留原文件名，raw/01-articles/ 清空）；随后运行 scripts/fix_sources.py --apply 将新页 frontmatter 的 sources 由 raw/01-articles/ 校正为 raw/09-archive/

## [2026-11-17] query | 程序汪 AI 漫剧项目的 7 个开发 Skill
- **输出**: 引用 [[摘要-程序汪-ai漫剧平台项目]], [[AI漫剧创作平台]], [[AI漫剧工作流]]; 即时回答未保存

## [2026-11-17] query | 追问：7 个开发 Skill 是否都针对 Python
- **输出**: 引用 [[摘要-程序汪-ai漫剧平台项目]], [[AI漫剧创作平台]]（并核对归档原文 raw/09-archive/2026-11-05 - 程序汪5万30天接的AI漫剧项目.md 的 Skill 章节）；结论：6 后端 Skill 绑定 Python FastAPI+Celery+PostgreSQL 栈，frontend-design 为 Vue 3/TS 前端 Skill；即时回答未保存

## [2026-11-19] ingest | 全量扫描 raw/ 摄入 6 篇 01-articles 文章（DataX数据同步 / Sa-Token网关鉴权 / DripTable动态列表 / oh-story-dsh创作插件 / GPT-6.2发布 / Orca编排层）
- **变更**: 新增 Sources (6): [[摘要-datax数据同步工具]], [[摘要-sa-token-gateway-nacos鉴权实战]], [[摘要-jd-driptable动态列表]], [[摘要-oh-story-dsh创作插件]], [[摘要-gpt-6-2-astra-sol发布]], [[摘要-orca多agent编排桌面应用]]; 新增 Entities (3): [[DataX]], [[DripTable]], [[oh-story-dsh]]; 新增 Concepts (1): [[Lowcode]]; 增量更新既有页 (12): [[Orca]]（+编排层定位与风险章节）、[[Sa-Token]]（+Gateway+Nacos 网关鉴权实战章节）、[[OpenAI]]（+GPT-6.2 发布章节）、[[GPT-6]]（+GPT-6.2 Astra/Sol 小节）、[[京东]]（+DripTable）、[[阿里云]]（+DataX）、[[DeepSeekHarness]]（+oh-story-dsh 插件章节）、[[前缀缓存稳定布局]]（+GPT-6.2 服务端缓存失效与思考块回收机制）、[[小哈]]（+DataX/DripTable 两篇）、[[沉默王二]]（+GPT-6.2 报道）、[[程序员追风]]（+oh-story-dsh 解析）、[[冰河]]（+Orca 测评）; 更新 [[index.md]]（Sources +6 / Entities +3 / Concepts +1 / 更新 12 页）
- **冲突**: 无硬性冲突。两处口径说明：① GPT-6.2 的 272K 加价规则与 [[GPT-6]] 页既有 GPT-6 Astra 时代"超 272K 输入 2 倍/输出 1.5 倍计费"记录为**同一计费政策的延续**，已在 6.2 小节注明"一脉相承"而非矛盾；② Orca 第三篇文章（120K Star、issue 4.6K）与前两篇（6.7 万/112K Star）为同一项目不同时间快照，Star 增长与 issue 数属正常演进非矛盾，已在 [[Orca]] 保留三来源
- **去重**: 「阿里又开源一款数据同步工具」作者为小哈学Java，已合并进既有 [[小哈]] 实体页（不重复建"小哈学Java"页）；GPT-6.2 的 Prefix Caching 失效机制未新建重叠概念页，按 2026-10-29 惯例并入 [[前缀缓存稳定布局]]（服务端强制失效小节）；RBAC 未新建大写别名页，Sa-Token 实战引用既有 [[rbac]]
- **校验**: 新建 10 页（6 Sources / 3 Entities / 1 Concept）frontmatter 与「关联连接」区块逐一核查；主动修正 3 处死链（[[JSONSchema]]、[[离线数据同步]]、[[dsh-media-desk]] 改纯文本，均无对应页面）；来源摘要页引用 raw/01-articles/ 路径（归档后经 fix_sources.py 校正）
- **归档**: 6 个源文件已移动至 raw/09-archive/（保留原文件名）

## [2026-11-19] ingest 二 | 全量扫描 raw/ 摄入 1 篇 01-articles 文章（为什么越来越多人用 TiDB？）
- **变更**: 新增 Sources (1): [[摘要-为什么越来越多人用tidb]]; 增量更新既有页 (3): [[TiDB]]（+苏三实操补充章节：一句话定位/AUTO_RANDOM 与 _tidb_rowid 跳号坑/迁移三步/AI 慢查询分析与部分索引/Kimi.ai-Flipkart-擎文案例/适用场景速查；Region"96MB vs 144MB"口径并存说明）、[[PingCAP]]（+TiDB Cloud AI Agent 基础设施与规模化验证：Kimi.ai 1 秒隔离库、Flipkart 100 万 QPS）、[[苏三]]（+2026-11-19 TiDB 文章条目）; 更新 [[index.md]]（Sources +1 / 更新 3 页）
- **冲突**: 无硬性冲突。Region 默认大小口径：本文"默认约 96MB"与既有页面"超过 144MB 自动分裂"为**同一机制的两个参数**（96MB=Region 默认目标大小，144MB=自动分裂触发阈值），已在 [[TiDB]] Region 机制处并存注明非矛盾
- **去重**: 本文为 [[TiDB]] 第二篇来源（首篇 2026-09-25 分库分表文），本次为纯增量补充（定位论断/迁移实操/新案例），不新建重复页；htap/newsql/Raft 等概念页均已存在，直接互链
- **校验**: 新建 1 页 frontmatter 与「关联连接」区块核查；[[Kimi]] 链接目标经 glob 验证存在；来源摘要页引用 raw/01-articles/ 路径（归档后经 fix_sources.py 校正）
- **归档**: 1 个源文件已移动至 raw/09-archive/

## [2026-11-24] ingest | 全量扫描 raw/ 摄入 8 篇 01-articles 文章（Docker 神器 / Spring AI 2.1 / Stela 黑苹果续作 / Docling / Nginx 生产配置 / Harness2 / RuoYi Office AgentOS / Spring Boot 4.2）
- **变更**: 新增 Sources (8): [[摘要-8个docker神器]], [[摘要-spring-ai-2-1发布]], [[摘要-黑苹果续作-stela运行macos27]], [[摘要-为什么越来越多人用docling]], [[摘要-nginx生产级配置实战]], [[摘要-harness2自进化框架]], [[摘要-ruoyi-office-agentos实测]], [[摘要-springboot4-2发布]]; 新增 Entities (21): [[CodeServer]], [[CloudBeaver]], [[Dockge]], [[UptimeKuma]], [[Memos]], [[Umami]], [[Filebrowser]], [[QingLong]], [[PocketBase]], [[Homer]], [[Flame]], [[Stela]], [[Docling]], [[Harness2]], [[AgentOS]], [[RestTemplate]], [[Apple]], [[IBM]], [[Mesa]], [[AgentScope]], [[LlamaParse]]; 新增 Concepts (7): [[DecisionModel]], [[指令集翻译]], [[负载均衡]], [[动静分离]], [[AMQP]], [[自托管]], [[黑苹果]]; 增量更新既有页 (9): [[SpringAI]]（+2.1 章节）、[[SpringBoot]]（+4.2 变更表与迁移建议）、[[Nginx]]（+生产四场景配置速查）、[[RuoYiOffice]]（+双模式/AgentOS/口径差异表）、[[ChatMemory]]（+Session API 取代说明）、[[MCP协议]]（+2026-07-28 无状态版本）、[[RestClient]]（+4.2 成为官方迁移目标）、[[Docker]]（+自托管工具链）、[[Harness]]（+Harness2 自动进化视角）; 更新 [[index.md]]（Sources +8 / Entities +21 / Concepts +7 / 更新 9 页）
- **冲突**: 无硬性冲突。一处版本口径差异：[[RuoYiOffice]] 两篇来源对同一产品描述不同——2026-11-12 首篇称"Spring Cloud Alibaba 微服务 + 16 个已上线子系统 + 自研 BPM 引擎"，2026-11-24 实测称"单体/微服务双模式 + 21 个业务模块 + Flowable + AgentOS"，判断为版本迭代与统计口径差异而非矛盾，已在页内新增「版本口径差异」对照表保留两说，未静默覆盖
- **去重**: 「8 个 Docker 神器」标题与实际 11 个工具不符，按实际工具逐一建实体页（均为首次出现，无重叠页）；「为什么越来越多人用 Docling」为 Docling 首次建页（此前仅 [[BookToSkill]]/[[PoDroid]] 提及）；Harness2 与既有 [[Harness]]、[[HarnessEngineering]]、[[递归式自我改进]] 分工明确（研究框架 vs 概念/方法论），未新建重叠概念页；RuoYi Office 二测新建独立 Source 页而非覆盖首篇摘要，两篇互链；Spring AI 2.1 未新建 ChatMemory 别名页，改为在既有 [[ChatMemory]] 页内标注版本边界
- **校验**: 新建 36 页 frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块逐一核查；脚本扫描本次涉及 44 页的双链，主动修正 4 处死链（消息队列→[[MQ]]/[[message-queue]] 改写、虚拟机与 OpenGL 改为纯文本、粘性会话→[[会话保持]]）；来源摘要页 sources 字段统一写归档后路径 raw/09-archive/
- **归档**: 8 个源文件已移动至 raw/09-archive/（保留原文件名）

## [2026-11-27] query | 调研 PandaWiki 能否替代当前知识库及使用习惯适配
- **变更**: 新增 Entities (1): [[PandaWiki]]; 新增 Syntheses (1): [[pandawiki-vs-llmwiki-选型对比]]; 增量更新既有页 (6): [[LLMWiki]]（+与 PandaWiki 的边界互链）、[[自生长知识库]]（+选型对比互链）、[[编译器模式vs解释器模式]]（+PandaWiki 属解释器模式的判定）、[[OpenWiki]]（+方向相反对照）、[[知识库]]（+PandaWiki 链接）、[[KnowledgeBase]]（+PandaWiki 对照链接）; 更新 [[index.md]]（Entities +1 / Syntheses +1 / 更新 6 页）
- **输出**: 结论——PandaWiki 与本知识库不是同一类产物：前者是「对外发布的 AI 文档/问答站点」，后者是「供 Agent 读取的自生长编译层」，定位互补而非替代；按当前使用习惯（raw 只读 + wiki 双链 + AGENTS.md 规则 + ingest/query/lint 工作流）本知识库更适合，PandaWiki 适合承接"对外发布/对外答疑"这一增量场景
- **依据**: PandaWiki 侧取一手来源 GitHub README（经 ghfast.top 镜像抓取，本地直连与 raw.githubusercontent 均失败）与 GitHub API 仓库元数据（TypeScript / AGPL-3.0 / 10579 Star / 1048 Fork / 2025-05-15 建仓 / pushed 2026-11-23）；知识库侧依据 [[LLMWiki]]、[[LLMWiki分层架构]]、[[自生长知识库]]、[[Obsidian]]、[[知识库]]
- **冲突**: 无。PandaWiki 与 [[OpenWiki]]、[[WeKnora]]、[[腾讯乐享]]、[[Dify]]、[[CherryStudio]] 为**不同形态的知识库工具**（对外文档站 vs 供 Agent 编译层 vs 企业知识底座），已在各页以"坐标/对照"方式并存而非互相覆盖
- **去重**: 本地知识库此前无 PandaWiki 记录（全库 grep 无匹配），本次为首次建页；未新建"AI 文档站""文档站生成器"等重叠概念页，判定口径并入 [[pandawiki-vs-llmwiki-选型对比]] 与 [[编译器模式vs解释器模式]]
- **校验**: 2 个新页 frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块核查；6 个既有页补双向链接并更新 last_updated；运行 scripts/lint_wiki.py：**总页面 3148 / 死链 0 / 孤岛 0 / frontmatter sources 缺失 0 / 健康度 100.0%**（8 处同名 stem 跨目录冲突为历史遗留，非本次引入）
- **局限**: PandaWiki 官方文档站为 Next.js 单页应用、正文客户端渲染，仅取到导航外壳；权限模型、版本历史、检索实现细节未实测验证，已在 [[PandaWiki]] 页内标注

## [2026-11-27] ingest | 编译 2 篇 01-articles 文章（Spring AI 2.1 苏三解读、DSH 防提示词注入）
- **变更**: 新增 Sources (2): [[摘要-spring-ai-2-1-苏三解读]]（苏三视角的 Spring AI 2.1 GA 解读：工具调用确认 / Message Parts / OpenAI Responses API / DecisionModel，论断"从 AI 接入层变成 Agent 运行时"）、[[摘要-deepseek防提示词注入]]（沉默王二拆解 DSH 四层防注入：入口三层过滤 / 自动审查模式 / 三道兜底）；新增 Concepts (5): [[ToolCallConfirmation]]、[[MessageParts]]、[[自动审查模式]]、[[指令层级]]、[[凭据隔离]]；增量更新既有页 (15): [[SpringAI]]（+苏三视角与"Agent 运行时"定位判断、修正 GA 日期 2026-11-22→2026-11-19、补迁移成本）、[[DecisionModel]]（+Choice/Noul/Score 与 YesNoQuestion/ChoiceQuestion 的「口径差异」对照表）、[[ChatMemory]]（+Session API 的 Turn 概念与可组合 compaction 策略：滑动窗口/按 Turn 窗口/Token 计数/递归摘要）、[[ResponsesApi]]（+`spring.ai.openai.chat.api=responses` 切换、无状态设计、两端点互斥、encrypted_content 要求）、[[ToolCalling]]（+框架级确认机制、流式参数增量、调用上限 40/150）、[[HITL]]（+无状态暂停的工程形态演进）、[[沙箱]]（+DSH 三平台实现 Bubblewrap/Landlock/Seatbelt/受限令牌与策略绑定会话工作目录）、[[审批设计]]（+四状态审批与失败即拒绝、先读后改）、[[auto-mode]]（+与 DSH 自动审查模式的隔离范围对照表）、[[提示词注入防御]]（+DSH 四层落地实现对照表、压缩摘要检查点这一攻击面）、[[PromptInjection]]（+显式/间接注入两种入口形态）、[[DeepSeekHarness]]（+防提示词注入四层设计章节）、[[DeepSeekRecipe]]（+在 DSH 防注入体系中的分词层定位）、[[苏三]]、[[沉默王二]]、[[锋哥]]（+本次来源与关联）；更新 [[index.md]]（Sources +2 / Concepts +5 / 更新 15 页）
- **冲突**: 两处**口径差异**已按并存处理，未静默覆盖。① Spring AI 2.1 GA 日期：[[锋哥]] 文记 2026-11-22（文章发布日），[[苏三]] 文记 2026-11-19（实际 GA 日），已在 [[SpringAI]] 页采用 2026-11-19 并注明两说、保留 430+ 提交与"距 2.0 GA 五到六个月"两个表述；② DecisionModel API 命名：锋哥口径 `YesNoQuestion`/`ChoiceQuestion`/`ScoreQuestion` + `getYesNo(...)`，苏三口径 `Choice`/`Noul`/`Score` + `getNoul(...)`，已在 [[DecisionModel]] 新建「口径差异」区块以表格并列两套命名，并说明共同点（三种题型、每题返回概率、`isYes(阈值)` 门控）与差异点（builder/response 方法名），落地时以实际 2.1.0 版本 API 为准
- **去重**: `摘要-spring-ai-2-1发布`（锋哥版）已存在，本次不覆盖而是**新建同事件不同作者的独立 Source 页**并双向互链（遵循库内"同一事件多作者各建 Source"惯例）；未新建"消息片段""审查模型""系统提示词优先级""密钥擦除"等重叠概念页，判定口径并入 [[MessageParts]]、[[自动审查模式]]、[[指令层级]]、[[凭据隔离]]；`java1234` 实体页不存在，已统一改为 [[锋哥]]（该页存在）；`SessionMemoryAdvisor`/`ReasoningPart`/`OpaquePayload`/`Bubblewrap`/`Landlock`/`Seatbelt`/`受限令牌` 等无对应页，正文以纯文本提及不建链，避免制造死链
- **校验**: 5 个新页 frontmatter（title/type/tags/sources/last_updated）与「关联连接」区块核查；15 个既有页补双向链接并更新 last_updated；运行 `scripts/fix_sources.py --apply` 把本次 5 个新页的 sources 从 raw/01-articles/ 校正为 raw/09-archive/（共 20 文件 20 处，含历史遗留 15 处）；运行 `scripts/lint_wiki.py`：**总页面 3155 / 死链 0 / 孤岛 0 / frontmatter sources 缺失 0 / 健康度 100.0%**（8 处同名 stem 跨目录冲突为历史遗留，与上次 lint 一致，非本次引入）
- **归档**: 2 个源文件已移动至 raw/09-archive/（保留原文件名：`夯爆了，Spring AI 2.1 正式发布！.md`、`DeepSeek是如何防止提示词注入攻击的？.md`），raw/01-articles/ 已清空
- **局限**: 两篇均为二手解读，未对照 Spring AI 2.1.0 官方文档/Javadoc 与 DSH 源码原文核实；DecisionModel 方法名差异未能判定哪套为最终 API，已在页内标注"以实际版本为准"；DSH 沙箱的 Windows 受限令牌实现细节、`allowed-once` 四状态的确切枚举名未取得一手材料

## [2026-11-30] ingest | 全量扫描 raw/ 处理 1 个文件（HexHub 工具介绍重复剪藏）
- **变更**: 无新增页面；[[摘要-再见navicatxshell一款高颜值的数据库sshdocker管理工具]] frontmatter sources 补入转载版第二路径，并新增「版本记录」小节（首发/转载时间线）；增量更新 [[HexHub]]（+传播记录）、[[终码一生]]（+2026-11-27 转载《再见Navicat、XShell！一款高颜值的数据库、SSH、Docker管理工具！》条目与 [[HexHub]] 互链）；检查 [[index.md]] 无需变更（无新增页面，既有条目保留）
- **重复处理**: `raw/01-articles/再见Navicat、XShell！一款高颜值的数据库、SSH、Docker管理工具！.md`（终码一生 2026-11-27 转载）与 2026-09-03 已摄入的 [[摘要-再见navicatxshell一款高颜值的数据库sshdocker管理工具]]（苏三说技术 2026-09-04 版，存档 `raw/09-archive/再见Navicat、XShell！一款高颜值的数据库、SSH、Docker管理工具！.md`）为**同一篇文章的重复剪藏**——正文逐节一致，仅公众号引导语、往期推荐链接与发布时间不同。不重复建页，仅在既有来源页补第二路径并加注记；该文原稿源自 CSDN（blog.csdn.net/horses/article/details/147043189），两版均属转载
- **冲突**: 无
- **校验**: 更新/复核 3 页 frontmatter 与「关联连接」；运行 `scripts/lint_wiki.py`：**总页面 3155 / 死链 0 / 孤岛 0 / frontmatter sources 缺失 0 / 健康度 100.0%**（8 处同名 stem 跨目录冲突为历史遗留，与上轮一致）
- **归档**: 1 个源文件移动至 `raw/09-archive/2026-11-27 - 再见Navicat、XShell！一款高颜值的数据库、SSH、Docker管理工具！.md`（加日期前缀以避免与首发版同名冲突），raw/01-articles/ 已清空

## [2026-12-01] ingest | 摄入 4 篇（Maven依赖分析/Quarkus 4.0/uni-app停维/腾讯AI三件套）
- **变更**: 新增 Sources (4): [[摘要-maven依赖分析去除未使用jar]], [[摘要-quarkus-4-0发布]], [[摘要-uniapp停止app端维护]], [[摘要-腾讯ai三件套-weknora-browserskill-loopforge]]; 新增 Entities (4): [[uni-app]], [[DCloud]], [[BrowserSkill]], [[LoopForge]]; 新增 Concepts (2): [[跨端开发]], [[依赖管理]]; 增量更新既有页 (8): [[Maven]], [[Quarkus]], [[冰河]], [[我是程序汪]], [[锋哥]], [[小哈]], [[腾讯]], [[WeKnora]]; 更新 [[index.md]]
- **冲突**: 无

## [2026-12-01] query | 解析 uv 是什么、为什么 AI 工具都用它
- **输出**: 即时回答未保存（知识库无 uv 专页，仅有散落于 [[摘要-为什么越来越多人用MinerU]] / [[Graphify]] / [[SpecKit]] / [[BrowserUse]] / [[Harness2]] / [[HermesAgent]] 的安装片段，综合这些片段 + 通用知识作答）

## [2026-12-01] query | 补充解析 Rust 是什么语言（接续 uv 提问）
- **输出**: 即时回答未保存（基于 [[Rust]] / [[Tauri]] / [[ActixWeb]] / [[Pingora]] / [[RustFS]] / [[Ripgrep]] 等既有页面，补充 Java 开发者视角的所有权/生命周期对照，未新增页面）

## [2026-12-01] ingest | 补建 uv / Astral / Ruff 三页并修订 Rust 页（来源：会话中两次 /query 的追问）
- **变更**: 新增 Entities (3): [[uv]]（Astral 出品的 Rust 写 Python 包/项目管理器，pip+virtualenv+pip-tools+pipx+pyenv 五合一，命令对照表、安装方式、六条"为什么 AI 工具都选它"、知识库内 MinerU/Graphify/SpecKit/BrowserUse/Harness2/HermesAgent 六个应用实例、三个常见坑）、[[Astral]]（Python 工具链公司，uv/Ruff/ty 出品方，astral.sh 即官方安装脚本来处）、[[Ruff]]（Rust 版 Python linter/formatter，替代 flake8/isort/pylint/black，对标 Checkstyle+SpotBugs）; 修订 [[Rust]]（+核心概念 Java 对照节 / +「AI 时代的基础设施语言」七行领域对照表 / +学习建议）; 更新 [[index.md]]（Entities +3 / Rust 条目描述补全）
- **反向双链**: [[MinerU]]、[[Graphify]]、[[SpecKit]]、[[BrowserUse]]、[[Harness2]]、[[HermesAgent]] 的 uv 命令处改为 [[uv]] 双链并在关联连接补链；[[speckit-usage-guide-with-openspec-comparison]]、[[claude-code-增强框架对比]]、[[agent-spec-framework-comparison-and-matt-skills-workflow]] 同步补链
- **冲突**: 无。uv 页 sources 留空——内容为通用知识 + 从既有工具页归纳的片段，不虚构 raw 路径

## [2026-12-08] ingest | 摄入 8 篇（Java+Lua / Spring AI Alibaba 2.1 / 日志链路追踪 / Maven插件 / OpenHuman / DSH团队协作 / Orca群组 / OpenIDEA），2 篇重复跳编译
- **变更**: 新增 Sources (8): [[摘要-java-lua-动态扩展与脚本升级]]、[[摘要-spring-ai-alibaba-2-1发布]]、[[摘要-springboot-日志链路追踪]]、[[摘要-maven多模块-idea插件]]、[[摘要-openhuman-多agent运行时]]、[[摘要-dsh-智能体团队协作]]、[[摘要-orca-bot群组工作台]]、[[摘要-openidea-开源ide]]; 新增 Entities (4): [[LuaJ]]、[[LuaJava]]、[[OpenHuman]]、[[OpenIDEA]]; 新增 Concepts (1): [[AgentTeams]]; 增量更新既有页 (10): [[SpringAI_Alibaba]]（+2.1 发布章节，更新停更判断）、[[Orca]]（+Bot 群组多 Agent 同群调度）、[[SpecKit]]（+接入 Agent Teams 协作增益）、[[DeepSeekHarness]]（+Agent Teams 智能体团队协作能力）、[[Maven]]（+多模块一键生成插件）、[[SLF4J]]（+MDC 链路追踪）、[[Logback]]（+TRACE_ID 链路追踪格式）、[[检查点机制]]（+检查点瘦身三策略/并行任务检查点）、[[distributed-tracing]]（+MDC+Logback 零组件串联）、[[模型路由]]（+子代理按角色分模型路由）; 更新 [[index.md]]
- **重复处理**: 2 篇为新旧同源重复剪藏，跳编译不重建页面——① `raw/01-articles/2026-12-04 - 阿里又开源一款数据同步工具，稳定又高效，好用到爆！.md`（小哈学Java，2026-12-04）与已存在的 [[摘要-datax数据同步工具]]（2026-11-17 版）正文逐节一致，仅日期前缀不同，仅归档不重建；② `raw/01-articles/2026-12-06 - 一线大厂的Git规范.md`（苏三说技术，2026-12-06）与已存在的 [[摘要-一线大厂Git规范]]（2026-08 版）为同一篇文章，仅归档不重建
- **冲突**: [[SpringAI_Alibaba]] 页此前「停更传闻核查」结论为"进入养护模式、半年一更"，本次 2.1 正式发布（2026-11-29）证实并未停更，已在页内新增「2.1 正式发布」章节更新选型判断，保留停更传闻历史记录备查，非静默覆盖
- **去重**: [[摘要-spring-ai-alibaba-2-1发布]] 与库内 [[摘要-spring-ai-2-1-苏三解读]]/[[摘要-spring-ai-2-1发布]] 区分——后者讲 Spring AI 2.1（接模型层，Tool Call Confirmation/Responses API），本篇讲 Spring AI Alibaba 2.1（编排层，检查点/并行任务），为互补项目非重复；无独立页面的概念链接（MDC、RLM、GPL-3.0）转纯文本以消除死链，[[IntelliJ]] 改为 [[IntelliJIDEA]]（实际页面名）
- **校验**: 待阶段二归档后运行 lint
## [2026-12-09] query | 解答 T3 Code 安装目录与缓存目录迁移问题
- **输出**: 基于本机文件系统与 app.asar 内 T3CODE_HOME 环境变量实证作答；用户确认后新建 [[T3Code]] 实体页（安装结构/迁移步骤/环境变量），更新 [[index.md]]

## [2026-12-09] query | 解答 Orca 操作方法
- **输出**: 引用 [[Orca]], [[摘要-orca多agent编排桌面应用]], [[摘要-orca-bot群组工作台]]; 即时回答未保存

## [2026-12-09] query | Orca 选定 Codex 后能否再添加其他 Agent
- **输出**: 即时回答未保存（依据 [[Orca]] / [[摘要-orca-ade多agent协作]] / [[摘要-orca-多模型桌面工作台]] / [[摘要-orca多agent编排桌面应用]] / [[agent-development-environment]]，并核对本机 C:\Users\w1217\AppData\Local\Programs\orca 与 %APPDATA%\Orca 的 Agent 目录、内置 agent ID 列表与 customAgentCommand 配置项）

## [2026-12-09] query | 追问 Orca 新建 worktree 会话之间是否共享记忆
- **输出**: 即时回答未保存（依据 [[Orca]] / [[Worktree]] / [[multi-agent-collaboration]] / [[多Agent共享记忆]]，结合截图确认 leatherjacket 为 Claude 代理的 worktree 会话）

## [2026-12-09] ingest | 固化 Orca 多 Agent 三连问为 synthesis
- **变更**: 新增 [[orca-worktree多agent记忆与同步]]（追加 Agent 两条路径 + 本机 hook/agent ID 核验、六层记忆共享边界表、commit→merge 两段式同步与三个坑、事实核对表）；更新 [[index.md]]（Syntheses +1）、[[Orca]]、[[Worktree]] 反向双链
- **冲突**: 无

## [2026-12-09] query | 解答 Orca worktree 内 Codex 变更如何同步回主项目路径
- **输出**: 即时回答未保存（依据 [[Worktree]] / [[Orca]] / [[合并冲突]] / [[Git]]，给出 commit→merge 两段式同步步骤与 Orca 界面路径）

## [2026-12-09] ingest | 固化 Orca allBox 典型三问为 synthesis
- **变更**: 新增 [[orca-worktree多agent记忆与同步]]（新增 4 节：查询 / 记忆共享边界 / commit→merge 同步 / allBox 典型案例 + 四层事实核对表，冲突三条，12 条验证表）；更新 [[index.md]]（Syntheses +1）、[[Orca]]、[[Worktree]]、[[AGENTS.md]] 反向双链；补充本机 allBox 实证（两行展示、一主一 worktree、origin/master 做切点、.orca-preparing 临时态、主分支 = 原目录、新 worktree = 切出、子目录才是仓库）
- **冲突**: 无

## [2026-12-09] query | 更正 Orca Claude Chat 标签页与工作区绑定关系
- **输出**: 即时回答未保存（依据截图确认顶部 Claude Chat 底部可绑定「知识库-codex工作区 · 工作树 wgp0805/知识库」；更正前述「Chat 不绑定项目/分支」的过度简化：工作区约等于目录+分支+会话上下文，Chat 可复用已有工作树，不新建分支）
## [2026-12-09] query | 解答同一对话窗口能否给不同 Agent 派活
- **输出**: 即时回答未保存（依据 [[Orca]] / [[orca-worktree多agent记忆与同步]] / [[摘要-orca-bot群组工作台]]，结合截图与本机 app.asar 中 @all/@idle/@worktree 与 agent identity 寻址，区分普通 Chat 标签、同一工作区多 Agent 会话、Bot 群组三种形态）

## [2026-12-09] ingest | 将 Orca 对话记录存储位置与查看方式固化进实体页
- **变更**: 更新 [[Orca]]（新增"会话记录存储位置与查看方式"小节：`agent-session-domain.db`/`orchestration.db`/`chat-scratch`/底层 Codex、Claude CLI 日志路径、三种查看方式、本机 15 会话/389 条 journal_items 核验数据）；更新 [[index.md]]（更新条目 +1）；补充 [[多Agent共享记忆]] 反向双链
- **冲突**: 无

## [2026-12-09] ingest | 扩展 Orca synthesis：Chat 工作区绑定 / 同窗派活 / 移动端异地连接
- **变更**: 更新 [[orca-worktree多agent记忆与同步]]（新增第五节「顶部 Chat 标签 vs 左侧项目工作区」、第六节「同窗给不同 Agent 派活」、第七节「移动端不在同一 WiFi 能否连接」；事实核对表 +3 条）；更新 [[index.md]]、[[Orca]] 条目描述
- **冲突**: 无。更正前次「Chat 不绑定项目/分支」的过度简化——Chat 可绑定已有工作区/工作树，但不新建分支
- **校验**: 本机核验 relay 配置 `https://relay.onorca.dev`（asia-east2，约 174ms）与 `orca-e2ee-keypair.json`；程序内提示 `Use LAN (Tailscale or same Wi‑Fi) or retry Relay`

## [2026-12-09] ingest | 固化 Orca 代理（Agents）设置页与 Qoder / OpenCode 问答
- **变更**: 更新 [[orca-worktree多agent记忆与同步]]（新增第八节：设置→代理页的候选来源三层模型、Qoder 停用/卸载边界、GitHub Copilot 已安装原因、OpenCode 与 OpenCode 2 双入口核验；事实核对表 +3 条、关联连接 +[[OpenCode]]）；更新 [[Orca]]（新增「设置 → 代理（Agents）页与 Agent 候选来源」小节）；更新 [[index.md]]
- **冲突**: 无。术语边界已明确：中文界面「代理」= Agents/智能体管理页，不是网络代理；灰色 Qoder = 停用而非卸载；本机 OpenCode 与 OpenCode 2 是同一个 CLI 的两个入口，不是两个独立程序
- **校验**: 本机核验 `profile-state.db` 设置（`defaultTuiAgent=claude`、`disabledTuiAgents=["qoder-cn"]`）、`Get-Command opencode/opencode2 -All`、两个 `.cmd` 的二进制目标与 `--version`（均为 `opencode v2.5.0`）；未直接修改运行中的数据库

## [2026-12-09] ingest | 批量摄入三篇 AI 游戏与视频工作流文章
- **变更**: 新增摘要 [[摘要-novel-to-game小说改游戏skill]]、[[摘要-程序汪螺丝螺母小游戏项目]]、[[摘要-花生ai-pro百大工作流]]；新增实体 [[NovelToGame]]、[[花生AI]]；新增概念 [[盲玩验收]]、[[云端Skill]]、[[本地优先服务端校验]]、[[关卡配置数据驱动]]、[[渠道归因]]；增量更新 [[程序汪]]、[[CocosCreator]]、[[沉默王二]]、[[游戏生成]]；更新 [[index.md]]
- **冲突**: 无
- **修复**: ingest 脚本误将 wiki 页面写成 CRCRLF，已统一用二进制写回修复全部受影响页面

## [2026-12-16] query | 解答 PostgreSQL 设置主键自增的方法
- **输出**: 本地知识库无 SERIAL/IDENTITY 专页，依据 [[Sequence]]（PostgreSQL 独立序列对象与 nextval 用法）、[[PostgreSQL]]（序列可跨表共享）给出自增实现机制，并补充通用语法（SERIAL/BIGSERIAL、GENERATED AS IDENTITY、独立序列）与二者区别；即时回答未保存

## [2026-12-16] query | 追问已建表能否直接改列类型为 BIGSERIAL
- **输出**: 即时回答未保存（依据 [[Sequence]]：SERIAL/BIGSERIAL 是建表期语法糖，会同时创建序列并写默认值，已建表不能通过 `ALTER COLUMN TYPE BIGSERIAL` 补自增；给出存量表改用 `GENERATED AS IDENTITY` 或 `CREATE SEQUENCE + SET DEFAULT nextval` 两条路径，含存量数据用 `setval` 调整起点）

## [2026-12-16] ingest | 固化 PostgreSQL 主键自增查询为 synthesis
- **变更**: 新增 [[postgresql-primary-key-autoincrement]]（三种写法对照：SERIAL/BIGSERIAL、GENERATED AS IDENTITY、显式序列；存量表改造两方案；存量数据 setval 对齐；五个常见坑）；更新 [[index.md]]（Syntheses +1）；补双向链接 [[Sequence]]、[[PostgreSQL]] 反向引用
- **冲突**: 无。与既有 [[Sequence]]（序列机制）、[[摘要-mysql-primary-key-strategy]]（自增/UUID/雪花选型）为互补关系，已互链；本页补足知识库此前缺失的 PG 自增具体写法

## [2026-12-16] query | 详解 PostgreSQL 数据类型体系
- **输出**: 本地知识库无 PostgreSQL 数据类型专页，依据 [[PostgreSQL]]（数据类型丰富：ARRAY/范围/复合/JSONB）、[[JSONB]]、[[Sequence]]、[[IP地址存储]]、[[摘要-PostgreSQL-vs-MySQL]] 给出通用知识回答，覆盖数值/字符/日期时间/布尔/二进制/UUID/枚举/网络/位串/几何/JSON/数组/范围/复合/域/全文检索/伪类型及选型建议与 12 个常见坑；即时回答未保存

## [2026-12-16] ingest | 固化 PostgreSQL 数据类型详解为 concept
- **变更**: 新增 [[PG数据类型]]（分层总览：数值/字符/日期时间 timestamp vs timestamptz/布尔/二进制/UUID/枚举与域/网络 inet/位串/几何/JSON 与 JSONB/数组/范围 EXCLUDE 约束/复合/全文检索/系统伪类型；含选型速查表、12 条高频坑、知识冲突区块）；更新 [[index.md]]（Concepts +1）；补双向链接 [[PostgreSQL]]、[[JSONB]] 反向引用（两页 last_updated → 2026-12-16）
- **冲突**: 已显式标注 —— [[IP地址存储]]（MySQL 语境推荐 UNSIGNED INT/VARBINARY）vs 本页（PG 推荐内置 inet）。结论：不矛盾，MySQL 无 inet 类型才需整数模拟，PG 下 inet 换取可比较/可判网段能力；空间极敏感时整数方案仍可作替代
- **来源**: 内容为通用数据库知识（无新增 raw 素材），sources 字段仅引用已有的 PG 技术优势文章与 IP 存储文章作为背景依据

## [2026-12-17] ingest | 批量摄入 24 篇技术/Agent/数据库文章
- **变更**: 新增 24 篇来源摘要；新增实体 [[Hy-Memory]]、[[Ongrid]]、[[Demolab]]、[[MiniCPM5]]、[[Skydive]]、[[Freefall]]、[[OpenUU]]、[[OpenHands]]、[[GoogleAntigravity]]、[[ClipForge]]、[[Qmd]]；新增概念 [[双系统记忆]]、[[代码版本演进链]]、[[AIOps根因定位]]、[[多代理并行调研]]、[[端侧模型]]、[[变长字段长度设计]]、[[ComputerUse交互模式]]、[[流式屏幕共享]]、[[Java防反编译]]、[[PostgreSQL模式]]、[[知识蒸馏]]、[[CDN]]、[[SSE]]；新增综合 [[realtime-message-push-selection]]；增量更新 [[Netty]]、[[腾讯混元]]、[[MySQL]]、[[Flowable]]、[[Nginx]]、[[Mise]]、[[DeepSeek-V4.1-Flash]]、[[Orchestrator]]、[[ComputerUse]]、[[WebSocket]]、[[混合检索]]、[[知识编译]]、[[PostgreSQL]]、[[FastAPI]]、[[字节跳动]] 及 8 位作者页；更新 [[index.md]]
- **归档**: 将 24 个原文从 `raw/01-articles/` 移至 `raw/09-archive/`，文件名不变，未修改正文
- **冲突**: 无；FastAPI、PostgreSQL、Netty 等与既有页面为增量互补
