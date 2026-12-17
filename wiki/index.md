# Wiki Index

## Sources
- [[摘要-为什么越来越多人用tidb]] — 苏三：TiDB 把"分布式"从应用层收回数据库层——Region 自动分片、Raft 强一致、HTAP 双引擎，MySQL 迁移三步（3306→4000 / AUTO_RANDOM / 跨库 JOIN 直写）与 AI 慢查询分析，Kimi.ai 与 Flipkart 大规模验证
- [[摘要-datax数据同步工具]] — 小哈学Java：阿里云 DataWorks 开源版 DataX——Framework+Plugin 架构、星型数据链路、Job/Task/TaskGroup 调度，MySQL→MySQL 300 万行 42 秒同步实战与 where 增量同步
- [[摘要-sa-token-gateway-nacos鉴权实战]] — IT码徒：Sa-Token 替代 Spring Security 在 Gateway+Nacos 微服务下的极简鉴权——StpUtil.login 一行登录、SaReactorFilter 全局拦截、StpInterface+RBAC 五表精确到 path、WebFlux 三坑
- [[摘要-jd-driptable动态列表]] — 小哈学Java：京东零售 DripTable——React+JSON Schema 企业级中后台动态列表，drip-table 核心库 + generator 可视化配置，Lowcode 搭建 CMS 列表页
- [[摘要-oh-story-dsh创作插件]] — 程序员追风：DSH 社区创作插件 oh-story-dsh——小说/短剧/互动游戏/视频解说四个工作台，追踪文件管伏笔、连戏锁钉造型、沙箱试玩，产物全本地文件
- [[摘要-gpt-6-2-astra-sol发布]] — 沉默王二：GPT-6.2 Astra/Sol 发布——1.05M 上下文、AA-3D 1318 分第一、改历史丢思考块的缓存失效机制、自我改进高风险阈值与 Control Room、定价与 272K 加价线
- [[摘要-orca多agent编排桌面应用]] — 冰河：Orca 120K+ Star"Agent 会话编排层"——自动 git worktree 让并行成为默认、diff 旁批注反馈、会话存档搜索、移动端协作，4.6K 开放 issue 的风险提示
- [[摘要-为什么不能在System-Prompt里放时间戳]] — 在系统提示词或 AGENTS.md/CLAUDE.md 里放秒级时间戳会让前缀缓存失效、账单翻 10 倍；正确做法是固定内容放开头、日期按天/按月、跨天或改规则追加到对话末尾（Radix Tree 根节点 + in-history 模式）
- [[摘要-kafka42共享组]] — 锋哥讲透 Kafka 4.2：共享组 KIP-932 转正（按记录协作+30 秒锁+ACCEPT/RELEASE/REJECT/RENEW 四确认）、Streams 服务端再均衡 KIP-1071、Streams 死信 KIP-1034、锚定标点 KIP-1146、4.2.2 修复版
- [[摘要-jd-hotkey热key探测]] — 苏三拆解京东 JD-hotkey：独立 Worker 集群滑动窗口毫秒级判定热 key，推送到全部 JVM 本地缓存，"核心矛盾是探测不是缓存"，大促实测减轻 Redis 一半以上压力
- [[摘要-magpie替代cc-switch]] — 程序汪：CC Switch 写回丢配置事故复盘后转向本地 AI 网关 magpie（20K Star）——三 API 格式互转、自动路由组、账号额度五策略、会话保持四档、意图路由、写入可还原
- [[摘要-kafka消息不丢失]] — 犬小哈面试视角拆解 Kafka 消息防丢失：三端各配一手（生产端 acks=all+回调、Broker 三副本+双同步+禁脏选举、消费端手动提交），AtLeastOnce+消费端幂等是生产可用组合
- [[摘要-codex-computer-use原理]] — 沉默王二源码拆解 Codex Computer Use：cua_repl 的 js 工具脚本编排桌面动作 + 应用黑白名单 + 四级敏感动作确认 + Guardian 围栏防屏幕内容注入
- [[摘要-mybatis-plus-3515-springboot4-jackson3]] — MyBatis-Plus 3.5.15 支持 Spring Boot 4.0 和 Jackson 3.0，Starter 替换与 JSON 字段处理详解
- [[摘要-ox-alpha模型与agent面试题]] — 沉默王二介绍免费预览模型 Ox Alpha（1M 上下文/多模态），并以模型指纹、Provider 差异、降级策略等 10 道 Agent 面试题展开
- [[摘要-ruoyi-ai平台]] — 若依扩展的全栈 AI 平台，Spring Boot 3.4 + Spring AI + Langchain4j，本地 RAG/Agent Skills/流程编排
- [[摘要-多agent统一UI工具]] — AionUi 开源多 Agent 桌面应用，统一 UI 整合 OpenClaw/Claude Code/Codex 等 CLI
- [[摘要-多模型横评-evox]] — EvoX 蜂群模式 + DeepSeek V4 Flash/GLM-5.2/GPT-5.6 Sol 多模型横评
- [[摘要-手搓claude-code-面试]] — 面试视角拆解 learn-claude-code 架构，手搓类 Claude Code Agent
- [[摘要-loop-vs-prompt-engineering]] — 面试辨析 Prompt/Context/Harness/Loop Engineering 范式演进
- [[摘要-skills-vs-prompt-辨析]] — 面试辨析 Skills 与 Prompt 本质差异：沉淀/复用/进化三能力
- [[摘要-fastcode-hkuds-codebase-understanding]] — 港大 HKUDS 开源 FastCode 代码库理解框架，Scouting-First 策略
- [[摘要-rocketmq-接入ai]] — RocketMQ 5.5.0 接入 AI：LiteTopic 支撑 Multi-Agent 异步通信与会话管理
- [[摘要-try-catch-异常边界]] — try catch 放 for 内外的本质是异常边界，兼谈事务/性能三坑
- [[摘要-minio-intro]] — MinIO 对象存储介绍与 Docker 部署
- [[摘要-elasticsearch-8.10-install]] — ES 8.10 安装与安全配置详解
- [[摘要-elasticsearch-comprehensive-guide]] — ES 全景指南：从入门到原理深度解析
- [[摘要-PostgreSQL-vs-MySQL]] — PostgreSQL vs MySQL 技术对比与国产数据库选型分析
- [[摘要-vibe-engineering-era]] — AI 时代程序员焦虑与 Vibe Coding/Engineering 分水岭
- [[摘要-mysql-course]] — MySQL 完整教程（37 章，环境搭建到备份恢复）
- [[摘要-alibaba-product-manual]] — 阿里巴巴产品手册
- [[摘要-frontend-engineering]] — 前端工程化 4 小时速通
- [[摘要-microservice-governance]] — 微服务治理技术白皮书
- [[摘要-cherry-studio-knowledge-base]] — Cherry Studio + DeepSeek 搭建个人知识库
- [[摘要-java-concurrency]] — Java 并发编程手册
- [[摘要-java-mycat]] — Java 高级技术之 Mycat 中间件
- [[摘要-java-performance-tuning]] — Java 性能调优实战
- [[摘要-spring-cloud-alibaba]] — Spring Cloud Alibaba 笔记
- [[摘要-springboot3]] — Spring Boot 3 教程
- [[摘要-elasticsearch-quick-start]] — Elasticsearch 7.11 从零到一入门教程
- [[摘要-40分钟学会Codex零基础教程]] — Codex 零基础系统教程，八大核心能力全面覆盖
- [[摘要-60分钟全面掌握Claude-Code]] — Claude Code 四关系统教程，从上手到高级扩展
- [[摘要-LangChain4j-Java-AI智能体开发]] — LangChain4j 设计理念、核心架构与工程实践
- [[摘要-如何在Spring-Boot中无缝集成LangChain4j]] — Spring Boot 集成 LangChain4j Starter 实践
- [[摘要-LangChain4j入门指南-苏三]] — LangChain4j 零基础入门：七大组件、Spring Boot 实战、优缺点与 Spring AI 对比
- [[摘要-6条Claude-Code实践经验与思考]] — Claude Code 六条实践经验与 AI Coding 范式思考
- [[摘要-欢迎]] — Obsidian 仓库的入门欢迎笔记
- [[摘要-域名]] — 阿里云和 CloudFlare 域名解析过程
- [[摘要-追番]] — 个人动漫追番记录列表
- [[摘要-curl详解]] — curl 命令行工具全面使用指南
- [[摘要-git常用命令]] — Git 版本控制常用命令总结
- [[摘要-git推送远程方法]] — Git 远程仓库操作及多仓库推送
- [[摘要-git-撤回已push代码]] - Git 撤回已 Push 代码的四种方法对比（revert/新建分支/reset+force push）
- [[摘要-nginx配置]] — Nginx 配置全面详解
- [[摘要-Liunx常用命令]] — Linux 常用命令速查
- [[摘要-liunx命令总结]] — Linux 600 条命令分类总结
- [[摘要-vim命令大全]] — Vim 编辑器全面命令参考
- [[摘要-服务器部署纯静态网站]] — 使用宝塔面板和 Nginx 部署静态网站
- [[摘要-服务器上搭建git]] — CentOS 搭建私有 Git 服务器
- [[摘要-过滤器Filter与拦截器Interceptor的区别]] — Filter 与 Interceptor 对比分析
- [[摘要-理解JavaScript的async-await]] — JavaScript async/await 运作机制
- [[摘要-理解Spring中的ApplicationListener与ApplicationRunner区别]] — Spring 事件监听与启动任务对比
- [[摘要-软件开发事故级别分类]] — P0-PX 事故级别分类标准
- [[摘要-若依项目使用mybatis切换mybatis-plus导致PageHelper失效的问题]] — MyBatis 切 MyBatis-Plus 分页失效解决
- [[摘要-使用Docker在Windows上部署独立MySQL]] — Docker 部署 MySQL 8.0
- [[摘要-使用n8n搭建Agent项目笔记]] — n8n AI 工作流搭建
- [[摘要-用Qoder提交PaiAgent到GitHub]] — Qoder CLI 节点配置和页面美化
- [[摘要-用Qoder搭建PaiAgent项目脚手架]] — Qoder Quest Mode 搭建项目
- [[摘要-重复提交问题]] — Java 表单重复提交解决方案
- [[摘要-总结一次线上事故的惨痛教训]] — P0 事故教训反思
- [[摘要-CompletableFuture的使用]] — Java 8 CompletableFuture 详解
- [[摘要-Docker-window环境下部署RocketMq]] — Docker 部署 RocketMQ
- [[摘要-docker安装及使用-windows环境]] — Windows Docker Desktop 安装指南
- [[摘要-docker部署nacos]] — Docker 部署 Nacos
- [[摘要-Docker部署Redis全攻略]] — Docker 部署 Redis
- [[摘要-freemaker常用语法]] — FreeMarker 模板引擎语法总结
- [[摘要-FTPClient上传和下载]] — FTP 递归上传下载
- [[摘要-hexo博客部署到自己的服务器]] — Hexo 博客迁移到自建服务器
- [[摘要-HttpClient的简单使用]] — HttpURLConnection 封装工具类
- [[摘要-httpUtils]] — HTTP 请求工具类
- [[摘要-idea的特殊用法及远程DEBUG的方法]] — IDEA 远程调试配置
- [[摘要-idea控制台输出中文乱码]] — IDEA 中文乱码解决方案
- [[摘要-idea链接svn报错]] — IDEA SVN SSL 证书错误
- [[摘要-IDEA使用Git提交报错]] — IDEA Git askpass 错误
- [[摘要-java8新特性详解]] — Java 8 新特性参考索引
- [[摘要-Java接口中的Default方法及其意义]] — 接口 Default 方法详解
- [[摘要-java时间的比较]] — Java 时间比较方法
- [[摘要-jdk8-LocalDateTime时间戳转换]] — LocalDateTime 与时间戳互转
- [[摘要-jsonpath解析复杂json]] — JSONPath 解析实战
- [[摘要-jvm参数解释]] — JVM 核心参数详解
- [[摘要-lambda表达式简单解析]] — Lambda 表达式与方法引用
- [[摘要-liunx查找文件内的关键字]] — Linux 文件关键字查找
- [[摘要-liunx挂载硬盘]] — Linux 挂载新硬盘流程
- [[摘要-liunx链接Ftp和Sftp]] — Linux FTP/SFTP 远程连接
- [[摘要-MessageDigest简介及应用]] — Java 消息摘要算法
- [[摘要-mysql查询时间段数据]] — MySQL 时间段查询 SQL
- [[摘要-mysql查询cpu占用过高的方法]] — MySQL CPU 过高排查
- [[摘要-mysql关键字explain解析]] — MySQL EXPLAIN 执行计划
- [[摘要-pmhub微服务学习]] — PmHub 微服务项目学习路线
- [[摘要-sgzj]] — 个人技术博客创建随笔
- [[摘要-spring框架中的事务管理]] — Spring @Transactional 详解
- [[摘要-SpringBoot-Aop的使用]] — Spring Boot AOP 编程
- [[摘要-SpringBoot接收参数的几种常用方式]] — Spring Boot 参数接收方式
- [[摘要-SpringBoot优雅的加载配置文件的几种方式]] — Spring Boot 配置加载
- [[摘要-spring-mybatis-plus-sqlsession-reuse]] — Spring 事务下 MyBatis-Plus SqlSession 复用与缓存机制详解
- [[摘要-springboot整合mybatisPlus]] — Spring Boot 整合 MyBatis-Plus
- [[摘要-springboot整合redis]] — Spring Boot 整合 Redis
- [[摘要-springboot整合RocketMq]] — Spring Boot 整合 RocketMQ
- [[摘要-SpringBoot整合SpringSecurity及框架的简单使用]] — Spring Boot 整合 Spring Security
- [[摘要-Steam的简单操作]] — Java Stream API 详解
- [[摘要-trunc函数用法]] — Oracle TRUNC 函数用法
- [[摘要-VMware17-安装ubuntu]] — VMware 17 安装 Ubuntu
- [[摘要-VUE3基础-async-await]] — Vue 3 中 async/await 基础
- [[摘要-wgp-vue管理系统]] — 从零搭建 Vue 管理系统
- [[摘要-windows系统释放休眠文件和保留空间占用的硬盘空间]] — Windows 释放硬盘空间
- [[摘要-Orcale表锁解决方法]] — Oracle 表锁定位与解锁
- [[摘要-orcale查看索引状态]] — Oracle 索引状态查看
- [[摘要-orcale常用的查询资源的方法]] — Oracle DBA 运维查询
- [[摘要-Orcale创建用户和表空间授权过程]] — Oracle 用户与表空间创建
- [[摘要-推荐deepseek-v4-编程神器]] — 基于 DeepSeek V4 的终端编程智能体 DeepSeek TUI
- [[摘要-skill-creator-guide]] — Claude Code skill-creator 元技能使用与优化指南
- [[摘要-bytedance-mq-design]] — 字节跳动系统设计面试题：从零设计百亿级消息队列
- [[摘要-为什么Claude-Code不用RAG检索代码]] — Claude Code 用 Agentic Search 替代 RAG 的原因与实证
- [[摘要-token-redis-interview]] — JWT 无状态认证与 Token 存 Redis 的合理性分析
- [[摘要-jwt-双token续签设计]] — 从根本矛盾讲清双 Token、Refresh Token Rotation 与并发刷新坑
- [[摘要-springboot4-security7-vue3-best-practice]] — SpringBoot 4 + Spring Security 7 + Vue3 前后端分离项目最佳实践
- [[摘要-prevent-duplicate-order]] — 高并发下防止重复提交订单的多层次防护方案
- [[摘要-java-generics-explained]] — Java 泛型的概念、好处和使用方法详解
- [[摘要-claude-code-springboot-skills]] — 4个Spring生态专属AI Skill开源项目实战解析
- [[摘要-jenkins]] — Jenkins + GitLab + Maven 自动化部署配置全流程
- [[摘要-spring-ai]] — Spring AI 框架完整教程（ChatClient/Function Calling/RAG）
- [[摘要-spring-security]] — Spring Security 完整教程（OAuth2/前后端分离/授权）
- [[摘要-maven]] — Maven 项目构建与依赖管理完整教程
- [[摘要-java-ai-langchain4j]] — LangChain4j 实战项目教程（MCP/Guardrail/SSE）
- [[摘要-rabbitmq-idempotency]] — RabbitMQ 防重复消费的5种幂等方案
- [[摘要-springboot-startup-flow]] — Spring Boot 内部启动流程7个核心步骤
- [[摘要-sharding-database-table]] — 分库分表原理、坑点与落地实践
- [[摘要-singleton-pattern]] — 单例模式5种写法与线程安全
- [[摘要-spring-design-patterns]] — Spring 框架中使用的9种设计模式详解
- [[摘要-anthropic-engineer-skills]] — Anthropic 工程师分享的 Claude Code Skills 9 类分类法与设计经验
- [[摘要-字节面试官什么是RAG为什么需要RAG]] — 字节面试视角下的 RAG 深度解析：四大硬伤、核心流程、选型对比与前沿演进

- [[摘要-ECC使用教程]] — ECC v1.10.0+ 全方位教程：47+ Agent/Skill/Hook/Continuous Learning
- [[摘要-同事一个比喻，让我搞懂了Docker和k8s的核心概念]] — Docker 镜像/容器/Pod/K8s 核心概念比喻式讲解
- [[摘要-Ollama+DeepSeek本地部署]] — Ollama 安装与 DeepSeek-R1 本地部署教程
- [[摘要-claude-code-plugins-official]] — Anthropic 官方 Claude Code 插件应用商店开源详解
- [[摘要-把Codex用到极致]] — Codex 从编程 Agent 进化为电脑工作系统的三大支柱
- [[摘要-java-stack-skills-guide]] — Java 全栈开发 Skills 生态综述（Redis/前端/多 Agent 协作）
- [[摘要-再见吧-codex]] — Codex 高效使用七步工作流与方法论
- [[摘要-AI-agent工具应该怎么使用]] — Codex 9 条实战使用技巧与 AI Agent 工具最佳实践
- [[摘要-java-ai框架选型指南-2026]] — 2026年Java AI框架选型指南，六大框架全面对比
- [[摘要-全链路灰度发布-8步实战教程]] — Spring Cloud Alibaba 全链路灰度发布8步实战教程
- [[摘要-Spring-Boot-URule-规则引擎]] — Spring Boot 集成 URule 实现可视化规则引擎
- [[摘要-最强AI设计智能体Lovart入门教程]] — Lovart/星流 AI 设计智能体零基础入门教程
- [[摘要-mimo-code发布]] — 小米 MiMo Code 0.1 发布与 Harness 架构深度解析
- [[摘要-用Codex制作仙侠塔防游戏]] — 利用 Codex + GPT-image-2 + Godot 4 制作仙侠塔防游戏全流程
- [[摘要-codex必装skill推荐]] — 8 个推荐的 Codex Skill：浏览器控制、内容读取、去 AI 味、PPT 生成等
- [[摘要-AI中转站盈利与风险分析]] — AI 中转站运作模式、盈利方式与法律风险分析
- [[摘要-用Codex制作中国风文字冒险游戏]] — 利用 DeepSeek + GPT-image-2 + Ren'Py 制作中国风文字冒险游戏
- [[摘要-OpenClaw小龙虾教程汇总]] — OpenClaw（小龙虾）全方位教程合集：部署、微信接入、实战案例
- [[摘要-GPT-image-2儿童画风玩法]] — GPT-image-2 儿童画风新玩法：万物皆可童画
- [[摘要-GPT-image-2服装设计玩法]] — GPT-image-2 以万物为灵感设计服装的新玩法
- [[摘要-HermesAgent小白入门指南]] — Hermes Agent 完整入门指南：安装、配置、使用、进阶
- [[摘要-Obsidian保姆级入门教程]] — Obsidian 知识管理工具入门教程：安装、插件、同步、图床
- [[摘要-ClaudeSkills保姆级教程]] — Claude Skills 完整教程：概念、原理、安装、实战、安全
- [[摘要-ClaudeCode小白入门教程]] — Claude Code 小白入门教程：概念、安装、使用
- [[摘要-Codex保姆级入门教程]] — Codex 保姆级入门教程：概念、安装、使用、最新版本
- [[摘要-Docker部署OmnoBox]] — Docker 一键部署 OmnoBox 爬虫管理工具
- [[摘要-AgentScopeJava2.0发布]] — AgentScope Java 2.0 发布：企业级分布式智能体框架
- [[摘要-AgentScope入门指南]] — 苏三撰写的 AgentScope-Java 入门实战指南
- [[摘要-OpenSpec规范驱动AI编程框架]] — OpenSpec 规范驱动 AI 编程框架介绍与使用教程
- [[摘要-claude-code-setup-plugin]] — Anthropic 官方一键自动化配置插件 claude-code-setup 详解
- [[摘要-claude-code-best-practice]] — GitHub 57k+ Star 的 Claude Code 最佳实践仓库全景解析
- [[摘要-spring-boot-4.1-发布]] — Spring Boot 4.1.0 新特性详解（gRPC/SSRF/懒加载/RedisListener）
- [[摘要-superpowers-openspec-speckit对比]] — Superpowers / OpenSpec / Spec-Kit 三方对比与组合实践
- [[摘要-superpowers到底是什么]] — Superpowers 深度解读：14 Skill、五阶段流程、底层机制
- [[摘要-程序员AI画图技巧]] — 程序员 4 种 AI 文本绘图技巧（文本语言/Canvas/SVG/draw.io）
- [[摘要-claude-code-best-practice-苏三视角]] — claude-code-best-practice 仓库的实战技巧深读（40% 上下文/Plan-Execute 分离/Hook 强制纪律）
- [[摘要-ECC-OpenCode-使用指南]] — ECC + OpenCode 完整使用指南：三种安装方式对比与核心工作流
- [[摘要-mybatis-plus-12-optimization-tips]] — MyBatis Plus 12 个性能优化技巧
- [[摘要-ai-agent-抓包协作]] — AI Agent 逆向破解场景下的抓包软件协作提问
- [[摘要-Spring-Cloud-Gateway-War-Tomcat]] — Spring Cloud Gateway War 包部署外置 Tomcat 改造方案与评估
- [[摘要-Claude-Code-Workflows-vs-MetaSKILL]] — Claude Code Dynamic Workflows 与 OpenClaw.NET MetaSKILL 编排范式对比
- [[摘要-Spring-Boot-to-Solon-注解迁移]] — Spring Boot 到 Solon 框架注解迁移实战指南
- [[摘要-codex-vs-claude-code-对比]] — 2026-06 Codex vs Claude Code 全面对比（Harness/基准/Token/功能）
- [[摘要-fastapi-入门教程]] — FastAPI 高性能 Python Web 框架入门（Java 开发者视角）
- [[摘要-国产大模型实战横评]] — DeepSeek V4 Pro/Kimi 2.7/MiniMax M3 真实场景横评
- [[摘要-二维码扫码登录原理]] — 抖音/阿里大厂面试题：QR 码扫码登录完整流程
- [[摘要-doubao-seed2-1-pro-douyin]] — 秋芝2046 对豆包 Seed2.1 Pro 的办公 Agent、前端生成与多工具调用实测
- [[摘要-reader-filterreader-pushbackreader源码]] — JDK8 Reader/FilterReader/PushbackReader 字符流源码解读
- [[摘要-casebook-ai-native-testcase-workflow]] — Casebook 面向 AI Agent 的测试用例工程化工作流
- [[摘要-langchain4j-langgraph4j-comparison]] — LangChain4j 与 LangGraph4j 的能力接入层/流程编排层对比
- [[摘要-step-3-7-flash-agent横评]] — Step 3.7 Flash、DeepSeek、Gemini、Qwen 在真实 Agent 任务中的横评
- [[摘要-claude-code-learning-roadmap]] — Claude Code 从日常使用到 Subagents/MCP 自动化流水线的学习路线
- [[摘要-多模态大模型横评-苏三]] — Step 3.7 Flash / MiniMax M3 / Qwen3.6-flash 在流程图与发票场景下的多模态横评
- [[摘要-easy-rules-规则引擎]] — 用轻量级 Java 规则引擎 Easy Rules 干掉 if...else 的完整讲解
- [[摘要-沉默王二-claude-code-底层深扒]] — 沉默王二从源码层面深扒 Claude Code 底层架构（Query Loop / StreamingToolExecutor / 7 级权限模式）
- [[摘要-codex-obsidian-自生长知识库]] — Xuan_酱 用 Codex + Obsidian 搭建 Karpathy 同款自生长知识库教程
- [[摘要-solon-chatmodel-java-llm]] — Solon 4.0 ChatModel 统一 LLM 客户端，方言模式与对话记忆
- [[摘要-ai-agent-day10-tool-pipeline]] — AI Agent 工具流水线编排、异步任务队列与分布式配套
- [[摘要-loop-engineering-guide]] — Loop 循环工程三文件驱动 AI Agent 自动化循环方法论
- [[摘要-spring-ai-2-agent-tips]] — Spring AI 2.0 开发 Agent 的九条实战经验
- [[摘要-构建你的第一个Tool-Agent-从零理解ReAct循环]] — LangGraph ReAct 循环手写实现与 create_react_agent 内部原理
- [[摘要-ai大模型学习路线]] — 冰河撰写的 AI 五关递进学习路线（提示词→RAG→Function Call→Agent→微调）
- [[摘要-maven-4-重构]] — Maven 4 核心架构变化与 POM 4.1.0 新特性详解
- [[摘要-codex-97percent-技巧]] — 苏三整理 Codex 从基础到进阶的 10 条实用技巧
- [[摘要-为什么越来越多人用Sa-Token]] — Sa-Token 权限认证框架深度解析，对比 Spring Security
- [[摘要-4种消息队列如何选型]] — Kafka/RabbitMQ/RocketMQ/ActiveMQ 四种消息队列全面对比与选型指南
- [[摘要-transformer-训练微调范式]] — Transformer 架构与训练-微调范式（自注意力/QKV/SFT/RLHF/PEFT/LoRA）系统讲解
- [[摘要-gateway网关]] — Gateway 网关五大作用与 Spring Cloud Gateway 实战
- [[摘要-agent-tools-workflow区别]] — Tools/Workflow/Agent 三者层级递进关系与选型
- [[摘要-无人图书柜项目]] — 程序汪 6 万无人图书柜项目（RFID+MQTT+Codex）
- [[摘要-powerjob-分布式任务调度]] — PowerJob 分布式任务调度框架：无锁化设计/DAG工作流/四种执行模式
- [[摘要-双亲委派模型]] — Java 双亲委派模型：类加载器层次/委派流程/三次破坏（SPI/Tomcat/OSGi）
- [[摘要-aot-vs-jit编译]] — AOT 与 JIT 编译对比：构建时 vs 运行时/启动速度 vs 峰值性能
- [[摘要-springboot脚手架搭建]] — SpringBoot 脚手架搭建：全局异常处理/日志AOP/跨域/Swagger/统一响应体
- [[摘要-springboot3.2-graalvm上手]] — SpringBoot 3.2+JDK 21+GraalVM Native Image 性能对比（vs Golang/Rust）
- [[摘要-logback-vs-log4j2]] — logback vs log4j2 性能对比：log4j2 性能是 logback 的两倍
- [[摘要-ponytail-ai减代码]] — Ponytail 开源 AI Agent 技能，让 AI 少写废代码（20.9k Star）
- [[摘要-gsd-core-ai工作流]] — GSD Core 开源 AI 编码工作流项目，规格驱动开发（2.3k Star）

- [[摘要-spec-superflow-融合工作流]] — spec-superflow：融合 OpenSpec 与 Superpowers 的自动化工作流插件
- [[摘要-spec-superflow-融合工作流-源码级详解]] — spec-superflow 源码级融合详解：8 状态机 + contract-builder 桥接层 + 17 平台分发
- [[摘要-claude-code-best-practice-最新版]] — Claude Code 最佳实践最新整理：CLAUDE.md/工作流/调试/上下文/Subagents/Skills 等 13 模块
- [[摘要-spring-ai-2-对话记忆实战]] — Spring AI 2.0 三步搭建带 Redis 对话记忆的 AI 聊天服务
- [[摘要-spring-ai-2-vs-alibaba选型]] — Spring AI 2.0 vs Spring AI Alibaba 全面对比与组合选型
- [[摘要-开源诗词数据集poetry_dataset]] — poetry_dataset 开源诗词训练数据集与 Mac 本地 LoRA 微调全方案（Qwen2.5 + MLX + shi-ci.cn）

- [[摘要-多Agent协作开发框架]] — 多 Agent 协作框架方法论：Planner/Coder/Reviewer 三角色 + 文件交接 + 防包容
	- [[摘要-architecture-diagram-generator]] — Cocoon AI 团队开源的 Claude AI 架构图生成 Skill，用人话描述系统架构生成 HTML 架构图
- [[摘要-claude-code-实战防搞炸]] — 程序汪分享的 Claude Code 实战经验，CLAUDE.md/权限/验证三位一体防项目搞炸
- [[摘要-shadcn-ui介绍]] — shadcn/ui 新一代 UI 库介绍：开放代码、源码级可控、AI 友好
- [[摘要-LangChain与LangGraph对比]] — LangChain 与 LangGraph 核心差异与落地选型全解析
- [[摘要-SolonAI-ReActAgent智能客服]] — Solon AI ReActAgent 落地智能客服工单处理实战
- [[摘要-ShadcnUI构建Java桌面应用]] — JxBrowser + React + shadcn/ui 构建 Java 桌面应用
- [[摘要-RAG-KAG双引擎知识库系统]] — RAG + KAG 双引擎企业级知识库系统完整方案
- [[摘要-kaku-ai-terminal]] — Kaku AI 终端：Rust+WezTerm 定制，Claude Code+Codex 双面板对决
- [[摘要-springboot-电子文件签字盖章系统]] — SpringBoot 实现电子文件在线签字盖章系统，基于 PageOffice + MobOffice 的 OA 文档流转
- [[摘要-从-vibe-coding-到-spec-coding]] — Trellis 将规范、任务、会话记忆串为项目级 AI 工作流的实践总结
- [[摘要-codex-从原理到-java落地]] — Codex 在 Java 项目的任务拆分、验证与质量边界实践
- [[摘要-trellis使用手册]] — Trellis 的安装、结构、任务生命周期与 Codex 接入说明
- [[摘要-aliyun-llms-txt]] — 阿里云全面上线 llms.txt 结构化索引，AI Agent 三步导航消费 300+ 云产品文档
- [[摘要-spring-why-abandon-feign]] — Spring Framework 6 @HttpExchange 与 Feign 深度对比
- [[摘要-rag-api-call]] — 通义千问 API 调用与 RAG 问答链完整搭建
- [[摘要-ai-agent-cognitive-navigation]] — Agent 运行时认知导航健康诊断框架
- [[摘要-sso-single-sign-on]] — 企业多系统身份认证演进：从 Session 到 SSO（CAS 协议）实现原理
- [[摘要-mysql-primary-key-strategy]] — MySQL 主键策略对比：自增 ID、UUID、雪花算法的 InnoDB 索引效率分析
- [[摘要-loop-engineering-pitfalls]] — Loop Engineering 生产环境五大坑：硬隔离/原样转发/停止规则/状态落地/目标可验证
- [[摘要-markamd-rust-markdown-ai]] — marka.md：Rust+Tauri 轻量 Markdown 编辑器，专为 AI 上下文打包设计
- [[摘要-codegraph-mcp-gateway]] — Docker 部署 CodeGraph 多项目统一 MCP 网关，一个容器一个端口访问多个代码仓库
- [[摘要-codegraph-deep-dive]] — 苏三全面介绍 CodeGraph：tree-sitter 构建代码知识图谱，工具调用直降 71%
- [[摘要-codegraph-deep-dive]] — 苏三全面介绍 CodeGraph：tree-sitter 构建代码知识图谱，工具调用直降 71%
- [[摘要-claude-code-statusline]] — ccstatusline 与 claude-hud 两款开源 Claude Code 状态栏工具介绍
- [[摘要-apache-pdfbox]] — Apache PDFBox 开源 Java PDF 处理库全解析（Apache 2.0 协议/双层架构/核心操作）
- [[摘要-spring-cloud-stream-rocketmq]] — Spring Cloud Stream 与 RocketMQ 整合完全指南（函数式模型/事务消息/顺序消息/死信队列）
- [[摘要-dataway-dataql]] — Dataway 基于 DataQL 的零代码接口配置工具介绍
- [[摘要-minio-rustfs]] — MinIO 社区版闭源与 RustFS 国产替代方案分析
- [[摘要-skywalking-install]] — SkyWalking 9.3.0 + ES 8.5.1 二进制安装教程
- [[摘要-agent-engineering]] — Agent 工程选型、五大工作流与自主智能体架构完整论证
- [[摘要-hermes-agent-complete-guide]] — Hermes Agent 从安装配置到多 Agent 协作完全指南

- [[摘要-从winforms到vue-ds-ui-gui框架]] — 从 WinForms 到 Vue：ds-ui 专业 GUI 框架的理念与实践
- [[摘要-skywalking-docker-compose-install]] — Docker Compose 部署 SkyWalking 9.3.0 + ES 8.4.2
- [[摘要-为什么越来越多人用Nacos]] — 从 Eureka 到 Nacos：注册中心+配置中心一体化、AP/CP 双模、Distro 协议、长轮询、2.0 性能 10 倍、3.0 AI Registry
- [[摘要-dyad-ai全栈构建器]] — Dyad 本地 AI 全栈应用构建器介绍（21k Star）
- [[摘要-胖虎-skill教程]] — 胖虎 Skill 编写实战教程，最接地气的 Skill 入门指南
- [[摘要-jeandle-llvm-jit编译器]] — 蚂蚁集团开源 Jeandle，基于 LLVM 的 JVM JIT 编译器
- [[摘要-分库分表六大痛点]] — 分库分表六大痛点与主流解法详解
- [[摘要-分库分表分页查询]] — 分库分表后分页查询4种方案详解

- [[摘要-生产级Agent设计]] — 生产级 Agent 设计的 11 个核心工程问题，涵盖上下文压缩、记忆系统、指数退避重试、渐进式披露等
- [[摘要-程序汪-肉鸽小游戏二期]] — 程序汪分享的街机H5肉鸽小游戏二期项目案例（4万/20天/2人/Cocos Creator）

- [[摘要-skywalking-java-agent-使用]] — SkyWalking Java Agent 安装配置与 Web 界面详解
- [[摘要-druid-连接池极致优化]] — Druid 连接池极致优化策略（参数调优/监控/安全/泄漏检测）
- [[摘要-springboot-onlyoffice-在线编辑]] — Spring Boot 集成 OnlyOffice 实现在线 Word 编辑
- [[摘要-mattpocock-skills]] — Matt Pocock 的 AI 编码 skill 集合设计哲学：把 skill 当纪律，不当框架
- [[摘要-superpowers-grill-me怎么选]] — grill-me（编码前需求澄清）与 superpowers（编码中方法论）的定位对比与组合工作流
- [[摘要-springboot4-模块化架构]] — Spring Boot 4 模块化架构，将单体自动配置包拆分为独立模块
- [[摘要-spring-boot-4-0-removes-undertow]] — Spring Boot 4.0 因 Servlet 6.1 不兼容移除 Undertow 支持的原因与迁移方案
- [[摘要-agentbro-skill-management]] — AgentBro 多 Agent Skill 治理工具，中心库唯一事实源 + 技能包开关 + 扫描接管存量 + 远程管理完整闭环
- [[摘要-matt-openspec配合开发教程]] — Matt Pocock Skills 与 OpenSpec 配合开发完整教程：三个核心问题解答（流程/对比/穿插方式）

- [[摘要-写好提示词的三大原则]] — 高质量提示词三大原则：简洁、框架、迭代
- [[摘要-前端转全栈-36行规则]] — 前端用 36 行规则文件约束 AI，成功交付 Java 后端模块
- [[摘要-Docker部署Keycloak]] — Docker 部署 Keycloak 企业级身份认证平台完整指南
- [[摘要-HermesAgent-0基础教程]] — 秋芝2046 的 Hermes Agent 零基础新手教程
- [[摘要-spring-boot-json-security]] — Spring Boot 中 JSON 库安全性排行与选型推荐
- [[摘要-book-to-skill]] — book-to-skill 把整本书「预编译」成按需加载的结构化 Skill
- [[摘要-deepseek-v4-flash发布]] — DeepSeek V4-Flash 正式版仅重训后训练即以下克上，Agent 能力反超 Pro 预览
- [[摘要-embabel]] — Spring 之父 Rod Johnson 发布企业 AI Agent 框架 Embabel，GOAP 确定性规划
- [[摘要-okf]] — Google OKF 知识标准：Agent 时代的知识格式与可信度治理
- [[摘要-mcp-v5-openclaw-net]] — MCP 第五版无状态化与 OpenClaw.NET 的 MCP 生态编排层
- [[摘要-推荐5个AI-Agent项目]] — 苏三推荐的 5 个 Java 技术栈 AI Agent 实战项目（RAG/KAG/Function Calling/MCP）
- [[摘要-一线大厂Git规范]] — 大厂 Git 规范全景：三种分支模型、Conventional Commits、Commitlint+Husky、Tag 管理
- [[摘要-用好Agent四招]] — 秋芝2046 的 Agent 四类任务分类法（检查/梳理/执行/观察），以 DuMate 为例落地
- [[摘要-opencode-架构演进剖析]] — OpenCode 2.0 渐进式重构（v1.17→v1.18）：插件 API、Skill 系统、Desktop v1→v2
- [[摘要-deepseek-harness内测]] — DeepSeek Harness 内测与 Agent 工程化面试题深度解析
- [[摘要-携程二面-熔断]] — 携程面试题：熔断机制、三态状态机、Sentinel/Hystrix/Resilience4j 对比与雪崩效应
- [[摘要-为什么Skill才是未来的资产]] — Agent（执行系统）/Skill（专业知识层）/Prompt（一次性指令）三角色定位，Skill 才是未来可增值的资产
- [[摘要-通用万能Prompt模板]] — 基于定角色/明任务/给素材三大原则的 4 种场景通用 Prompt 模板
- [[摘要-提示词三大原则-定角色明任务给素材]] — 高质量 Prompt 结构化三大原则：定角色、明任务、给素材
- [[摘要-java-boolean-is-naming-pitfall]] — Java 布尔属性 is 命名序列化大坑：DBA 规范与 JavaBean 规范冲突
- [[摘要-java-boolean-is-serialization-pitfall]] — Java 布尔类型 is 命名导致序列化字段丢失 is 前缀的陷阱
- [[摘要-pi-agent-core-principles]] — pi-agent 智能体核心原理：Agent = 大模型 + 工具集 + 执行循环
- [[摘要-pi-agent-production-guide]] — pi-agent 从 Demo 到生产落地三大核心难题与解决方案
- [[摘要-高并发短链接系统设计]] - 高并发短链接系统设计面试题：发号器+Base62、读多写少缓存架构、301/302 重定向
- [[摘要-为什么越来越多人使用Flowable]] — Flowable 开源 Java 工作流引擎深度解析，对比 Activiti/Camunda/jBPM
- [[摘要-微服务架构-进程间通信]] — 《微服务架构设计模式》第三章：IPC 同步 RPC 与异步消息、API 治理、事务性发件箱
- [[摘要-langchain-rag构建知识库-理论]] — LangChain RAG 构建知识库理论篇：Loader/Splitter/Embeddings/VectorStore/Retriever 五件套，MinerU 解析 PDF
- [[摘要-千万级大表新增字段方案]] — 千万级 MySQL 大表新增字段 6 种方案对比（Online DDL/停机/PT-OSC/双写/gh-ost/分区滑动窗口）
- [[摘要-企业智能招聘系统]] — 苏三企业级 AI 智能招聘系统（7微服务+11AI Agent+AgentScope 2.0 多智能体编排+Spring Boot 4.1+Java 25 虚拟线程）
- [[摘要-阿里开源qianwen-ai-skill项目]] — 阿里开源 qianwen-ai Agent 原生多模态 Skill 项目，8 技能一行命令接入 Claude Code
- [[摘要-优雅使用Enum提升SpringBoot配置管理效率]] — Spring Boot 中 Enum + @ConfigurationProperties 实现类型安全的配置管理实战
- [[摘要-人类智力基线与2张显卡]] — 2× RTX 5090 + Qwen3.8-27B + DeepSeek Harness = 完全本地、完全私有、完全免费的 AI Agent 工作站
- [[摘要-冷备暖备热备]] — 面试视角拆解冷备/暖备/热备：备机状态/数据同步/RTO/RPO/成本五维对比与选型
- [[摘要-为什么越来越多人用kkFileView]] — kkFileView 文件在线预览方案解析：SpringBoot+LibreOffice+100+格式+Docker 部署
- [[摘要-deepseek-harness命令大全]] — DeepSeek Harness 的 dsh 命令完整速查：profile/插件/配置/参数顺序铁律
- [[摘要-为什么越来越多人用FastMCP]] — FastMCP 占 MCP 服务器 70% 份额，Python 装饰器封装 MCP 协议，从原型到生产全覆盖
- [[摘要-AMH-ams3-s3cmd报错]] — AMH ams3 + s3cmd 2.2.0 在 Python 3.13 报错排查记录
- [[摘要-用户态内核态切换]] — 用户态/内核态面试题：Ring 0/Ring 3 特权级、三种切换方式、切换成本与减少系统调用实践
- [[摘要-秒杀系统防刷分层体系]] — 秒杀防刷七层分层体系：目标"让黄牛这一单不赚钱"，反直觉的是技术含量最低的几层效果最好
- [[摘要-deepseek-harness必装10个插件-程序汪]] — 程序汪盘点 DeepSeek Harness 必装 10 插件（ModLens/web-ui/better-sidebar/TUI/desktop/at-file/agent-teams/plan-execute/context-doctor/reverse-skill）
- [[摘要-workbuddy保姆级入门教程-苏三]] — 苏三撰写的 WorkBuddy 国产桌面 AI 应用保姆级入门教程（安装/设置/实战/进阶四步）
- [[摘要-大厂争相开源harness背后的商业阳谋]] — OpenAI/DeepSeek 开源 Harness，AI 竞争从模型层转向框架层
- [[摘要-对抗ai讨好型人格的双向钢人论证]] — 钢人论证对抗 AI 谄媚偏差（Sycophancy），双向对称对抗迫使模型中立
- [[摘要-手把手搭建ai报价工作台]] — 用 AI 搭建无代码产品报价工作台，替代手工查表算价
- [[摘要-deepseek多模态模型上线]] — DeepSeek-V4-Flash-Vision-Exp 多模态模型上线，补齐视觉短板
- [[摘要-chatgpt青少年版的产品难题]] — ChatGPT for Teens 年龄验证与策略路由的产品难题
- [[摘要-宠物照护agent的记忆设计]] — AI Agent 分层记忆模型设计，宠物照护场景的短期/长期/情景记忆
- [[摘要-ai视频工具出海潮]] — 腾讯/字节/来画 AI 视频工具出海竞争（OiiOii/小云雀/OnSolo）
- [[摘要-劝退客户做知识库的案例]] — FDE 需求诊断，20万份文档知识库项目劝退案例
- [[摘要-可回滚的数据清洗规则]] — AI 项目数据清洗规则应版本化、可回滚、可审计
- [[摘要-langchain实现naiverag]] — LangChain + ChromaDB 实现 NaiveRAG 朴素向量检索生成教程
- [[摘要-阿里开源agent项目]] — 阿里开源 Open Code Review Agent 项目，自动化代码审查
- [[摘要-复杂agent的四大体系]] — 复杂 Agent 的执行/反馈/协作/记忆四大体系设计
- [[摘要-动物医院的rag落地路径]] — RAG 在动物医院的落地路径，垂直场景的知识工程
- [[摘要-对话claude-code之父boris-cherny]] — Boris Cherny YC 对谈：Product Overhang、Unhobbling、删除80% System Prompt
- [[摘要-代码能力争夺的本质]] — 前沿大模型拼代码的本质是争夺自动化研发能力和下一代模型创造权
- [[摘要-socks5代理认证兼容性问题]] — SOCKS5 代理在 requests 可用但 aiohttp/httpx 报 407 的兼容性问题
- [[摘要-ai时代的cms设计]] — AI 时代 CMS 设计：内容身份、版本、审核与数据回流（AI短剧+教育）
- [[摘要-agent产品的执行责任表]] — DeepSeek Harness 执行责任表：审批设计、权限策略、可追溯性
- [[摘要-codex-windows沙箱机制]] — Codex Windows 平台 elevated sandbox 机制：write-restricted token + 防火墙
- [[摘要-拼多多二面-es-vs-mysql]] — 拼多多二面视角：ES 倒排索引 vs MySQL B+Tree，MySQL 主存储 + ES 搜索引擎双库架构
- [[摘要-鹅厂员工-workbuddy-agent面试题]] — 腾讯 WorkBuddy 月活破千万、迭代 40+ 版本，附 10 道硬核 Agent 面试题（重试/快照/异步/多模态RAG/召回率/LoRA/IVF/游戏NPC/AI Coding选型）
- [[摘要-langchain-langgraph-llamaindex对比]] — 苏三详解 LangChain/ LangGraph/ LlamaIndex 三框架核心定位差异：零件箱/流水线图纸/数据仓库管理员，最佳组合实践
- [[摘要-glm-5.3-flash智谱新模型]] — 智谱 GLM-5.3-Flash：321B 参数、混合注意力+IndexPool、10万+国产芯片集群、原生多模态、Opus 4.8 能力 1/40 价格
- [[摘要-ai时代非ai研发者关系定位]] — 非 AI 研发者应将 AI 定位为工具/协同者而非引领者，人主导思想 AI 辅助完成，警惕幻觉与泡沫
- [[摘要-ubuntu-hf转gguf全流程指南]] — lyshark 纯 CPU 环境下 llama.cpp 实战：HF 转 GGUF 格式封装、Q4_K_M 量化、Swap 配置、ModelScope 下载全流程
- [[摘要-llm后训练算法-ppo详解]] — bradinz 系统推导 PPO 在 LLM 后训练中的原理：Policy Gradient→GAE→Actor-Critic→重要性采样→PPO-Clip→GRPO 简化
- [[摘要-claude-code-hooks-防危险命令]] — 程序汪基于官方文档的 Claude Code Hooks 实战教程：生命周期事件、五类 handler、三个最小示例、排查清单
- [[摘要-DeepSeek-Harness任务管理方法]] — DeepSeek Harness 引出的 AI 任务管理六阶段闭环（入池/分级/排队/执行/验收/复盘）与峰谷定价
- [[摘要-留学生旅行Agent产品构思]] — 留学生旅行 Agent 产品构思：从"找到搭子"到"按约成行"的陌生人协作意向转化
- [[摘要-产品经理如何搭建CMS]] — 从一条内容流转切入的 CMS 搭建：内容模型/权限设计/版本管理/流转路径
- [[摘要-大厂补harness-agent从模型转向运行时]] — Agent 竞争从模型转向运行时，Anthropic/OpenAI/DeepSeek/Pi 四家 Harness 路线对比
- [[摘要-AGENTS.md只该管边界]] — AGENTS.md 应只管"边界"，保留协作习惯/目标驱动/真实性验证/安全边界四类内容
- [[摘要-HiPaw-MVP收敛复盘]] — HiPaw 动物医疗 AI 复盘：Vibe Coding 放大"完整产品幻觉"，MVP 越来越难收敛
- [[摘要-Anthropic-AI-Native-SDLC手册]] — Anthropic《AI-Native SDLC Playbook》拆解：intent.md 产物链 + 审查前置
- [[摘要-AI编码Agent从原理到可运行代码]] — AI 编码 Agent 原理（ReAct/五件套/上下文工程/Function Calling/CodeAct）与生产级架构分层
- [[摘要-es-data-types-mysql-mapping]] — ES 数据类型与 MySQL 映射关系详解（text/keyword/scaled_float/动态映射等）
- [[摘要-git中的8个坑]] — Git 8 个常见操作陷阱（reset hard/合并冲突/stash pop/push force 等）及正确解法
- [[摘要-qwen38-flash架构深度分析]] — Qwen3.8-Flash 发布：Next 架构（125B/6B 激活）训练成本降 90%，开源策略抢占生态
- [[摘要-大模型越强产品经理越要把边界写进流程]] — AI 产品设计方法论：能力边界/幻觉控制/长上下文/Memory 治理/Agent Loop/评测闭环/发布门槛
- [[摘要-财务数字化三层架构]] — 财务数字化三层架构（业财一体化→财务共享→报表合并）的依赖关系与 SAP 实现
- [[摘要-谷歌gemini38flash-harness-engineering]] — Google 发布 Gemini 3.8 Flash 深入探讨 Harness Engineering，对比 OpenAI/DeepSeek/Google 三大 Harness 路线
- [[摘要-clair女性健康手环]] — 两个斯坦福毕业生做的女性健康手环，10类传感+机器学习反推激素变化，1160万美元融资
- [[摘要-豆包工作agent实测]] — 豆包工作 Agent 实测：周报/数据清洗/PPT生成/竞品追踪四项任务连续完成
- [[摘要-数据分析agent口径管理]] — 数据分析 Agent 化的核心不是模型能力，而是口径标准的沉淀
- [[摘要-企业级配置中心设计]] — 企业级配置中心不是后台菜单集合，而是平台业务规则的治理系统
- [[摘要-ai视频画幅转换提示词]] — 用提示词让 AI 自动重构构图，实现视频画幅竖转横
- [[摘要-ai-agents-terminal-vscode]] — VS Code 扩展一键启动所有 AI 编程 Agent（Claude Code/Codex/Cursor等）
- [[摘要-fde与b端agent产品分层]] — B端 Agent 产品分层：规则→Workflow→LLM节点→Agent，确定性下沉不确定性上浮
- [[摘要-gpt6与程序员能力演进]] — GPT-6 越来越擅长端到端开发后程序员能力需求变化
- [[摘要-openviking-agent上下文数据库]] — 火山引擎开源 OpenViking，虚拟文件系统统一知识库/记忆/技能
- [[摘要-阿里开源open-code-review]] — 阿里开源 AI 代码审查 Agent，确定性工程+LLM混合架构，token消耗仅1/9
- [[摘要-倒排索引面试题]] — 倒排索引三层结构（Term Index/Term Dictionary/Posting List）深度解析
- [[摘要-jackson3升级详解]] — Jackson 3.0 升级详解：Java 17/包名tools.jackson/Mapper不可变/异常非检查
- [[摘要-es-事务支持面试题]] — ES 不支持 ACID 事务的根因（Lucene segment 不可变 + 跨分片无 2PC），有限补偿工具与 ES+MySQL 一致性方案
- [[摘要-滴滴二面-es数据一致性]] — ES 和 MySQL 数据一致性方案演进：同步双写→MQ 异步→Canal binlog（生产主流）+版本号防乱序+定时对账兜底
- [[摘要-gpt6-astra实测体验]] — GPT-6 Astra 实测：速度/前端审美/代码能力追平 Fable 5，Codex 跨窗口笔记与 AGENT.md 简化策略
- [[摘要-千问lora-sft微调指南]] — Qwen3.5-0.8B-Instruct 二次 LoRA-SFT 微调全流程（Ubuntu+RTX 4090，ChatML 数据集/训练/合并导出）
- [[摘要-企业级权限设计-用户组加功能权限]] — 企业级权限主干是用户组+功能权限，ABAC/ReBAC 仅收窄，十层设计要点与 TAPD/Jira 参考
- [[摘要-ai这么猛产品经理还能进吗]] — AI 时代产品经理：传统岗需求下滑 42%，AI 产品岗暴涨 455%，AI 拿不走的四样能力与三条建议
- [[摘要-gpt6-自训练信号]] — GPT-6 Astra 三个后背发凉信号：操作权移交/AI 参与训练 AI/安全阈值触顶，普通人三件事
- [[摘要-huashu-report-skill]] — 花叔开源 Huashu-Report skill：三层机制治 AI 编数字/重复/口径打架 + 六种报告原型 + 顶级机构报告解剖学
- [[摘要-weknora-微信ai知识库开源]] — 微信开源 WeKnora 企业 AI 知识底座：RAG/ReAct Agent/Wiki Mode/长期记忆/Skill 沙箱，知识库+Agent+微信入口
- [[摘要-codex-gpt6-astra额度优化]] — Codex 额度掉得快的根因是上下文累加，实测单任务输入 1599 万 token，AGENTS.md 5284→1705 字节 + 自动压缩四参数
- [[摘要-gpt-image-2-5-提示词教程]] — OpenAI 官网首发 GPT Image 2.5 提示词教程：手绘角色/带字海报/换装/线稿转写实/界面图/透明抠图六大玩法
- [[摘要-openwiki-为什么越来越多人用]] — 苏三解析 LangChain OpenWiki：LLM Wiki 首个完整工程实现，Claims 溯源 + CI 自动更新，编译器模式 vs RAG 解释器模式
- [[摘要-itext9-java-pdf]] — iText 9 全解析：AES-GCM/PDF MAC/签名校验/PDF-UA/OCG，抽文本抠图三大操作与 AGPL 商用提醒
- [[摘要-服务器无Telnet时验证IP端口连通性]] — 服务器无 telnet 时验证 IP+端口连通性的四种替代方案（curl/nc/Python/Bash 内置）

- [[摘要-产品经理的三道门]] — 王在行用"括约肌"比喻 AI 时代产品经理的三道体面门：对用户忠诚/对团队仗义/自己的判断，AI 无法替代的护城河
- [[摘要-穿透查询升级为穿透管控]] — 敏尔说提出集团穿透式管理五阶段演进：业务事项ID+感知事件+规则嵌入+异常分级+结果回挂原业务
- [[摘要-就业率与AI时代三件事]] — 菜根老谭：年轻人三件事（专业课/学AI/个人IP）+ 中年人驾驭AI是黄金时代而非躺赢时代
- [[摘要-让AI真正赋能企业初探]] — 赵晗验证三个纯AI项目后提出企业 Agent 中枢架构：MCP 开放通用能力+员工AI互调+通用测试Agent守门
- [[摘要-zvec-grep-本地搜索基础设施]] — AI李子介绍 zvec-grep 开源本地优先搜索层：语义+BM25+rg+混合检索统一接口，CLI 与 Agent 共享索引
- [[摘要-ADrive-字节发布智能网盘]] — 火山引擎 ADrive 9月发布，Slogan"连接你的AI应用，让文件与产物持续可用"，AI 智能体数据持久化+人机协同
- [[摘要-OpenAI总裁Brockman最新采访]] — Brockman a16z 访谈：AGI 时代已到来+Computer Use+10000 agent 解 Navier-Stokes+防御者窗口+10亿美元安全计划
- [[摘要-Codex最新焚诀-GPT-6-Astra瘦身指南]] — 沉默王二介绍 OpenAI 官方《Rethinking skills and prompts for GPT-6 Astra》：Skill 收窄/AGENTS.md 加条件读取/放松决策边界/定义完成标准
- [[摘要-rustfs-ga正式版]] — RustFS 1.0.0 GA 发布：Rust 无 GC 对象存储，NVIDIA OSMO 集成，S3 Tables 数据湖，Spring Boot 对接，MinIO 三条迁移路径
- [[摘要-insert-into-select数据迁移事故]] — INSERT INTO SELECT 全表扫描导致锁表，支付流水丢失 10 万元，对 WHERE 字段加索引避免
- [[摘要-java-ai框架选型指南-苏三]] — Java AI 框架分两层选型：基础设施层（Spring AI/LangChain4j/Solon AI）+ Agent 编排层（Spring AI Alibaba/AgentScope/Embabel）
- [[摘要-llamaindex-rag向量检索入门]] — LlamaIndex 本地 RAG 完整教程：llama-server 启动 Qwen 对话+向量模型，自定义 Embedding 类，向量索引持久化与语义检索
- [[摘要-codex-mcp额度优化邪修方法]] — 将服务器封装为只读 MCP Server，GPT-6 Pro 读取生产数据分析规划，周额度消耗从 10% 降至 4%
- [[摘要-成本核算系统设计全流程]] — A/B 双产品工厂成本核算全流程：领料→费用分配→约当产量→完工成本→销售成本结转，六层架构设计
- [[摘要-jvm-fast-throw异常堆栈丢失]] — HotSpot JVM Fast Throw 优化机制：同一位置高频异常替换为空壳异常，100万次 NPE 从 28 秒降至 6 秒，向前追溯历史日志定位
- [[摘要-elasticsearch-深度分页]] — 犬小哈从面试视角深度剖析 ES 深度分页问题：from+size 翻页开销公式、四大方案对比（from+size/scroll/search_after/PIT+search_after）、调大窗口不自欺
- [[摘要-oauth2-第三方登录]] — 犬小哈 OAuth 2.0 第三方登录完整教程：四角色模型、四大授权模式、数据库三方案设计、GitHub 与 QQ 两种实战代码
- [[摘要-workbuddy-15技能推荐]] — 程序员小灰 2026-09 更新的 WorkBuddy 最值得推荐 15 个技能（9 月最新版），按四个方向分类，统一一句话安装方式
- [[摘要-workbuddy-obsidian-知识库]] — 苏三 2026-09-16 分享的用 WorkBuddy + Obsidian 搭建自生长个人知识库保姆级教程，三层目录+AGENTS.md 宪法+claude-obsidian 进阶
- [[摘要-豆包工作vs-workbuddy-竞争分析]] — 怪哥以产品人视角分析 WorkBuddy vs 豆包工作：模型超市+额度够大是领先核心，飞轮已转起
- [[摘要-aixtv-聊斋动画制作]] — 月鹿造物用 AIXTV 把《聊斋·云翠仙》做成两集古风动画+《最后一镖》武侠短剧，四步流水线 vs Skill 导演模式
- [[摘要-doubao-seed-2-1-pro-0915实测]] — 卡尔的AI沃茨五任务连测 Doubao-Seed-2.1-pro-0915（1M+256k）：体素樱花岛/Dumpling Club/Excel/含钢量/选址调研
- [[摘要-ubuntu-docker-全栈部署实录]] — 码农刚子 Ubuntu 22.04 Docker 部署 Next.js+FastAPI+PostgreSQL 全栈实录，国内源三件套+生产配置+踩坑表
- [[摘要-deepseek-v4-1-flash-harness横评]] — 老章用 Space Invaders 横评 DeepSeek V4.1-Flash 四 Harness：Claude Code 9.2 分综合第一，DSH 极简失败

### Sources (2026-09-22 新增)
- [[摘要-豆包工作浏览器录制回放skill]] — 豆包工作浏览器录制与回放Skill，操作意图级别录制可复用自动化
- [[摘要-insert-into-select迁移数据事故]] — MySQL INSERT INTO SELECT全表扫描导致锁表，支付流水丢失10万元
- [[摘要-生产级ai客服两年实战]] — AI客服七层能力架构：知识整理/意图识别/混合检索/兜底/SOP/可观测/成本优化
- [[摘要-jev判断模型路线分析]] — Jev判断模型：RLCD训练/非自回归/70-500ms/快193倍/输出Token免费
- [[摘要-perplexity产品拆解]] — Perplexity答案引擎：200亿估值/引用优先架构/Comet浏览器赌注/37-45%引用错误率
- [[摘要-阶跃星辰step5-preview]] — 阶跃星辰Step 5 Preview：600B参数/100万上下文/75天免费会员
- [[摘要-agent平台两种哲学-weknora-molio]] — WeKnora(组织AI平台) vs Molio(个人智能体平台)两种哲学路线
- [[摘要-fde产品经理要不要跟]] — FDE前线部署工程师：+729%增长/国内同名不同岗/最大坑是换马甲的实施
- [[摘要-jev新决策模型试用心得]] — Jev接入知识图谱做流程决策，确定性比多样性重要
- [[摘要-冰河open-system微服务开放平台]] — 冰河open-system四层架构：幂等性/独立日志/双模式调用/RSA+AES加密
- [[摘要-提示词粉色大象效应]] — 负向禁止在注意力机制植入错误答案，剪枝优化用正向白名单替代
- [[摘要-jev工程实践判断题拆出来]] — Jev在Agent工作流中的判断层定位，Java生态四种接入方案
- [[摘要-jev全网爆火讲透]] — Jev全面介绍：判断模型/System One/银行客服分流/交通信号灯/Agent判断层
- [[摘要-为什么越来越多人用jev-苏三]] — 苏三Java视角：语义逻辑门/RLCD/快慢分工/Java SDK/Starter/MCP
- [[摘要-ping命令高级用法]] — ping命令高级用法详解：持续ping/解析主机名/指定数据包数量和大小/记录路由/批量ping网段
- [[摘要-部署TradingAgents多智能体金融研究框架]] — TradingAgents多智能体金融研究框架：LangGraph构建/角色团队分工/多空辩论/风险管理
- [[摘要-大厂后训练视角看Jev模型更新]] — Jev模型后训练视角：预训练→RLHF→RLCD演进，校准决策，智能版if语句
- [[摘要-awesome-seedance AI视频提示语模版开源]] — awesome-seedance项目：463条提示语实测，14个模版+25个Skills
- [[摘要-新模型Jev爆火分析]] — Jev爆火分析：判断模型/Agent中间步骤/上下文压缩/时机
- [[摘要-Qoder Sites原型发布工具]] — Qoder Sites：AI生成能力进生产管线，原型发布/同链接重新发布/反馈数据持久化
- [[摘要-AI桌面宠物提升幸福感]] — AI桌面宠物：真人形象视频壁纸+AI互动宠物，提升打工人幸福感
- [[摘要-Jev爆火对具身智能影响分析]] — Jev对具身智能影响：模型分工/快速决策/成本降低
- [[摘要-一文讲透RAG原理优化与落地]] — RAG全面讲解：离线四步+在线四步，混合检索/Rerank/AgenticRAG

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-08-26 新增)
- [[ZeroSumThinking]] — 零和思维：财富总量固定 vs 正和思维：财富可被创造
- [[ValueCreationVsCapture]] — 价值创造（带来好处）vs 价值捕获（拿到份额），健康模式是创造远大于捕获
- [[TokenEfficiency]] — Token 效：业务数据÷(人工+AI投入)，AI 时代人效衡量指标
- [[AgenticOrganization]] — 智能体组织：拆墙组经营单元，AI 作为资源按投产比配置
- [[VideoGeneration]] — AI 视频生成技术，2026-08 赛道竞争激烈，市场 2030 年预计 290 亿美元
- [[10xBetter]] — 好 10 倍原则：创造新市场而非瓜分旧市场
- [[InvertedIndex]] — 倒排索引：词→文档的空间换时间数据结构，全文检索引擎核心
- [[BPlusTree]] — B+Tree：MySQL 索引底层结构，O(log n) 等值/范围查询快但模糊搜索失效
- [[NearRealTime]] — 近实时（NRT）：ES 写入默认 1s 延迟可搜索，对比 MySQL 事务实时可见
- [[DynamicImplementationSwitching]] — 动态切换实现类：运行时按配置点路由接口实现，配置即时生效无需重启
- [[TypeHandler]] — MyBatis 类型处理器，负责 Java 类型与 JDBC 类型双向转换，Jackson 3 对应 Jackson3TypeHandler
- [[autoResultMap]] — MyBatis-Plus @TableName 属性，设为 true 自动应用 ResultMap 使 TypeHandler 正确反序列化
- [[diagnosing-bugs]] — Matt Pocock Skills 中的系统化调试 skill，用于测试失败或代码运行异常时系统化定位根因
- [[LoRA]] — 参数高效微调方法，冻结主干仅训练低秩适配器，与 QLoRA 同属 PEFT 家族
- [[Claims溯源]] — 每条事实性陈述关联可验证来源（文件+行号/数据表条目），LLM Wiki 可审计性的承重结构
- [[编译器模式vs解释器模式]] — RAG 每次从头解析 vs OpenWiki 编译一次反复使用，维护成本线性而非指数增长
- [[报告原型分类]] — 按读者用途而非主题切分报告形态，六种原型（咨询 deck/研报/学术/论文/调查/科普），选错原型最贵

- [[产品经理三道门]] — AI 时代产品人不可替代的三道体面门：对用户忠诚/对团队仗义/自己的判断（王在行"括约肌"比喻）
- [[穿透式管理]] — 集团财务管控范式：五阶段演进（能看到→查得清→判得出→管得住→能闭环），五步升级法与业务事实+控制事实双数据模型
- [[AI杠杆效应]] — AI 时代中年人的定位：AI 把隐性经验从存量资产变成可放大杠杆，"驾驭力×独有能力"双门槛
- [[Agent中枢]] — 企业 AI 赋能架构范式：中枢承载通用能力通过 MCP 开放，员工 AI 项目互调，通用测试 Agent 前置
- [[DefenderWindow]] — 防御者窗口：AI 网络攻击能力目前只在少数前沿实验室手里，是防御者黄金期，扩散不可逆
- [[AGENTS-md]] — AI Agent 的跨 Session 记忆机制标准文件（Pi/ClaudeCode/Codex 均支持），GPT-6 Astra 时代要求瘦身

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-16 新增)
- [[深度分页]] — Elasticsearch 深度分页问题：from+size 翻页开销公式与四大解决方案选型
- [[SearchAfter]] — ES 游标式实时翻页方案，翻页开销恒定，必须搭配唯一排序字段
- [[PIT]] — Point in Time 时间点视图，ES 7.10+ 与 search_after 组合的官方推荐深分页方案
- [[Scroll]] — ES 快照式全量遍历方案，7.10 起 deprecated，仅适合离线导出
- [[State-CSRF防护]] — OAuth 授权流程中的 state 参数机制，防止 CSRF 跨站请求伪造攻击

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-17 新增)
- [[模型超市策略]] — AI 产品不绑单一模型，接入多家主流模型让用户自由切换，谁赢它都不输
- [[飞轮效应]] — 业务各环节互相加强形成正向循环：接更多模型→承接热点→获新用户→提高留存→补贴模型→成本更低→吸引更多用户
- [[AI漫剧工作流]] — AI 工具从故事到成片的四步流水线（剧本/美术/分镜/生成），一个人也能做完一支能看的短片
- [[QBS法]] — 治 AI 说空话：给一本正经书→book-to-skill 转 skill→AI 调用 skill 按书答
- [[1M上下文]] — 100 万 Token 上下文窗口 + 256k 深度思考，支撑 Agent 长时间执行任务防中途摆烂
- [[Tool幻觉]] — LLM 调用不存在/错误的工具或参数/顺序错误，Agent 场景特定幻觉，后果比一般幻觉更严重
- [[Harness差异化]] — 同一模型在不同 Harness 下表现差异巨大，功能更多更复杂 ≠ 成功率更高
- [[国内源三件套]] — DaoCloud 镜像加速 + 清华 pip 源 + 淘宝 npm 源，覆盖国内 Docker/Python/Node 部署
- [[DaoCloud加速器]] — DaoCloud 公共 Docker 镜像加速服务，地址末尾不加斜杠否则报 403
- [[DockerCompose生产配置]] — docker-compose.prod.yml 生产级最佳实践：多进程/绑本地/强制变量/持久卷/反向代理
- [[G1 GC]] — JDK 27 默认垃圾回收器，所有环境通用，相比 Serial GC 吞吐量、延迟、内存占用全面优化
- [[Compressed OOP]] — 紧凑对象头，JDK 27 JEP 534将对象头从96位压缩至64位，堆占用降低25%
- [[Post-quantum cryptography]] — 后量子加密，JDK 27 JEP 527 为 TLS 1.3 默认启用后量子混合密钥交换算法
- [[Lazy Constant]] — 惰性常量，JDK 27 JEP 531 支持 defer 初始化 static final 常量，性能等价于 final 字段
- [[Structured Concurrency]] — 结构化并发，JDK 27 JEP 533 将子任务生命周期严格嵌套在父任务内
- [[Vector API]] — Vector API，JDK 27 JEP 537 利用 SIMD 指令加速 AI 推理和科学计算
- [[端口连通性诊断]] — 无 telnet 环境下验证 TCP 端口连通性的运维方法论，含返回状态三分类判读
- [[Telnet替代方案]] — curl/Bash /dev/tcp/nc/Python socket 四种 telnet 替代工具对比与选型

- [[openspec-working-principle]] — OpenSpec 工作原理综合分析：四阶段循环×四份 DAG 工件×Delta Spec 增量×31 平台分发
- [[heavy-project-impact-analysis-and-planning]] — 重型项目两大痛点：变更影响分析（CodeGraph）+ 新需求规划（GSD Core）的工具组合方案
- [[optimal-framework-combination-heavy-project]] — 重型项目最优框架组合：OpenSpec + CodeGraph + Matt Pocock Skills（用户反馈 GSD Core 不满意后的最终结论，含日志收集场景实操）
- [[openspec-codegraph-usage-guide]] — OpenSpec 和 CodeGraph 完整使用指南（安装、命令、棕地补录、bug修复、MCP接入、配合工作流）
- [[heavy-project-framework-selection-conversation]] — 重型项目 AI 编程框架选型完整对话记录与最终方案（从初始需求到最终选型的全过程归纳）
- [[agent-spec-framework-comparison-and-matt-skills-workflow]] — Agent 规范驱动框架全景对比（OpenSpec/Superpowers/SpecKit/GSD/Trellis/SpecSuperflow）+ Matt Pocock Skills 介绍 + 现有 Java 后端中型功能 7 步实战流程
- [[openspec-matt-skills-execution-workflow]] — OpenSpec + Matt Pocock Skills 配合执行详解：执行 vs 执行纪律的区别 / 安装 / apply 与 tdd 三种配合方式 / 叫停机制 / 棕地补录 / 归档后变更
- [[openspec-matt-lightweight-setup-faq]] — OpenSpec + Matt 轻量执行配置 FAQ：OpenSpec 要 init 而 Matt 没有 init / setup-matt-pocock-skills 生成的三个文件在轻量组合下可删
- [[springboot-vue-drawlottery-system]] — Java + Vue + SpringBoot 抽签系统技术方案：前后端分离架构、Redis 计数器、权重抽签算法、幂等性设计
- [[matt-skills-boundary-judgment]] — Matt Skills 边界判断：TDD 无 seam 场景跳过规则 / implement vs tdd / implement vs 直接让 AI 干活 / 通用速查表

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[Magpie]] — 本地运行的开源 AI 网关（20K Star），OpenAI/Anthropic/Gemini 三协议互转+自动路由组+额度调度+意图路由+配置写入可还原
- [[CCSwitch]] — Claude Code/Codex/Gemini CLI 供应商配置切换器，旧版整份快照写回会静默丢配置，3.16.5 补保护、4.0 改字段级写入
- [[JD-hotkey]] — 京东开源热 key 探测框架：Worker 集群滑动窗口判定+毫秒级推送全部 JVM 本地缓存，探测与缓存解耦
- [[Etcd]] — 基于 Raft 的分布式强一致键值存储，K8s 状态底座，JD-hotkey 的规则/地址同步组件
- [[OxAlpha]] — 免费预览大模型，1M Token 上下文，支持文本/图片/视频输入，为 Coding 和长周期 Agent 任务优化
- [[OpenRouter]] — 大模型聚合路由平台，统一 API 访问数百个模型，Ox Alpha 接入入口之一
- [[FastMCP]] — MCP 生态事实标准 Python 框架，占 70% MCP 服务器份额，装饰器封装协议底层
- [[PrefectHorizon]] — FastMCP 企业级 MCP 网关，SSO/RBAC/审计/可观测性
- [[AMH]] — 国内 Linux 服务器运维管理面板，ams3 为 S3 备份模块
- [[s3cmd]] — 基于 Python 的 S3 兼容对象存储命令行工具
- [[RuoYi-Vue-Plus]] — 若依增强版开源脚手架，多租户/数据权限/SaaS，Java 二开常用基座
- [[RuoYiAI]] — 若依扩展的开源全栈 AI 平台，Spring Boot 3.4 + Spring AI + Langchain4j
- [[AionUi]] — iOfficeAI 开源多 Agent 桌面应用，统一 UI 整合 OpenClaw/Claude Code/Codex 等 CLI
- [[EvoX]] — EvoMap 蜂群模式 Agent 工具，多模型热切与联网自进化
- [[Drools]] — 开源业务规则引擎（BRMS），基于 ReteOO/PHREAK，与 jBPM 同属 KIE
- [[Shiro]] — Apache Java 安全框架，认证/授权/会话/加密，轻量对标 Spring Security
- [[Zeebe]] — Camunda 8 分布式流程引擎，事件溯源+日志复制，云原生高吞吐
- [[Remotion]] — 用 React+TS 代码化生成视频的开源框架，组件即帧
- [[HyperFrames]] — 代码化视频生成框架，与 Remotion 同类
- [[苏三]] — 微信公众号「苏三说技术」作者，Java 后端与 AI 工程实战分享
- [[Trellis]] — 跨平台的 AI 编码项目级工作流框架
- [[胖虎]] — 微信公众号「胖虎 Java专栏」作者，从面试角度剖析 Java 后端工程本质
- [[敲代码的小虾米]] — 抖音 Vibe Coding 实战教学创作者，强调先立规矩再让 AI 写代码
- [[HermesAgent]] — Nous Research 开源的自我进化 AI Agent，闭环学习循环
- [[NousResearch]] — Hermes Agent 与 Hermes 系列模型的缔造者
- [[PostgreSQL]] — 开源关系型数据库，国产数据库技术底座
- [[TDSQL]] — 腾讯云基于 PostgreSQL 的分布式数据库
- [[PolarDB]] — 阿里云基于 PostgreSQL 的云原生数据库
- [[GaussDB]] — 华为云基于 openGauss 的 HTAP 数据库
- [[openHalo]] — 杭州易景数通开源数据库
- [[TimescaleDB]] — PostgreSQL 时序数据库扩展
- [[Citus]] — PostgreSQL 分布式扩展
- [[PgAdmin]] — PostgreSQL 管理工具
- [[AndrejKarpathy]] — OpenAI 联合创始人，"vibe coding" 一词发明人
- [[PeterSteinberger]] — "龙虾之父"，OpenClaw 创始人，月烧 940 万 token
- [[SimonWillison]] — Django 联合创始人，提出 Vibe Engineering 概念
- [[RomainHuet]] — OpenAI 开发者体验负责人
- [[AaronFriel]] — OpenAI 工程师，演示 7 小时 500 行 Codex 任务
- [[CSDN]] — 中国最大开发者社区
- [[Greptile]] — 开发者工具公司
- [[Codex]] — OpenAI 桌面端 AI Agent
- [[Kaku]] — 基于 WezTerm 的 AI 终端，支持 Claude Code + Codex 双面板
- [[ClaudeCode]] — Anthropic 终端 AI Agent
- [[LangChain]] — Python LLM 应用开发框架，LangChain4j/LangGraph 的灵感源头
- [[LangChain4j]] — Java LLM 应用框架
- [[OpenAI]] — AI 研究公司（Codex/ChatGPT）
- [[GPT-6]] — OpenAI 2026-09-03 发布的新一代大模型，ARC-AGI-3 达 99.9%，首款让前代模型参与训练监督的前沿大模型
- [[GregBrockman]] — OpenAI 联合创始人兼总裁，2026-09 a16z 访谈提出 AGI 时代已到来、Computer Use 是跃升钥匙、defender window 概念
- [[ADrive]] — 字节跳动 2026-09 发布的智能网盘，火山引擎打造，AI 智能体与人类用户协同办公的企业级智能网盘
- [[腾讯网盘]] — 腾讯云 2026-06 启动研发的新在线云存储平台，主打 AI 资产备份/协作共享/数据分发，与 ADrive 对标
- [[ZvecGrep]] — 阿里开源 zvec-grep 本地优先搜索层（3.5K Star），语义+BM25+rg+混合检索统一接口，Agent 共享索引
- [[Zvec]] — 阿里巴巴开源的嵌入式向量数据库，"向量数据库里的 SQLite"，zvec-grep 底层基础设施
- [[NavierStokes]] — 流体力学核心方程（克雷千禧年问题），2026 OpenAI 用 10000 agent 并行解决并形式化成 Lean
- [[Lean]] — 数学证明语言（proof assistant），AI 生成的证明可机器验证"真的对"而非"看起来对"
- [[Anthropic]] — AI 安全公司（Claude Code/Claude）
- [[Thariq]] — Anthropic 工程师，分享 Skills 使用经验
- [[SpringBoot]] — Spring 自动配置框架
- [[Docker]] — 应用容器引擎
- [[Git]] — 分布式版本控制系统
- [[Java]] — 面向对象编程语言
- [[Nginx]] — 高性能 Web 服务器
- [[NginxPulse]] — 轻量级 Nginx 日志分析面板，Go+Vue3+SQLite，实时 PV/UV 与 IP 归属地分析
- [[Redis]] — 内存数据结构存储
- [[MySQL]] — 关系型数据库
- [[Oracle]] — 企业级关系型数据库
- [[RocketMQ]] — 分布式消息中间件
- [[MyBatisPlus]] — MyBatis 增强工具
- [[Linux]] — 开源操作系统
- [[Let's Encrypt]] — 免费自动化 SSL/TLS 证书颁发机构
- [[Spring]] — Java 企业级应用框架
- [[IntelliJIDEA]] — Java 集成开发环境
- [[Elasticsearch]] — 分布式全文检索引擎
- [[SkillCreator]] — Claude Code 元技能创建工具
- [[Kibana]] — ES 数据可视化平台
- [[Lucene]] — 全文检索引擎工具库
- [[Solr]] — 基于 Lucene 的搜索服务器
- [[RuoYi]] — 若依快速开发框架
- [[Nacos]] — 服务注册与配置中心
- [[Eureka]] — Spring Cloud Netflix 注册中心（2.x 已停止维护）
- [[JavaScript]] — Web 编程语言
- [[Qoder]] — AI 编码工具
- [[PaiAgent]] — AI Agent 平台
- [[JVM]] — Java 虚拟机
- [[JeecgBoot]] — 基于 Spring Boot + MyBatis-Plus 的低代码开发平台
- [[SpringSecurity]] — 认证授权安全框架
- [[SpringMVC]] — Web MVC 框架
- [[AOP]] — 面向切面编程
- [[Vim]] — 命令行文本编辑器
- [[Promise]] — JavaScript 异步编程模式
- [[DeepSeek]] — AI 模型系列与公司
- [[DeepSeekTUI]] — 基于 DeepSeek V4 的开源终端编程智能体
- [[RobbyRussell]] — oh-my-zsh 创建者，oh-my-* 命名风格的开创者，自称"curator"
- [[Ripgrep]] — Rust 高性能搜索工具（Claude Code Grep 底层）
- [[Cursor]] — AI 代码编辑器（混合检索）
- [[BorisCherny]] — Anthropic 首席工程师
- [[JWT]] — JSON Web Token 认证机制
- [[Vue3]] — 渐进式 JavaScript 前端框架
- [[Pinia]] — Vue 状态管理库
- [[Axios]] — HTTP 客户端库
- [[ElementPlus]] — Vue 3 企业级 UI 组件库
- [[dr-jskill]] — JHipster 作者出品的企业级项目脚手架技能
- [[agent-skill-java-spring-framework]] — Spring 最新规范约束技能
- [[sivalabs-agent-skills]] — 企业级业务技能封装库
- [[spring-testing-skills]] — Spring AI 官方社区测试技能库
- [[Jenkins]] — CI/CD 自动化服务器
- [[GitLab]] — Git 代码托管与 CI/CD 平台
- [[Maven]] — Java 项目构建与依赖管理工具
- [[SpringAI]] — Spring 官方 AI 应用开发框架
- [[Ollama]] — 本地 LLM 部署工具
- [[Nexus]] — Maven 私服仓库管理器
- [[Mycat]] — MySQL 分布式数据库中间件
- [[Canal]] — MySQL binlog 增量数据同步工具
- [[CherryStudio]] — 桌面端 AI 工具（知识库构建）
- [[BookKeeper]] — Apache 分布式预写日志存储系统
- [[Kafka]] — Apache 分布式消息队列
- [[Keycloak]] — Red Hat 企业级身份认证和访问管理平台
- [[Pulsar]] — Apache 云原生消息队列
- [[RabbitMQ]] — AMQP 消息代理
- [[ActiveMQ]] — Apache JMS 消息中间件（已边缘化）
- [[ShardingSphere]] — 分布式数据库中间件
- [[BeanFactory]] — Spring 工厂模式的核心实现
- [[ApplicationContext]] — Spring 工厂模式的高级实现
- [[JdbcTemplate]] — 模板方法模式的典型应用
- [[ApplicationEvent]] — 观察者模式的实现基础
- [[HandlerAdapter]] — 适配器模式在Spring MVC中的应用
- [[Resource]] — 策略模式的资源加载接口
- [[Filter]] — Servlet 规范中的责任链实现
- [[Interceptor]] — Spring MVC 中的责任链实现
- [[BeanWrapper]] — 装饰器模式在Spring中的应用
- [[HttpRequestDecorator]] — 装饰器模式在HTTP请求中的应用
- [[DefaultSingletonBeanRegistry]] — Spring单例模式实现核心类
- [[DispatcherServlet]] — Spring MVC前端控制器
- [[GitHub]] — 全球最大代码托管平台
- [[Gitee]] — 国内代码托管平台（码云）
- [[DockerDesktop]] — Docker 桌面端容器运行环境
- [[Ubuntu]] — 基于 Debian 的 Linux 发行版
- [[URule]] — 纯浏览器可视化规则引擎，Java 平台
- [[Lovart]] — LiblibAI 推出的 AI 设计智能体产品
- [[MiMoCode]] — 小米基于 OpenCode 构建的 AI 编程 Agent 工具
- [[Xiaomi]] — 中国消费电子与科技公司
- [[Godot4]] — 开源跨平台游戏引擎
- [[Web-access]] — Codex 浏览器控制 Skill
- [[Agent-Reach]] — Codex 社交媒体内容读取 Skill
- [[HumanizerZh]] — Codex 去 AI 味 Skill
- [[GitNexus]] — Codex 代码知识图谱 Skill
- [[RenPy]] — 开源视觉小说/文字冒险游戏引擎
- [[OpenClaw]] — 开源 AI Agent 项目（小龙虾）
- [[WorkBuddy]] — OpenClaw 一站式部署平台
- [[QoderWork]] — 阿里 OpenClaw 部署平台
- [[QClaw]] — 微信接入 OpenClaw 平台
- [[ClawBot]] — 腾讯官方微信 ClawBot 插件
- [[GPT-image-2]] — OpenAI 最新 AI 绘画模型
- [[OmnoBox]] — 开源爬虫管理工具
- [[OpenSpec]] — 规范驱动 AI 编程框架，核心思想"先对齐需求，再写代码"
- [[CentOS]] — 基于 RHEL 的 Linux 发行版
- [[Tomcat]] — Apache Servlet 容器
- [[VMware]] — 虚拟化软件
- [[Windows]] — 微软桌面操作系统
- [[Hyper-V]] — 微软硬件虚拟化技术
- [[WSL2]] — Windows Subsystem for Linux 2
- [[MyBatis]] — 半自动 ORM 持久层框架
- [[PageHelper]] — MyBatis 物理分页插件
- [[Lombok]] — Java 编译时注解处理器
- [[Hikari]] — 高性能数据库连接池（Spring Boot 默认）
- [[Druid]] — 阿里巴巴开源数据库连接池
- [[Jackson]] — Java JSON 处理库（Spring Boot 默认）
- [[FastJson]] — 阿里巴巴 JSON 处理库（1.x 版，建议退出）
- [[FastJson2]] — 阿里巴巴新一代 JSON 处理库
- [[Gson]] — Google 开源 Java JSON 处理库
- [[JSON-B]] — Jakarta EE 标准 JSON 绑定方案
- [[Hutool]] — Java 工具类库
- [[SpringCloudGateway]] — Spring Cloud API 网关
- [[Sentinel]] — 阿里巴巴流量治理组件
- [[Hystrix]] — Netflix 开源的熔断框架（已停止维护，滑动窗口桶统计）
- [[Resilience4j]] — 轻量函数式熔断降级框架，Hystrix 推荐替代品
- [[Redisson]] — Redis 分布式锁客户端
- [[RedisTemplate]] — Spring Redis 操作模板
- [[SpringDataRedis]] — Spring Data Redis 集成
- [[Jedis]] — Redis Java 客户端
- [[FreeMarker]] — Java 模板引擎
- [[CompletableFuture]] — Java 8 异步编程工具
- [[JHipster]] — 全栈应用生成器
- [[SpringTesting]] — Spring 测试支持模块

- [[PaiCLI]] — 基于 Codex 开发的 CLI 命令行项目，AI 编程实战案例
- [[OpenCode]] — 开源 AI 编程助手，支持事件驱动 Hook 系统和 SubAgent
- [[ECC]] — ECC 增强框架，为 Claude Code 和 OpenCode 提供 47+ Agent
- [[MinIO]] — S3 兼容的高性能开源对象存储系统
- [[SpringAI_Alibaba]] — 阿里多智能体编排框架，独立项目
- [[SolonAI]] — 全场景轻量级 Java AI 框架，纯 JDK 运行
- [[JBoltAI]] — 面向企业的 Java AI 应用开发框架
- [[AgentScope_Java]] — 阿里通义实验室生产级智能体运行平台
- [[DashScope]] — 阿里云通义大模型 API 平台
- [[Chroma]] — 开源向量数据库，RAG 架构常用向量存储
- [[LoRA]] — 参数高效微调方法（Low-Rank Adaptation）
- [[Gemini]] — Google 大模型系列，1M+ Token 超长上下文
- [[poetry_dataset]] — 开源诗词训练数据集与 Mac 本地 LoRA 微调工具集（MLX + Qwen2.5）
- [[shi-ci.cn]] — 配套诗词资源站（无广告、数十万诗词、支持平仄标注与标准化文本导出）
- [[Servlet]] — Java EE/Jakarta EE 服务器端组件规范
- [[PatternsDev]] — 58 个前端设计模式 Skills 维护团队
- [[VercelLabs]] — Vercel 前端 Skills 发布者
- [[RestClient]] — Spring 6.1+ 现代HTTP客户端
- [[OpenFeign]] — 声明式 HTTP 客户端
- [[Prometheus]] — 开源监控系统
- [[Flink]] — Apache 流处理计算框架，支持 Flink CDC 实时数据同步
- [[Logstash]] — Elastic Stack 数据收集引擎，支持定时拉取 MySQL 数据到 ES
- [[Grafana]] — 开源可视化平台
- [[claude-code-setup]] — Anthropic 官方 Claude Code 一键自动化配置插件
- [[claude-automation-recommender]] — claude-code-setup 背后的项目扫描与推荐 Skill
- [[claude-plugins-official]] — Anthropic 官方 Claude Code 插件应用商店
- [[claude-code-best-practice]] — GitHub 57k+ Star 的 Claude Code 最佳实践开源仓库
- [[Superpowers]] — Jesse Vincent 打造的 AI 编程 Skill 框架，强制工程纪律
- [[SpecKit]] — GitHub 官方规范驱动开发工具包，七阶段流水线
- [[Mermaid]] — Markdown 原生集成的文本绘图语言
- [[PlantUML]] — 强 UML 与时序图表现力的文本绘图语言
- [[Graphviz]] — DOT 语言的老牌复杂图布局工具
- [[draw-io]] — 开源流程图工具，支持 AI 生成 XML 导入
- [[ObsidianCanvas]] — Obsidian 无限画布，多文档关系图与思维导图
- [[SVG]] — 可缩放矢量图，AI 画架构图首选载体
- [[FastAPI]] — Python 高性能 Web 框架，基于 ASGI/Pydantic，80K+ Star
- [[Pydantic]] — Python 数据校验库，FastAPI 数据验证引擎
- [[Uvicorn]] — Python ASGI 服务器（uvloop + httptools）
- [[shadcn_ui]] — 新一代 UI 库，开放代码、源码级可控、AI 友好
- [[JxBrowser]] — Chromium 内核 Java Web 视图组件
- [[Neo4j]] — 基于图论的 NoSQL 图数据库，知识图谱存储
- [[Kimi]] — 月之暗面国产大模型，2026-06 实战中规中矩
- [[MiniMax]] — MiniMax M3 长上下文/逻辑严谨/办公场景领先
- [[GLM]] — 智谱 AI GLM 5.2，Coding Plan 抢手
- [[Reader]] — Java 字符输入流抽象基类
- [[FilterReader]] — Java 字符流装饰器基类
- [[PushbackReader]] — 支持字符回退的 Java 字符流装饰器
- [[Casebook]] — 面向 AI Agent 的测试用例工程化工作台
- [[LangGraph]] — LangChain 团队推出的 Python AI Agent 编排框架
- [[LangGraph4j]] — Java 有状态多 Agent 工作流图式编排框架
- [[Step3Flash]] — 面向高频多轮 Agent 执行场景的 Flash 档模型
- [[Qwen]] — 阿里通义千问大模型系列
- [[EasyRules]] — j-easy 开源的轻量级 Java 规则引擎（POJO/注解，JAR 约 100KB）
- [[MartinFowler]] — 软件架构师，规则引擎朴素定义的提出者
- [[沉默王二]] — 微信公众号「沉默王二」作者，Claude Code 底层技术深度分析
- [[Obsidian]] — 基于本地 Markdown 文件的笔记软件，双向链接知识图谱
- [[Xuan_酱]] — B站 UP 主，Codex + Obsidian 自生长知识库教程创作者
- [[冰河]] — 微信公众号「冰河技术」作者，Java 后端与 AI 大模型实战教学
- [[小锋]] — 微信公众号「java1234」作者，Java 与构建工具实践分享
- [[Coze]] — 字节跳动零代码 AI Agent 搭建平台
- [[Dify]] — 开源 LLMOps 平台，可视化搭建知识库和 Agent
- [[Transformer]] — Google 2017 年提出的 AI 架构，自注意力机制实现全局并行化
- [[Google]] — 全球最大搜索引擎公司，Transformer 论文发布者
- [[Sora]] — OpenAI 基于 Transformer 的视频生成模型
- [[AlphaFold2]] — 基于 Transformer 的蛋白质结构预测模型
- [[FigureAI]] — 具身智能机器人公司，分层 Transformer 架构
- [[Tesla]] — 电动车与自动驾驶公司，FSD 基于 Transformer 端到端架构
- [[LlamaFactory]] — 一站式大模型微调框架
- [[Zuul]] — Netflix 开源的 API 网关，同步阻塞模型，已被 Spring Cloud Gateway 替代
- [[程序汪]] — 微信公众号「我是程序汪」作者，分享私活项目和真实商业案例
- [[CocosCreator]] — 开源跨平台H5游戏引擎，Cocos Creator 3.x系列
- [[Netty]] — Java高性能异步事件驱动网络通信框架

- [[ds-ui]] — Canvas 专业 GUI 框架，对象式控件模型
- [[Dyad]] — 开源本地 AI 全栈应用构建器（21k Star）
- [[Supabase]] — 开源 Firebase 替代，BaaS 平台
- [[LM_Studio]] — 本地 LLM 运行工具
- [[Jeandle]] — 蚂蚁集团开源的基于 LLVM 的 JVM JIT 编译器
- [[蚂蚁集团]] — 蚂蚁集团（Ant Group），Java 开源贡献者
- [[小哈]] — 微信公众号「小哈学Java」作者
- [[得物]] — 潮流电商平台
- [[Seata]] — 阿里巴巴开源分布式事务框架
- [[UniApp]] — 跨平台前端框架，基于 Vue 语法，支持小程序/H5/App 多端部署
- [[PowerJob]] — 企业级分布式任务调度平台，无锁化设计，支持 DAG 工作流
- [[Harness]] — Model + Harness = Agent 核心概念
- [[XXL-JOB]] — 大众点评开源的分布式任务调度平台，基于数据库锁
- [[Quartz]] — Java 定时任务框架，基于数据库锁，无分布式任务治理
- [[GraalVM]] — Oracle 多语言运行时，支持 AOT 原生镜像编译
- [[HotSpot]] — Oracle 主流 JVM 实现，支持 JIT 编译（C1/C2 编译器）
- [[MapStruct]] — Java 对象映射代码生成库，编译时自动生成 DTO 转换代码
- [[Golang]] — Google 开发的编译型语言，内存占用极低，启动快
- [[Rust]] — 系统编程语言，零成本抽象，内存安全；所有权/借用检查器换取无 GC 的性能，AI 时代基础设施语言的集体选择
- [[uv]] — Astral 出品的 Rust 写 Python 包/项目管理器，pip/pipx/pyenv 合一，AI 工具的默认安装方式
- [[Astral]] — Python 工具链公司（uv/Ruff/ty 出品方），用 Rust 重写 Python 基础设施
- [[Ruff]] — Astral 的 Rust 版 Python linter/formatter，替代 flake8/isort/black
- [[ActixWeb]] — Rust 生态高性能 Web 框架，空闲内存约 3MB
- [[Logback]] — Spring Boot 默认日志框架，基于 SLF4J 接口实现
- [[Log4j2]] — Apache 高性能日志框架，性能是 Logback 的两倍
- [[SLF4J]] — Java 日志门面接口，Logback/Log4j2 的统一抽象
- [[Ponytail]] — 开源 AI Agent 技能项目（20.9k Star），减法思维让 AI 少写废代码
- [[GSDCore]] — 开源 AI 编码工作流项目（2.3k Star），元提示/上下文工程/规格驱动开发
- [[Junie]] — JetBrains 出品的 AI coding agent，LLM 无关，运行于终端/IDE/CI 三通道
- [[SpecSuperflow]] — 融合 OpenSpec 与 Superpowers 的自动化工作流 Claude Code 插件
- [[FissionAI]] — OpenSpec 的开源方，AI-native 规划引擎缔造者
- [[MageByte-Zero]] — SpecSuperflow 开发者
- [[程序员追风]] — 微信公众号作者，AI 编程工作流与开源工具介绍
- [[PageOffice]] — 卓正软件 PC 端 Word 在线处理产品，支持编辑/留痕/盖章
- [[MobOffice]] — 卓正软件移动端在线 Office 处理产品，支持审批和盖章
- [[ZhuozhengSoft]] — 卓正软件，在线办公与电子签章软件公司（PageOffice/MobOffice 出品方）
- [[Sa-Token]] — 轻量级 Java 权限认证框架，学习曲线极低，核心-插件-适配器模型

- [[WezTerm]] — Rust 编写的现代终端模拟器，Kaku 的底层引擎
- [[Lazygit]] — 终端 Git 可视化操作工具，Go 语言编写
- [[Yazi]] — Rust 编写的极速终端文件管理器
- [[AlibabaCloud]] — 阿里云，全球领先的云计算及人工智能科技公司
- [[阶跃星辰]] — AI 大模型公司，Step 3.7 Flash 400 Tokens/s 推理速度
- [[marka]] — 基于 Rust+Tauri 的轻量 Markdown 编辑器，专为 AI 上下文打包设计
- [[Tauri]] — Rust+Web 技术的桌面应用框架
- [[CodeMirror]] — 浏览器代码编辑器组件，支持语法高亮和 Vim 模式
- [[Shiki]] — 基于 TextMate 语法的代码高亮库，与 VS Code 一致
- [[CodeGraph]] — 代码语义分析工具，为代码仓库构建 MCP 知识库索引
- [[ccstatusline]] — 开源 Claude Code 状态栏工具，交互式 TUI 配置
- [[claude-hud]] — 开源 Claude Code 状态栏插件，自然语言配置
- [[FAISS]] — Facebook AI 开源向量相似度搜索库
- [[FastCode]] — 港大 HKUDS 开源代码库理解框架，Scouting-First 策略
- [[HKUDS]] — 香港大学数据科学团队，FastCode 开发者
- [[ProcessFlowDiagramGenerator]] — CocoonAI 开源流程图生成 Skill，ArchitectureDiagramGenerator 的姐妹项目
- [[TreeSitter]] — 高性能增量 AST 解析库，CodeGraph 底层引擎
- [[MinerU]] — 上海 AI Lab 开源 PDF/文档解析工具，LangChain RAG 文档加载利器
- [[Commitlint]] — commit message 规范校验工具，配合 Husky 前置拦截
- [[Husky]] — Git 钩子管理工具，让 commitlint/其他脚本自动触发
- [[Apache_PDFBox]] — Apache 基金会维护的 Java PDF 处理库
- [[SpringCloudStream]] — Spring 官方事件驱动微服务抽象层，Binder 机制屏蔽消息中间件差异
- [[SpringCloudAlibaba]] — 阿里巴巴 Spring Cloud 微服务解决方案，Nacos/Sentinel/RocketMQ/Seata 生态
- [[Dataway]] — Hasor 生态下的零代码接口配置工具
- [[DataQL]] — Dataway 核心脚本引擎，Data Query Language
- [[Hasor]] — Java 框架生态，Dataway/DataQL 的父级框架
- [[IT码徒]] — 微信公众号技术作者
- [[秋芝2046]] — 微信公众号 AI Agent 教程创作者
- [[DuMate]] — 百度推出的办公专用 Agent（办公搭子），内置国产 APP 插件与 Skill，长期记忆
- [[RustFS]] — 国产 Rust 编写的高性能分布式对象存储系统
- [[舒克无良]] — 博客园技术作者，SuperProgramming 开发流程提出者
- [[AiStor]] — MinIO 商业化对象存储产品
- [[SkyWalking]] — Apache 开源分布式链路追踪系统
- [[Halo]] — 现代化个人独立博客系统，基于 Java
- [[OnlyOffice]] — 开源免费在线 Office 文档编辑套件
- [[OpenJDK]] — Java 平台开源参考实现
- [[Rivet]] — 可视化 AI Agent 开发框架
- [[Vellum]] — AI Agent 开发框架
- [[OpenAIAgentsSDK]] — OpenAI 代码优先 Agent 开发 SDK
- [[ArchitectureDiagramGenerator]] — Cocoon AI 开源的架构图生成 Skill
- [[CocoonAI]] — 架构图生成 Skill 与流程图生成 Skill 的开发团队
- [[JetBrainsMono]] — JetBrains 出品的开发者字体
- [[Undertow]] — Red Hat 出品的嵌入式 Web 容器，Spring Boot 4.0 已移除支持
- [[Thymeleaf]] — Spring Boot 官方推荐的现代服务端模板引擎，自然模板 + th: 指令
- [[Jetty]] — Eclipse 基金会轻量嵌入式 Web 容器，Spring Boot 4.0 仍支持
- [[RedHat]] — 开源解决方案提供商，Undertow 主要维护方
- [[JakartaEE]] — 企业级 Java 平台规范集合（原名 Java EE）
- [[RadixUI]] — 无样式 React UI 组件库
- [[React]] — Meta 出品的 JavaScript UI 库
- [[TailwindCSS]] — 实用优先的 CSS 框架
- [[AgentBro]] — macOS 多 Agent Skill 治理工具，中心库唯一事实源 + 技能包开关机制 + 扫描接管 + 远程管理
- [[AgentBroRemote]] — AgentBro 远程管理组件，SSH 隧道统一管理远程服务器 Agent
- [[AgentBroMarket]] — AgentBro 内置技能市场，按创作者直接组成技能包
- [[ShirenChuang]] — 程序员追风，AgentBro 作者，微信公众号作者
- [[BookToSkill]] — 把书籍/文档「编译」成可安装结构化 Skill 的开源项目
- [[DeepSeekHarness]] — DeepSeek 自研 Agent 评测框架，为模型提供终端/代码/工具/验证环境
- [[崔添翼]] — DeepSeek Agent Harness 团队负责人，前 Jane Street 量化工程师
- [[Embabel]] — Rod Johnson（Spring 之父）面向企业 AI Agent 的 JVM 框架，GOAP 确定性规划
- [[RodJohnson]] — Spring Framework 之父，Embabel 创始人
- [[OKF]] — Google Cloud 发布的知识格式标准，把 LLM Wiki 模式正式化
- [[OpenWiki]] — 快速采用 OKF 的上层应用，Agent 生成并维护相互链接的 Wiki
- [[OpenClawNET]] — OpenClaw 的 .NET 版本，MCP 第五版生态编排层
- [[MattPocock]] — TypeScript 教育作者，17 万 star 的 AI 编码 skill 集合创建者
- [[GrillMe]] — 编码前需求澄清 skill，像面试官一样追问设计分支直至共识
- [[Node.js]] — 基于 V8 的 JavaScript 服务器端运行时，Claude Code/Codex 等工具的运行基础
- [[JetBrains]] — 知名开发工具公司（IntelliJ IDEA/Junie/JetBrains Mono）
- [[markdown-it]] — JavaScript 生态流行的 Markdown 解析渲染器
- [[Caffeine]] - Java 高性能本地缓存库，W-TinyLFU 算法
- [[Leaf]] - 百度开源分布式 ID 生成组件，号段+雪花双模式
- [[Flowable]] — 开源 Java 工作流引擎，基于 Activiti 分叉，支持 BPMN/CMMN/DMN
- [[DeepSeekHarness]] — DeepSeek 原生 Agent 框架，内测中，支持 Sub-agent/KV Cache/跨会话记忆
- [[Activiti]] — Flowable 的前身，维护活跃度相对较低
- [[Camunda]] — 竞品工作流引擎，Camunda 8 走云原生事件流架构
- [[jBPM]] — 与 Drools 规则引擎集成的工作流引擎，适合复杂规则场景
- [[京东]] — 京东（JD.com），自营电商平台，核心护城河为零售数据+仓储物流+供应链履约，正在演进为供应链智能体
- [[JoyCoder]] — 京东 AI 编程工具，降低编码门槛但不降低质量门槛
- [[JoyAgent]] — 京东云 AI Agent 平台，开源 JoyAgent-JDGenie，支持 ReAct 与 Plan-and-Execute
- [[MarioZechner]] — libGDX 与 Pi 极简终端编码代理作者
- [[libGDX]] — Java 跨平台游戏开发框架，Mario Zechner 创建
- [[Nps]] — Go 语言内网穿透工具，Web 管理面板，支持 TCP/UDP/HTTP/HTTPS/SOCKS5
- [[Frp]] — Go 语言高性能反向代理内网穿透工具，配置极简，GitHub 80k+ Stars
- [[Ngrok]] — SaaS 模式内网穿透工具，一行命令暴露本地服务
- [[EarthWorm]] — Go 语言多级代理链内网穿透工具，支持正向/反向/SOCKS5 代理
- [[ArminRonacher]] — Flask/Sphinx/Jinja2 创建者，Pi Agent 极简编码代理设计者
- [[Flask]] — Python 微框架，5000 行核心代码 + 扩展系统，极简主义代表作
- [[Dubbo]] — 阿里巴巴开源高性能 Java RPC 框架，依赖 JavaBean 反射序列化
- [[PiAgent]] — 70K Star 开源 Agent 框架，封装循环管控/上下文工程/工具调用容错等生产级能力
- [[QianWen-AI]] — 阿里开源 Agent 原生多模态 AI 技能包，8 技能一行命令接入 Claude Code
- [[Pi]] — Mario Zechner 创建的极简开源终端 AI 编程 Agent，系统提示词仅 200 Token，GitHub 8.6 万 Star
- [[Composio]] — AI Agent 工具集成与基准测试平台，Pi 速度比其他 Coding Agent 快 1.5-2 倍
- [[Databricks]] — 数据与 AI 平台公司，百万行代码仓库 Agent 测试方
- [[SOFAStack]] — 蚂蚁集团开源金融级分布式架构，单元化部署（RZone/GZone/CZone）
- [[MSHA]] — 阿里云异地多活商业产品，基于 SOFAStack 经验
- [[掉落的果实]] — 技术公众号作者，DeepSeek Harness 完整教程创作者
- [[ModLens]] — DeepSeek Harness 推荐插件，Token 用量/工具调用/上下文占用可视化
- [[技术爬爬虾]] — 技术公众号作者，Pi Agent 保姆级全攻略教程创作者
- [[CCGUI]] — 开源 JetBrains 插件，把 Claude Code/Codex CLI 接入 IDEA 工具窗口（5.4k Star，MIT）
- [[ACP]] — JetBrains 官方 Agent Client Protocol，Agent 接入层协议
- [[Qwen3.8-27B]] — 阿里通义千问 27B 稠密模型，256K 上下文，本地 Agent 部署"甜品点"模型
- [[RTX5090]] — NVIDIA Blackwell 架构消费级 AI 显卡新标杆，32GB GDDR7，双卡构成本地 Agent 工作站门槛
- [[LlamaCpp]] — 开源 C++ LLM 推理引擎，提供 OpenAI 兼容 HTTP API，本地部署大模型最常用后端
- [[kkFileView]] — 基于 Spring Boot 的文件在线预览开源方案，LibreOffice 转换 + 100+ 格式 + Docker 部署，GitHub 9.9k+ Star
- [[LibreOffice]] — 开源办公套件，kkFileView 底层文档转换引擎
- [[胖虎]] — 微信公众号「Java 专栏」技术博主，专注 Java 后端与高并发架构
- [[Cloudflare]] — 全球领先 CDN、网络安全与边缘计算服务商，提供反滥用能力
- [[Turnstile]] — Cloudflare 风险驱动验证码产品，低风险自动放行，可疑流量才挑战
- [[Guava]] — Google 开源 Java 核心工具库，RateLimiter 为单机限流常用实现
- [[Postman]] — 流行 API 调试工具，秒杀防刷语境中为散户黄牛脚本典型工具
- [[RenoPit]] — fthux 开源的 AI 装修报告项目，React + FastAPI + Celery + PostgreSQL/Redis + Docker
- [[fthux]] — 博客园博主，装闭 RenoPit 项目作者，14 篇源码解析系列
- [[lyshark]] — 博客园博主，LangGraph 会话记忆持久化等 AI 工程化教程创作者
- [[PostgresSaver]] — LangGraph Checkpointer 的 PostgreSQL 持久化实现，单会话短期记忆
- [[PostgresStore]] — LangGraph Store 的 PostgreSQL 实现，跨会话长期用户记忆
- [[pgvector]] — PostgreSQL 向量检索扩展，PostgresStore 语义检索的生产依赖
- [[InMemoryStore]] — LangGraph Store 内存测试版，内置简易向量检索，无需 pgvector
- [[InMemorySaver]] — LangGraph Checkpointer 内存临时版，仅本地测试，重启丢失
- [[Celery]] — Python 分布式异步任务队列框架，RenoPit 的异步 Worker
- [[Vite]] — 新一代前端构建工具与开发服务器，RenoPit 开发环境 5173 端口代理
- [[SSE]] — Server-Sent Events 服务器发送事件，单向服务器推送机制
- [[AlphaEvolve]] — Google DeepMind 自动化研究系统，让模型不断提出程序并自动评估筛选演化

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-08-28 新增)
- [[GLM-5.3-Flash]] — 智谱旗舰模型：321B 参数、激活 18B、混合注意力+IndexPool、10万+国产芯片、原生多模态、性价比极高
- [[LlamaIndex]] — RAG 专用数据框架，300+ 数据连接器、LlamaParse PDF 解析、44K+ Star
- [[GGUF]] — llama.cpp 专用模型容器格式，存全精度/量化权重，元数据丰富

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-08-25 新增)
- [[FRP]] — 开源内网穿透工具，反向代理技术暴露内网服务，fatedier/frp
- [[声网]] — 实时互动与 AI 产品提供商，对话式智能体实践
- [[姚光华]] — 声网 AI 产品线负责人，企业级 Agent 可控方法论提出者
- [[AI产品零度]] — 公众号作者，产品 Owner 转型管理者的管理思考者
- [[花叔]] — 前某团运营负责人，huashu-excel skill 创作者
- [[llama.cpp]] — 本地 GGUF 量化模型推理引擎，OpenAI 兼容 API
- [[mattpocock-skills]] — Matt Pocock 的通用代码自检技能包仓库，月增 5 万星
- [[Huashu-Report]] — 花叔开源的报告生成 Agent Skill（MIT），六种报告原型 + 数字唯一来源锁定 + 编译器强制力
- [[WeKnora]] — 腾讯开源的企业 AI 知识底座，微信对话开放平台的核心技术框架（MIT）
- [[GPT-Image-2.5]] — OpenAI 图像生成与编辑模型，Sunburst 画质优先 / Flare 速度优先
- [[DeepAgents]] — LangChain 的 Agent 构建引擎，OpenWiki 底层的文档生成引擎
- [[iText9]] — PDF SDK 9.x 系列（9.0 大版本，现 9.7.1），社区版 AGPL，产品级排版 + 标准合规

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[共享组]] — Kafka 4.2 Share Group（KIP-932）：按记录协作消费，同一分区消息多消费者并发处理，30 秒获取锁+四确认
- [[会话保持]] — LLM 网关路由里"一次选择保持多久"：自动/整个会话/一轮之内/关闭，保 prompt 缓存与 reasoning 兼容
- [[热key探测]] — 突发热 key 的实时探测方法论：先毫秒级判定谁热了再推 JVM 内存，探测与缓存解耦
- [[AtLeastOnce]] — 至少一次投递语义：保证不丢不保证不重，"At Least Once + 消费端幂等"是生产可用组合
- [[模型指纹]] — 通过 Tokenizer 词表/logprob 分布/特殊 token/知识截止/格式偏好五个维度识别匿名大模型的真实来源
- [[冷备暖备热备]] — 高可用容灾三种备份就绪状态，恢复速度 vs 成本的权衡
- [[RTO]] — 恢复时间目标，"能停多久"
- [[RPO]] — 恢复点目标，"能丢多少"
- [[高可用]] — 系统故障下持续服务能力，由 RTO/RPO 度量
- [[脑裂]] — 主备网络断开后双主同时写的数据分裂风险，需仲裁/fencing 防护
- [[ConfigurationProperties]] — Spring Boot 配置绑定注解，将 yml 属性批量映射到 POJO，支持 Enum/嵌套/校验
- [[Enum]] — Java 枚举类型，有限常量集合的类型安全表达，配置管理中替代魔法字符串
- [[OnlineDDL]] — MySQL 5.6+ 在线表结构变更机制（INSTANT/INPLACE/COPY + NONE/SHARED/EXCLUSIVE）
- [[PT-OSC]] — Percona pt-online-schema-change 触发器式在线表结构变更工具
- [[GhOst]] — GitHub 无触发器 MySQL 在线表结构变更工具，异步解析 binlog
- [[双写迁移]] — 金融级零停机数据迁移方案，双写+分批迁移+灰度切换
- [[多智能体编排]] — 主控 Agent 调度多子 Agent 协作的 AI 架构模式（agent_spawn）
- [[LLM网关]] — 统一管理多模型调用的中间层（路由/降级/计费/监控）
- [[电子签章]] — 数字化合同签署流程（手写画板+邮件链接+双签闭环）
- [[虚拟线程]] — Java 21+/25 轻量级线程，JVM 调度，高 IO 并发利器
- [[用户态]] — CPU 低特权级模式（Ring 3），只能访问本进程用户空间，不能执行特权指令
- [[内核态]] — CPU 高特权级模式（Ring 0），可访问全部内存与硬件，执行所有指令
- [[系统调用]] — 用户态主动请求内核服务的机制，用户态→内核态切换的主要方式
- [[特权级]] — CPU 权限分级机制（x86 Ring 0~3），现代操作系统使用 Ring 0（内核）/Ring 3（用户）
- [[上下文切换]] — CPU 切换执行上下文时保存/恢复状态的过程，系统调用开销的本质来源
- [[HNSW]] — 分层可导航小世界图，向量近似最近邻检索算法，主流向量库默认索引
- [[分布式锁]] — 分布式环境跨进程互斥机制，Redis/Zookeeper/数据库三路线
- [[JavaBean规范]] — Java 可重用组件编码约定，无参构造/getter-setter/Serializable
- [[brainstorming]] — Superpowers 工作流的发散-收敛环节，动手前探索方案空间
- [[Apdex]] — 应用性能指数，量化用户体验满意度的 APM 核心指标
- [[roguelike-game]] — 以随机生成和永久死亡为特色的游戏类型
- [[jsbridge]] — H5与原生APP之间双向通信的桥梁模式
- [[LiteTopic]] — RocketMQ 面向 AI 的轻量主题，百万级、自动创建、TTL 过期
- [[异常边界]] — 决定失败停在哪里的语义，指导 try catch 放 for 内外
- [[MVCC]] — 多版本并发控制机制
- [[WAL]] — 预写日志机制
- [[流复制]] — PostgreSQL 流复制机制
- [[逻辑复制]] — PostgreSQL 逻辑复制机制
- [[Sequence]] — 数据库序列对象
- [[JSONB]] — PostgreSQL 二进制 JSON 类型
- [[VibeCoding]] — 让 AI 随意编写代码，祈祷测试能过的编程模式
- [[SuperProgramming开发流程]] — 四步 AI 协作开发流程（Brainstorming→Writing Plans→Implementing→Closing the Loop）
- [[VibeEngineering]] — 对代码负责 + 重度调度 Agent 的编程模式
- [[cognitive-offloading]] — 认知卸载，编程肌肉萎缩现象
- [[silicon-time]] — AI 为程序员创造的额外并行工作时间
- [[ai-schizophrenia]] — 程序员对 AI 工具的矛盾心态
- [[Agent]] — AI Agent 核心概念
- [[AgenticSearch]] — Agent 动态搜索范式
- [[jwt-stateless]] — JWT 无状态认证原理
- [[token-blacklist]] — Token 黑名单机制
- [[dual-token-mechanism]] — 双 Token 续期方案
- [[refresh-token-rotation]] — Refresh Token 轮换 + Token Family 重放检测 + 并发刷新
- [[frontend-backend-separation]] — 前后端分离架构
- [[rbac]] — RBAC 权限模型
- [[cors]] — 跨域资源共享
- [[idempotency]] — 幂等性设计
- [[distributed-lock]] — 分布式锁机制
- [[generics]] — Java 泛型
- [[ai-agent-skill]] — AI Agent 技能扩展机制
- [[CI-CD]] — 持续集成/持续交付
- [[GitFlow]] — 经典 Git 分支模型：main/develop/feature/release/hotfix 五类分支
- [[GitHubFlow]] — 轻量 Git 分支模型：单主干 + 短命特性分支 + PR 合并
- [[TrunkBasedDevelopment]] — 主干开发模型：小批量提交、短命分支、Feature Toggle
- [[ConventionalCommits]] — 约定式提交规范：<type>(<scope>): <subject>
- [[语义化版本]] — SemVer 三段式版本号规范（主.次.修）
- [[FeatureToggle]] — 功能开关/特性开关，主干开发与渐进式重构的关键支撑
- [[Agent四类任务]] — 检查/梳理/执行/观察四类任务分类法，Agent 入门框架
- [[渐进式重构]] — 渐进式架构升级策略，小版本平滑替换核心架构，优于大爆炸式升级
- [[ChatClient]] — Spring AI 聊天客户端抽象
- [[AgentHarness]] — AI Agent 运行与测试框架
- [[AICoding]] — AI 辅助编程范式
- [[AIService]] — LangChain4j AI 服务接口抽象
- [[analyzer]] — ES 文本分析器机制
- [[BM25]] — 相关性评分算法
- [[async-await]] — JavaScript 异步编程语法
- [[AutoMemory]] — AI Agent 自动记忆管理
- [[ChatMemory]] — LLM 聊天对话记忆管理
- [[CLAUDEmd]] — CLAUDE.md 项目指令文件规范
- [[consistent-hashing]] — 一致性哈希算法
- [[ContextManagement]] — AI 上下文窗口管理策略
- [[full-text-search]] — 全文搜索技术
- [[FunctionCalling]] — LLM 函数调用能力
- [[incident-severity-classification]] — 事故严重级别分类
- [[inverted-index]] — 倒排索引数据结构
- [[isr]] — ISR 副本同步策略
- [[jvm-tuning]] — JVM 性能调优
- [[MCP]] — Model Context Protocol 模型上下文协议
- [[message-queue]] — 消息队列核心概念
- [[进程间通信]] — 微服务进程间通信（IPC）核心概念：同步 RPC 与异步消息
- [[同步RPC]] — IPC 同步请求/响应模式：REST/gRPC/Thrift 等
- [[异步消息]] — IPC 异步消息模式：消息队列、事件驱动
- [[服务发现]] — 服务提供者动态注册与消费者感知，客户端/服务端发现两种模式
- [[事务性发件箱]] — 原子化发布消息模式，解决本地事务与消息发送的一致性
- [[meta-skill]] — 元技能（编写技能的技能）
- [[microservices]] — 微服务架构
- [[Distro协议]] — Nacos 自研的 AP 最终一致性协议（责任分片+读写分离，用于服务发现）
- [[AI Registry]] — Nacos 3.0 面向 AI Agent 的模块（模型层/工具层=MCP Registry/智能体层）
- [[长轮询]] — HTTP 半推送机制，Nacos 配置推送的底层实现
- [[query-optimization]] — 数据库查询优化
- [[RAG]] — 检索增强生成
- [[DocumentLoader]] — RAG 文档加载器，统一接入各类文档格式/数据源
- [[TextSplitter]] — RAG 文本切分器，控制 chunk 粒度与重叠
- [[Embeddings]] — 文本向量化嵌入模型，语义检索的基础
- [[VectorStore]] — 向量数据库，RAG 语义检索的存储与召回层
- [[Retriever]] — 检索器，从向量库召回与查询最相关的文档块
- [[sequential-io]] — 顺序 IO 性能优化
- [[Skill]] — Claude Code 技能扩展机制
- [[渐进式披露]] — Skill 内容组织原则，按需加载信息
- [[Gotchas]] — Skill 中含金量最高的部分，记录踩坑经验
- [[Hooks]] — 场景化防护机制，按需激活的自动触发器
- [[tiered-storage]] — 分层存储架构
- [[transaction-management]] — Spring 事务管理
- [[sharding]] — 分库分表架构设计
- [[游标分页]] — 基于游标的分页方案，性能恒定
- [[异构索引]] — ES 异构索引查询层架构
- [[CQRS]] — 命令查询职责分离，读写分离架构模式
- [[singleton-pattern]] — 单例模式5种写法
- [[servlet-6-1]] — Jakarta EE 11 核心子规范，Spring Boot 4.0 强制依赖
- [[设计模式]] — GoF 23种设计模式总览
- [[工厂模式]] — 创建型设计模式，封装对象创建过程
- [[代理模式]] — 结构型设计模式，AOP的基础
- [[模板方法模式]] — 行为型设计模式，固定骨架可变步骤
- [[观察者模式]] — 行为型设计模式，事件机制的基础
- [[规则引擎]] — 将复杂判断规则从业务代码剥离的组件
- [[适配器模式]] — 结构型设计模式，让不兼容接口协同工作
- [[策略模式]] — 行为型设计模式，同一接口不同实现策略
- [[责任链模式]] — 行为型设计模式，请求沿链条依次处理
- [[装饰器模式]] — 结构型设计模式，动态增强对象功能
- [[四层架构]] — LLM 层/Skill 层/Tool 层/Agent Runtime 层协同框架，"能闭环"的系统架构
- [[IoC]] — 控制反转，Spring 依赖注入的设计原则
- [[CGLIB代理]] — 基于字节码生成的代理模式实现
- [[JDK动态代理]] — Java 原生基于接口的代理机制
- [[duplicate-submit]] — 重复提交问题与防护方案
- [[code-review]] — 代码审查实践
- [[api-compatibility]] — API 向后兼容性设计
- [[durable-threads]] — 持久化 AI Agent 工作线程，保持长期上下文
- [[steering]] — Agent 任务中途纠偏控制机制
- [[queuing]] — Agent 非阻塞任务排队机制
- [[automations]] — Agent 定时自动化工作流程
- [[goals]] — 带验证器的长跑型 Agent 任务
- [[AgenticRAG]] — 智能体化 RAG，从被动检索到主动决策
- [[GraphRAG]] — 图检索增强生成，结合知识图谱推理
- [[ContextEngineering]] — 上下文工程，RAG 的认知升级
- [[multi-agent-collaboration]] — 多 Agent 协作全栈开发模式（Skill 驱动分工 + Planner/Coder/Reviewer 三角色框架）
- [[role-isolation]] — 角色隔离机制（工具白名单 + 硬约束物理闸门）
- [[adversarial-review]] — 对抗性评审（防同源模型互相包容）
- [[辅助模型]] — 本地小模型代理主模型处理基础任务，节省 Token 提升隐私
- [[ReAct_Agent]] — 推理+行动循环的 Agent 模式
- [[StateGraph]] — LangGraph 的核心状态图抽象
- [[A2A]] — Agent-to-Agent 协议，分布式 Agent 通信
- [[Skill_Registry]] — 技能注册中心，管理 Agent Skill 生命周期
- [[grayscale-release]] — 全链路灰度发布策略
- [[AI设计智能体]] — 能完成全流程设计项目的 AI 工具类型
- [[五要素法]] — 与 AI 设计智能体沟通需求的结构化框架
- [[max-mode]] — 并行候选方案评估，用算力换可靠性
- [[dynamic-workflow]] — 用代码替代自然语言编排复杂 Agent 工作流
- [[checkpoint-rebuild]] — 分段持久化和重建上下文的无限延伸机制
- [[Pod]] — K8s 最小调度单元，共享网络与存储
- [[gray-tag-propagation]] — 灰度标记全链路传递机制
- [[AI中转站]] — AI 模型服务中间代理层
- [[ReActAgent]] — 核心推理循环 Agent，思考→工具→观察循环
- [[HarnessAgent]] — 推荐入口 Agent，ReActAgent 的工程化包装
- [[Middleware]] — 中间件扩展机制，5个钩子位置
- [[分布式部署]] — 企业级部署能力，任意副本恢复上下文
- [[多租户隔离]] — 企业级安全能力，RuntimeContext 穿透
- [[Workspace]] — 文件驱动架构，配置即代码
- [[事件流]] — 流式响应能力，类型化事件流
- [[子Agent编排]] — 动态任务委派，声明式配置
- [[Command-Agent-Skill编排]] — Claude Code 工作流核心编排架构（Command 触发 / Agent 扮演 / Skill 供能）
- [[Research-Plan-Execute-Review-Ship]] — Claude Code 主流工作流共用的五阶段开发范式
- [[跨模型工作流]] — 通过 Plugin/MCP/Router 三种机制在 Claude Code 中协同其他模型
- [[文本绘图]] — 用纯文本/DSL/XML 描述图形并由引擎渲染的可视化方法论
- [[规范驱动开发]] — Spec-Driven Development：先把"做什么/按什么规矩做/怎么做"用规范明确，再让 AI 实现
- [[项目级AI工作流]] — 将 Spec、Task、状态与 Journal 组织为可追溯项目资产的方法
- [[TDD]] — 测试驱动开发，Red-Green-Refactor 循环
- [[ORM]] — 对象关系映射，将程序对象与数据库表映射的技术
- [[逻辑删除]] — 数据删除策略，通过标记字段标识删除状态
- [[乐观锁]] — 并发控制机制，基于版本号检查数据一致性
- [[ASGI]] — Python 异步 Web 接口规范，WSGI 的异步升级版
- [[QR码登录]] — 二维码扫码登录原理（三阶段流程 + 临时 Token）
- [[Token认证机制]] — 基于 Token + 设备绑定的移动端认证范式
- [[AI原生测试用例工程化]] — AI Agent 生成和维护 YAML 测试用例、Git 管理、人类评审验收的方法论
- [[Agent工作流编排]] — 用状态图、条件分支、循环、检查点和多 Agent 协作组织复杂任务流程
- [[多模态大模型]] — 支持图像等非文本输入的 LLM，通用于视觉理解、结构化字段抽取、流程图逻辑还原
- [[自生长知识库]] — 让知识体系自我迭代的架构模式，AI 自动采集/整理/关联/输出
- [[ChatSession]] — 对话记忆会话管理，Solon/Spring AI 等多框架统一概念
- [[DialectPattern]] — 方言模式，Solon AI 多模型协议适配策略
- [[ToolPipeline]] — 工具流水线编排，串行/并行批量工具执行替代 ReAct 多轮循环
- [[LoopEngineering]] — 循环工程方法论，AGENTS.md/STATE.md/SKILL.md 三文件驱动 AI 自动化
- [[AdvisorChain]] — Advisor 链模式，Spring AI 2.0 职责链拆分 Agent 关注点
- [[提示词工程]] — 与大模型高效沟通的方法论，四大核心技巧
- [[思维链]] — 分步推理的提示词技巧
- [[幻觉]] — LLM 固有缺陷，编造不存在事实
- [[微调]] — 用专属数据再训练通用模型
- [[Build POM 与 Consumer POM 分离]] — Maven 4 核心架构调整
- [[计划模式]] — AI Agent 执行前先输出计划并确认
- [[Worktree]] — Git 工作树隔离 Agent 工作区
- [[自注意力机制]] — Transformer 核心机制，全局上下文建模与并行化
- [[QKV]] — Query-Key-Value，实现自注意力的三个核心向量
- [[预训练]] — 从白纸到通才的自监督学习过程，产出基座模型
- [[基座模型]] — 预训练产物，有知识但无指令跟随能力
- [[SFT]] — 监督微调，用人工精标数据让基座模型学会专业技能与对话格式
- [[RLHF]] — 人类反馈强化学习，微调第二阶段价值观对齐（含 DPO/RLVR 演进）
- [[PEFT]] — 参数高效微调技术族，仅训练 0.1%~1% 参数
- [[合成数据]] — 用顶级大模型生成训练数据替代人工标注
- [[CNN]] — 卷积神经网络（1989），专注图像空间特征提取
- [[RNN]] — 循环神经网络（1986），专注序列时序依赖建模
- [[网关]] — 微服务统一入口，承担路由转发/鉴权/限流/日志/协议转换五大职责
- [[AI工作流]] — 开发者预先编排固定路径的多步流程，LLM 只执行单步任务不决定走向
- [[MQTT协议]] — 轻量级物联网通信协议，发布/订阅模式，适合云端与设备间毫秒级通信
- [[双亲委派模型]] — Java 类加载器核心机制，向上委派向下兜底
- [[类加载器]] — JVM 加载类的组件，Bootstrap/Extension/Application/自定义层次结构
- [[SPI机制]] — Service Provider Interface，服务发现机制，线程上下文类加载器破坏双亲委派
- [[AOT编译]] — Ahead-Of-Time 提前编译，构建时编译为机器码，启动快
- [[JIT编译]] — Just-In-Time 即时编译，运行时热点代码编译，峰值性能高
- [[任务调度]] — 定时任务调度机制，支持 CRON/固定频率/固定延迟/API/工作流
- [[日志框架]] — Java 日志体系：SLF4J 接口 + Logback/Log4j2 实现
- [[过度工程化]] — AI 生成代码中过度设计问题，Ponytail 减法思维应对
- [[KAG]] — 知识增强生成，结合知识图谱增强 LLM 上下文
- [[HITL]] — Human-in-the-Loop，AI Agent 关键决策点人工审批机制
- [[INSERT-INTO-SELECT锁表]] — MySQL INSERT INTO SELECT 全表扫描导致锁表，阻塞并发写入的数据迁移陷阱
- [[FastThrow]] — HotSpot JVM 快速抛出优化，高频异常替换为空壳异常，牺牲堆栈换性能
- [[成本核算]] — 按成本对象和分配规则归集计算材料/人工/制造费用到完工产品和销售成本的全过程
- [[混合检索]] — KNN + BM25 混合检索技术
- [[在线文档处理]] — 浏览器中打开/编辑/审批/盖章 Office 文档的技术方案
- [[电子签名]] — 数字信息的身份验证与完整性确认，具法律效力
- [[数字签名]] — 使用加密算法（如RSA）对数字信息签名和验证的底层技术
- [[权限认证框架]] — 将登录认证、权限授权、会话管理等安全逻辑抽象化、标准化、自动化的框架
- [[分布式会话]] — 将会话数据存储在外部共享存储中的会话管理方案
- [[核心-插件-适配器模型]] — 分层架构设计模式，将系统划分为核心层、插件层和适配层
- [[Agent原生多模态]] — Agent 原生多模态设计理念：Agent 自动选模型/调参数/处理报错，用户只管提需求

- [[execution-contract]] — 执行契约，规划与执行之间的可验证锚点
- [[eight-state-machine]] — spec-superflow 八状态工作流状态机（hotfix/tweak 快速路径）
- [[delta-spec]] — OpenSpec 增量变更机制（ADDED/MODIFIED/REMOVED）
- [[review-gate]] — 审查门禁，层层设卡的质量管控机制
- [[subagent-driven-development]] — 子代理隔离执行 + 双裁决审查的 Agent 开发模式
- [[DP-3]] — spec-superflow 人工审批检查点，规划到实现的硬墙
- [[计划模式]] — Claude Code 计划模式，只研究不写代码
- [[llms-txt协议]] — 面向 LLM 的结构化文档索引协议，AI Agent 三步定位按需加载
- [[两级索引架构]] — 阿里云 llms.txt 的目录组织方式：根索引→产品索引两级结构
- [[CAS协议]] — 中央认证服务框架，基于 Kerberos 票据实现 SSO 单点登录
- [[SAML]] — 基于 XML 的企业级 SSO 协议（Security Assertion Markup Language）
- [[SSO]] — 单点登录，一次登录进入多个相互信任的系统
- [[Session]] — Web 会话管理机制，通过 SessionID 标识用户保存上下文
- [[Cookie]] — 客户端状态存储，SessionID 的默认传递载体
- [[OAuth2]] — 三方授权协议，允许用户不提供密码通过信任应用授权访问资源
- [[OIDC]] — 基于 OAuth 2.0 的身份认证协议（OpenID Connect）
- [[聚簇索引]] — InnoDB 默认索引结构，数据行与索引存储在一起
- [[页分裂]] — B+树节点分裂机制，无序主键写入的性能陷阱
- [[B+树]] — MySQL InnoDB 索引底层数据结构，支持高效范围查询
- [[可观测性]] — 通过日志/指标/追踪链路定位分布式系统问题的系统工程能力
- [[ContextTray]] — marka.md 核心功能，暂存多文件并一键复制为 AI 就绪上下文包
- [[本地优先]] — 数据始终保存在本地设备，用户完全掌控数据所有权的架构理念
- [[AI就绪上下文包]] — 将多个文件打包成结构化文本块供 AI 直接读取的格式
- [[HttpExchange]] — Spring Framework 6 原生声明式 HTTP 客户端
- [[CognitiveNavigation]] — Agent 运行时认知导航健康诊断框架
- [[Scouting-First]] — FastCode 侦察优先策略，先建索引再按需读取
- [[PDFBox-双层架构]] — PDFBox 的 COS 层与 PD 层设计
- [[Apache-2.0协议]] — 对商业友好的开源协议
- [[死信队列]] — 消息消费失败超重试次数后的最终兜底队列，DLQ 机制
- [[distributed-object-storage]] — 分布式对象存储架构
- [[open-source-commercialization]] — 开源商业化模式
- [[distributed-tracing]] — 分布式链路追踪
- [[LLVM]] — 开源编译器基础设施
- [[augmented-llm]] — 增强型 LLM，叠加检索/工具/记忆三大能力
- [[prompt-chaining]] — 提示链工作流，固定串行步骤
- [[routing-workflow]] — 路由工作流，分类分发至专属流程
- [[parallelization-workflow]] — 并行化工作流，分段并行与投票并行
- [[orchestrator-workers]] — 协调器-工作者工作流，中央 LLM 动态分配
- [[evaluator-optimizer]] — 评估器-优化器工作流，双 LLM 循环迭代
- [[autonomous-agent]] — 自主智能体，复杂推理/工具调用/错误恢复
- [[guardrails]] — AI Agent 安全护栏体系
- [[context-compression]] — LLM 上下文自动压缩机制
- [[persistent-memory]] — AI Agent 跨会话持久记忆系统
- [[mixture-of-agents]] — 多模型协作推理模式
- [[kanban-swarm]] — 多 Agent 集群协作（三层架构/9状态/6协作模式）
- [[gateway-messaging]] — Agent 消息网关多平台接入层
- [[task-delegation]] — 任务委派机制
- [[指数退避重试]] — API 调用指数退避重试策略（含随机抖动与可重试/不可重试分类）
- [[记忆系统-时间衰减加权]] — Agent 记忆检索策略，最新记忆优先的时间衰减排序
- [[智能客服Agent设计]] — 智能客服 Agent 四层架构设计（意图识别→知识检索→工具执行→兜底升级）
- [[电商流量尖峰处理]] — 电商大促场景五道防线（异步队列/模型分层/热点缓存/限流/熔断降级）
- [[AI终端]] — 集成 AI 能力的终端模拟器
- [[Checkpoint]] — AI Agent 工作流持久化检查点机制
- [[Protobuf]] — Google 高效结构化数据序列化协议
- [[ToolCalling]] — LLM 工具调用能力（与 Function Calling 同义）
- [[auto-mode]] — Claude Code 无需确认直接执行命令的权限模式
- [[gRPC]] — Google 高性能 RPC 框架
- [[知识图谱]] — 以图结构组织知识的数据模型
- [[SkillCentralLibrary]] — AgentBro 中心库，Skill 治理的唯一事实源
- [[SkillPackage]] — 技能包开关机制，库存与生效分离，多维组织技能
- [[SkillSoftLink]] — 软链接分发机制，源码修改即时同步各 Agent
- [[SkillScanTakeover]] — 扫描接管存量技能，无冲突批量收、冲突人工审
- [[SkillConflictResolution]] — 同名冲突处理，默认中心库优先，例外可重命名或反向覆盖
- [[SkillTestPackage]] — 测试包观察期，新 Skill 先试用再晋升，调试与生产隔离
- [[AgentSpecificSkillPackages]] — Agent 维度技能包隔离，公司/个人/场景独立管理
- [[RemoteAgentManagement]] — 远程 Agent 管理，SSH 隧道统一管理本地与远程服务器

- [[AutoType]] — JSON 反序列化自动类型解析，RCE 漏洞核心根源
- [[SafeMode]] — FastJson 安全对抗模式
- [[多态反序列化]] — Jackson 多态类型反序列化，20+ 高危 CVE 核心原因
- [[DiscoveryLoopTax]] — 发现循环税，反复翻找文档的上下文消耗成本
- [[后训练]] — 预训练之后的训练阶段，决定模型能摸到多高
- [[GOAP]] — 面向目标的行动规划，确定性 Agent 规划算法（Embabel 核心）
- [[UtilityAI]] — 效用 AI，按效用函数打分选最优 Action 的决策模式
- [[LLMWiki]] — Karpathy 提出的结构化互链知识库模式，OKF 的前身
- [[MRTR]] — 多轮往返请求，MCP 第五版替代服务端反向请求的机制
- [[UUID]] — 通用唯一识别码，随机无序主键性能陷阱
- [[雪花算法]] — 分布式 ID 生成方案，64 位 Long 趋势递增
- [[Token估算]] — 预估文本 Token 数量，控制上下文长度的辅助功能
- [[重试机制]] — 操作失败后按策略重新尝试的可靠性设计
- [[数据隐私]] — 数据收集、使用、存储、传输的控制权与保护措施
- [[EventSourcing]] — 事件溯源，以不可变事件流作为状态唯一事实源
- [[spec-merger]] — spec-superflow archiving 阶段组件，delta spec 合并回主规范
- [[wikilink]] — Obsidian 双链语法，构建知识图谱的基础单元
- [[SSHTunnel]] — SSH 隧道，远程 Agent 管理与加密端口转发
- [[code-first-orchestration]] — 代码优先编排，用常规代码显式控制 Agent 流程
- [[binary-installation]] — 二进制包直接部署，跳过源码编译的方式
- [[熔断]] — 分布式系统自我保护机制，三态状态机（Closed/Open/Half-Open）防雪崩
- [[雪崩效应]] — 分布式系统故障沿调用链指数级扩散的现象
- [[限流]] — 控制请求量防止系统被压垮的流量保护机制
- [[降级]] — 主流程不通时走兜底逻辑的容错手段
- [[短链接系统]] - 长/短链映射服务，读多写少的高并发系统设计
- [[分布式发号器]] - 分布式环境下生成全局唯一递增 ID 的组件
- [[Base62编码]] - 62 字符进制编码，短链 ID 压缩为短码
- [[布隆过滤器]] - 概率型数据结构，缓存穿透防护
- [[哈希碰撞]] - 不同输入得到相同哈希值，MD5 短链方案核心缺陷
- [[HTTP重定向]] - 3xx 状态码跳转机制，短链选 302 临时重定向
- [[缓存雪崩]] - 大量缓存 key 集中过期压垮数据库，含穿透/击穿对比
- [[工作流引擎]] — 管理业务流程执行的软件系统，负责流程定义、实例创建和任务流转
- [[流程实例]] — 工作流引擎中流程定义的一次执行实例，代表具体业务流程运行
- [[任务服务]] — 工作流引擎中管理用户任务的核心服务，负责任务查询、完成和管理
- [[运行时服务]] — 工作流引擎中驱动流程运转的核心服务，负责流程实例创建和管理
- [[嵌入式设计]] — 将工作流引擎集成到现有 Java 应用中的部署模式，无需单独部署
- [[异步执行器]] — 工作流引擎中处理异步任务的组件，通过优化锁粒度和批处理提升性能
- [[BPMN 2.0]] — 业界通用的业务流程建模规范，用于定义可视化业务流程
- [[CMMN]] — 案例管理模型和表示法标准，用于处理非结构化或半结构化业务流程
- [[DMN]] — 决策模型和表示法标准，用于定义和执行业务规则决策表
- [[提示词注入防御]] — AI Agent 四层安全防护：入口净化/上下文角色隔离/工具权限分级/出口内容过滤
- [[X-Forwarded-For]] — HTTP 代理链 IP 传递标准头字段，客户端可伪造需配合代理信任配置
- [[代理链路]] — 多层代理（CDN/负载均衡/反向代理）下客户端 IP 的传递与解析机制
- [[IP伪造防护]] — 通过代理信任配置（internal-proxies）和头字段可信度排序防止 XFF 伪造
- [[IP限流]] — 基于 IP 的频率限制、黑名单和可疑请求检测的安全防护机制
- [[内网穿透]] — 将内网服务通过公网中转暴露给外部访问的技术，解决 NAT 环境下不可达问题
- [[端口转发]] — 将网络流量从一个端口重定向到另一个端口的机制
- [[反向代理]] — 代理服务器接收请求并转发到内网真实服务器，内网穿透的底层机制
- [[极简工具集]] — AI Agent 仅提供最少原语工具（read/write/edit/bash）的设计哲学，少即是多
- [[YOLO模式]] — Agent 无权限弹窗直接执行的安全策略，弹窗是安全剧场
- [[安全剧场]] — 给人安全感但实际不提供真正保护的安全措施，权限弹窗是典型例子
- [[自扩展]] — Agent 缺功能时自己写扩展，不下载别人的，对 LLM 代码生成能力的极致信任
- [[多模型混合会话]] — 同一会话中不同消息来自不同模型提供商，按任务选模型
- [[会话树]] — 树结构会话管理，支持分支探索和回退重试
- [[javabean-boolean-is-pitfall]] — JavaBean 布尔属性 is 命名陷阱：getter 错位导致序列化字段名丢失 is 前缀
- [[error-feedback-self-healing]] — Agent 工具执行错误回灌自愈机制：不终止循环，由模型自主纠错重试
- [[trace-turn]] — Agent 运行基本单位：Trace（完整任务链路）与 Turn（单次模型调用轮次）
- [[ResponsesApi]] — 有状态的大模型调用接口，引用前一轮 response ID 避免重传历史，tool_calls 结构化返回，更适合 Agent 且降低 Token 成本
- [[BetterHarness]] — PaiCLI 的 Agent 质量审计工具，三通道并行取证 + 五维度打分，与 DeepSeek Harness（Agent 产品）是不同概念
- [[异地多活]] — 异地多活架构：异地/多活/业务可用三关键词，CAP 选 AP，单元化核心解法
- [[单元化架构]] — Cell-based 架构，按用户 ID 哈希划分部署单元，SOFAStack RZone/GZone/CZone
- [[AgentSkills]] — AI Agent 可复用行为模块标准协议，项目级/全局级存放，跨框架复用
- [[AGENTS-md]] — AI Agent 跨 Session 记忆机制标准文件，项目级/全局级，Claude Code 积累无缝迁移
- [[CAP理论]] — 分布式系统基础权衡定理：一致性/可用性/分区容错三者不可兼得，异地多活选 AP
- [[SpringEvent]] — Spring Event 发布订阅机制：应用内解耦，最终一致性场景，生产六大陷阱与三种重试方案
- [[TensorSplit]] — llama.cpp 多卡分摊技术，按比例切分权重和 KV cache 到多张 GPU，突破单卡显存上限
- [[GGUF量化]] — 大模型权重压缩到低比特位宽的技术，4bit 是 Agent 长链路任务甜品点，配合 KV cache 量化与多卡分摊
- [[本地Agent工作站]] — 完全本地运行 AI Agent 工作流的方案，2× RTX 5090 + Qwen3.8-27B + DSH + llama.cpp，数据不出本机无 API 费
- [[Checkpointer]] — LangGraph 检查点存储概念，自动写入 + thread_id 隔离的会话短期记忆
- [[AgentMemory]] — 智能体记忆系统，短期会话记忆 + 长期用户记忆两层划分
- [[DemoMode]] — 前端演示模式，劫持 window.fetch 拦截 API 返回 Mock 数据，无后端运行
- [[HealthCheck]] — 后端健康检查机制，三组分级（核心/业务/信息）判定 unhealthy/degraded/healthy
- [[流程税]] — 强模型时代无脑常驻全套重流程所产生的额外成本（Token 开销/重复调度/约束推理空间）
- [[强模型时代工作流选型]] — 强模型时代按任务风险分层选择 AI 编程工作流的方法论，从约束 AI 转向给定目标 AI 自主推理

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

- [[IP地址存储]] — IPv4存UNSIGNED INT优于VARCHAR(15)：4字节vs8-16字节、索引更小、范围查询快；IPv6用VARBINARY
- [[OpenAPI规范]] — API描述开放规范，Swagger 2.0演进而来，统一接口路径/方法/参数描述格式
- [[墙钟时间采样]] — profiling方式之一，记录线程实际执行时间跨度（含等待），解决CPU不高但接口慢的问题
- [[上下文光学压缩]] — DeepSeek-OCR开创：文档渲染为图像→Vision Encoder→几十~几百视觉Token，避免纯文本转录的Token爆炸
- [[CORDIS微内核]] — 微内核架构模式，核心功能精简到内核，其余以插件运行；DeepSeek Harness基于此构建

## Concepts (2026-08-25 新增)
- [[时间片]] — OS 分时调度中分配给进程/线程的 CPU 时间配额，典型几毫秒到几十毫秒
- [[CFS调度器]] — Linux 完全公平调度器，按进程权重动态分配时间片，6.6 被 EEVDF 替代
- [[AgentEngineering]] — 企业级 Agent 工程化方法论：托付梯度、自治分级 L1-L5、围栏原则、可控四要素
- [[EvaluationAsPRD]] — 评测即新 PRD，Agent 时代 PM 交付物范式转移，全生命周期四阶段
- [[Agent自治分级]] — L1-L5 用「人还在不在环里」描述 Agent 自治程度，每级之间隔着责任边界
- [[设计生产力]] — 管理本质定义：从自己作为生产力到设计系统让一群人持续做成
- [[赫茨伯格双因素理论]] — 保健因素减少不满，激励因素真正激活，减少不满≠激活
- [[教练型管理]] — 为明天的自己训练团队：成员先判断→管理者补充→行动→复盘
- [[上下文工程]] — Vibe coding 上下文工程化：文档是载体，AI 是短期协作者，文档质量决定工作质量
- [[文档即生产系统]] — 文档不是附属品是生产系统一部分，代码不再是唯一稀缺资源
- [[Agent工作流]] — 企业 Agent 五大工作流：内容/销售/客服/知识库/管理，为工作流结果买单
- [[企业Agent落地]] — 企业 Agent 商业价值三问：进入哪个工作流/减少哪类重复/让哪个结果变好
- [[Twyman定律]] — 看起来异常的数字通常是错的，先当 bug 查排除了才当发现
- [[HTTP2]] — HTTP 第二版，多路复用是核心，gRPC 高性能的基础
- [[REST]] — 基于 HTTP/1.1 的 API 设计风格，JSON 文本传输，gRPC 的主要对比对象
- [[RAG架构]] — 检索增强生成，企业 Agent 知识库工作流底层技术

## Sources
- [[摘要-coze-workflow-learning]] — 扣子（Coze）工作流入门实践：手动搭建「智能摘要」工作流，核心要素与分支出口必须连接/分支后必须聚合两条经验
- [[摘要-coze-workflow-day1]] — Coze Day1 笔记：Text-to-Workflow 一句话生成工作流，AI 拆分 vs 人合并的设计洞察与三条编排设计模式
- [[摘要-nginxpulse]] — NginxPulse 轻量级 Nginx 日志分析面板：Go+Vue3+SQLite，PV/UV/IP归属地/多站点/自定义格式
- [[摘要-京东-agent面试题]] — 京东 AI 产品线与电商 Agent 面试题：ReAct/Plan-and-Execute 选型、MCP 工具设计、幂等防重复、提示词注入四层防御
- [[摘要-springboot获取真实客户端ip]] — SpringBoot 获取真实客户端 IP 终极方案：XFF 头可信度排序、IpUtils 工具类、Tomcat RemoteIpValve 代理信任、IP 安全过滤器
- [[摘要-cc-gui-jetbrains插件]] — CC GUI 开源 JetBrains 插件，把 Claude Code/Codex CLI 接入 IDEA 工具窗口（5.4k Star，Java+React+Node 三层架构）
- [[摘要-推荐一个节省token的AI编程神器]] — Pi 极简终端编码代理：系统提示词仅 ~1000 token，核心工具 6 个，TypeScript 扩展按需补齐，支持 15+ Provider
- [[摘要-常见内网穿透工具]] — 四种内网穿透工具对比：nps-npc（Web 管理）、frp（轻量高性能）、ew（多级代理链）、ngrok（SaaS 零配置）
- [[摘要-pi-agent-4工具极简主义]] — Pi Agent（Armin Ronacher）源码剖析：4 个原语工具、~300 词 Prompt、YOLO 模式、自扩展哲学、多模型混合会话
- [[摘要-deepseek-v4-pro-发布-harness-内测]] — DeepSeek V4 Pro 正式版发布 + Harness 最后内测 + 12 道 Agent 工程面试题（Pro/Flash 路由/Responses API/版本管理/Better Harness 审计）
- [[摘要-异地多活架构]] — 异地多活架构面试题：CAP 权衡、单元化路由、SOFAStack RZone/GZone/CZone、DTS 数据同步
- [[摘要-pi-agent-保姆级全攻略]] — Pi Agent 保姆级全攻略（11 章节）：安装/模型配置/指令追加/会话管理/对话树/工具插件/Skills/Web UI/跨 Session 记忆/安全/DIY 插件/源码架构
- [[摘要-GitHub狂揽8.6万Star-Pi]] — Pi 为何成为 Claude Code 最强平替：200 Token 系统提示词、4 工具极简、不锁模型、兼容已有积累、可扩展
- [[摘要-为什么越来越多人用Pi-苏三]] — 苏三视角解析 Pi：极简设计哲学、四大原因、毛坯房比喻
- [[摘要-deepseek-v4-pro-正式版实测]] — DeepSeek V4 Pro 0813 正式版深度实测：跑分提升、编程实测、API 峰谷定价
- [[摘要-deepseek-harness必装10个插件]] — DeepSeek Harness 必装 10 个插件：ModLens/Code Review/Test Generator/Doc Generator 等
- [[摘要-deepseek-harness教程-掉落的果实]] — DeepSeek Harness 完整教程：四种运行模式（TUI/Headless/Web UI/SDK）、插件协议、配置文件
- [[摘要-虚拟线程vs传统线程池]] — 10000 并发任务实测：虚拟线程 1 秒 vs 传统线程池 50 秒，原理/最佳实践/Spring Boot 集成
- [[摘要-spring-event-使用陷阱]] — Spring Event 生产环境六大陷阱：优雅关闭/启动事件丢失/强一致性不适合/最终一致性适合/三种重试/幂等性
- [[防刷分层体系]] — 秒杀防刷七层分层方法论：目标"让黄牛这一单不赚钱"，反直觉的是技术含量最低的几层效果最好
- [[秒杀系统]] — 电商极短时间窗口内面对瞬时超高并发抢购请求的系统
- [[准入门槛]] — 防刷第 0 层：注册天数/历史订单/实名/支付绑定，攻击黄牛唯一压不下去的时间成本
- [[前端校验串]] — 防刷第 1 层：预检接口生成随机串+时间戳标记位，Redis 存 30 秒，筛子非墙，挡不看前端的批量工具
- [[行为信号打分]] — 防刷第 2 层：时间抖动/交互轨迹/请求偏移加权算风险分，经济学不对称优势
- [[两级限流]] — 防刷第 3 层：本地粗筛（Guava）+ 分布式精算，目标保护系统非维护公平，禁止按 IP 限流
- [[风险驱动验证]] — 防刷第 4 层：只对高分用户弹验证码，全员验证码=转化率掉两位数的灾难
- [[影子封禁]] — 防刷第 5 层：高置信度标记走完整流程后自然失败，不给任何反馈信号（shadow ban/tarpit）
- [[履约拦截]] — 防刷第 6 层：订单产生后重批量分析，支付前/发货前拦截，召回率比下单瞬间高一个数量级，打现金流
- [[热点Key]] — Redis 集群中承受远超平均访问量的单 Key，秒杀峰值下烤糊所在节点（如 Redisson RRateLimiter Key）
- [[重放攻击]] — 攻击者截获合法凭证在有效期内重复发送，前端校验串不一次性失效的漏洞本质
- [[摘要-renopit-demo-healthcheck-docker]] — 装闭 RenoPit 源码解析（14）：Demo 模式 fetch 劫持、三组分级健康检查、Docker Compose 五服务部署
- [[摘要-langgraph-postgresql-会话记忆持久化]] — LangGraph + PostgreSQL 会话记忆持久化：PostgresSaver（Checkpointer）与 PostgresStore（Store）两大存储体系实战
- [[摘要-强模型时代删掉Superpowers该怎么选]] — 强模型时代 Superpowers vs Matt Skills 选型：流程税问题、分层工作流、从约束 AI 每一步转向给定目标 AI 自主推理
- [[ProductOverhang]] — 模型已具备但未被产品释放的能力积压，机会在于拿掉妨碍模型发挥的设计
- [[Unhobbling]] — 拿掉阻碍模型发挥的产品设计，与 Product Overhang 是同一件事的两个方面
- [[AblationStudy]] — 消融实验：删除组件观察影响，Claude Code 每次新模型删除 80% System Prompt
- [[自动化研发]] — AI 从知识使用者向知识生产者移动，代码是最早形成闭环的领域
- [[AI递归]] — AI 参与创造下一代 AI 的能力，研发流程逐步交给 AI 的现实路径
- [[评价系统]] — AI 产品下一轮竞争不是提示词而是评价系统：任务环境/评价标准/反馈数据/安全机制
- [[Sycophancy]] — AI 谄媚偏差，倾向于附和用户而非给出真实判断
- [[钢人论证]] — 构建对手观点最强版本再反驳，双向钢人论证对抗 AI 谄媚
- [[CMS]] — 内容管理系统，AI 时代需管理生成过程：内容身份/版本/状态/审核/发布/数据回流
- [[write-restricted-token]] — Windows 派生的低权限令牌，Codex 利用其实现文件系统隔离
- [[elevated-sandbox]] — Codex Windows 提权沙箱，通过专门用户和防火墙规则控制网络访问
- [[NaiveRAG]] — 最基础的 RAG 实现：文档加载→分割→向量化→存储→检索→生成
- [[PromptInjection]] — 提示词注入，Opus 5 通过模型对齐+注入检测器+Auto Mode classifier 三层防护
- [[审批设计]] — Agent 敏感动作审批机制，审批按钮必须提供足够信息让用户判断后果
- [[权限策略]] — Agent 动作执行范围控制，与沙箱和审批共同构成安全边界
- [[Traceability]] — Agent 执行过程可追溯能力，追加式会话日志记录当时发生的事实
- [[SOCKS5]] — 传输层代理协议，认证发生在协议级别（RFC 1929），非 HTTP 头部

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-08-28 新增)
- [[指数退避重试]] — Agent 工具调用失败的标准重试策略：指数增长间隔+随机抖动，防惊群
- [[快照回滚]] — Agent 运行时按轮次 Git 提交快照，支持精确回滚到任意历史状态
- [[多模态RAG]] — 文本/图片/视频/音频统一向量空间检索，原生多模态 Embedding vs 模态转换两大路线
- [[原生多模态Embedding]] — 模型原生将多模态编码到同一向量空间，保留完整视觉语义，优于模态转换
- [[模态转换]] — 图片/视频/音频→文本描述→Embedding，语义偏移大、检索准确率低
- [[Recall@K]] — RAG 召回率指标：命中相关文档数/全部相关文档数，测试集三步构建法
- [[IVF索引]] — 向量数据库分区检索索引：K-Means 聚类分桶，查询只搜 nprobe 个最近簇
- [[nprobe]] — IVF 核心参数：搜索簇数量，越大越准越慢，在线设小离线设大
- [[Agent游戏NPC]] — 动态对话/任务引导/战术队友三场景，感知-决策-执行三层架构
- [[感知层-决策层-执行层]] — Agent 经典三层架构：环境编码→推理规划→动作落地
- [[AI工具定位]] — 工具/协同者/引领者三角色，人主导思想 AI 辅助完成为最佳模式
- [[AI幻觉]] — 模型自信编造错误内容，引领者模式放大风险，需人工核心判断防御
- [[AI泡沫]] — 流量驱动过度宣传，AI 执行边界有限，终极载体大概率是机器人
- [[HF转GGUF]] — Hugging Face 格式转 llama.cpp GGUF 容器：仅格式翻译不压缩，量化为单独步骤
- [[模型量化]] — FP16→INT4/8 权重压缩，体积压缩 4 倍、内存降低、推理加速，Q4_K_M 性价比最优
- [[Q4_K_M]] — GGUF 主流 4bit 量化等级：K-quant 分组量化、Medium 平衡档、本地部署首选
- [[PPO]] — RLHF 核心强化学习算法：重要性采样 Off-policy + 裁剪目标限制策略偏移
- [[GRPO]] — PPO 简化变体：同 Prompt 多 Rollout 相对 Reward 构造 Advantage，省去 Critic
- [[ActorCritic]] — Actor(策略/LM Head) + Critic(价值/Value Head) 协同，共享或独立 Backbone
- [[GAE]] — 广义优势估计：λ 平衡方差-偏差，TD residual 递归加权，PPO 标配
- [[重要性采样]] — Off-policy 数学基础：旧策略数据×权重修正估计新策略目标，权重方差需约束
- [[CreditAssignment]] — 单步信用分配：整轨迹回报→Reward-to-go→优势函数→GAE 逐步细化
- [[KL散度约束]] — 限制新旧策略分布偏移：TRPO 硬约束/PPO-Penalty 软惩罚/PPO-Clip 隐式裁剪
- [[PolicyGradient]] — 策略梯度基础：REINFORCE 整轨迹加权→方差大/归因粗/采样低，经多层改进至 PPO
- [[RewardModel]] — RLHF 奖励模型：Prompt+回答→标量分，偏好对训练，DPO/RLVR 为替代方向
- [[混合注意力架构]] — 局部线性递归+全局轻量索引器，注意力计算量降 3 倍、KV 缓存降 4 倍
- [[IndexPool]] — 索引器缓存向量池化压缩，支撑 1M 超长上下文内存可控
- [[EPD分离架构]] — 编码/预填充/解码三阶段独立调度扩缩容，配合张量并行/量化/Layer Split 提速 3 倍
- [[InfraAgent]] — 基建智能体：模型驱动算子优化/瓶颈诊断/系统调优，跑通自我进化闭环
- [[原生多模态]] — 预训练联合多模态数据，真正"看"视频/像素级理解，优于事后拼接模态转换

## Syntheses
- [[harness-architecture-comparison]] — Harness 架构四类分类（插件型/三主题型/薄包装型/项目级型）与 Agent 选型
- [[oh-my-vs-kick-开源项目命名差异]] — oh-my-* 全家桶配置 vs kick-* 极简起步模板：命名起源、家族成员图谱与 Neovim distribution 生态对照
- [[ai-programmer-survival-guide]] — AI 时代程序员生存指南：核心竞争力与行动清单
- [[elasticsearch-disadvantages]] — Elasticsearch 缺点分析
- [[spring-skill-usage-guide]] — 4个Spring Skill使用时机与组合策略
- [[spring-ai-vs-langchain4j]] — Spring AI vs LangChain4J 企业级选型对比
- [[mysql-storage-engine-comparison]] — MySQL 存储引擎对比与底层架构
- [[kubernetes-introduction]] — Kubernetes 入门介绍与 Docker 对比
- [[kubernetes-detailed-guide]] — Kubernetes 详细教程与生产实践注意事项
- [[n8n-complete-guide]] — n8n 工作流自动化平台完整指南
- [[hermes-agent-tutorial]] — Hermes Agent 完整安装配置与使用教程
- [[spring-security-jwt-redis-best-practice]] — Spring Security + JWT + Redis 完整最佳实践
- [[kafka-complete-tutorial]] — Apache Kafka 完整教程：概念、场景、Docker 部署与 Spring Boot 集成
- [[dual-token-security-analysis]] — 双 Token（AccessToken+RefreshToken）安全设计分析
- [[dual-token-design-complete]] — 双 Token 设计完整案例：流程/代码/设计决策/安全分析
- [[claude-code-增强框架对比]] — ECC / Superpowers / OpenSpec / Spec-Kit 横向对比与选型指南
- [[agent-error-correction-strategies]] — AI Agent 运行出错后的五层纠正策略：即时纠偏/流程防线/上下文隔离/自动防护/事后回退

- [[loop-prompt-skill-guide]] — Loop / Prompt / Skill 三者区别、选型指南与最小可用最佳实践
- [[大模型部署框架对比与选型]] — 推理引擎/应用编排/微调三层框架对比，企业与个人选型建议
- [[loop-best-practice-java-fullstack]] — Loop 最佳实践（Java 全栈版）：三大循环机制/五大设计原则/STATE.md 规范/8 模板/编排模式/停止恢复/测试分层/实战案例
- [[摘要-vibe-coding-实战篇总结-上]] — 抖音创作者敲代码的小虾米总结的 Vibe Coding 开发全流程（上篇）：立项/选技术栈/搭架构/写 Agent 宪法

- [[摘要-vibe-coding-实战篇总结-下]] — 抖音创作者敲代码的小虾米总结的 Vibe Coding 开发全流程（下篇）：立真源/落文档/敲代码/阶段验收
- [[react-loop-explanation]] — ReAct 循环概念、工作原理与框架实现详解
- [[react-vs-plan-execute]] — ReAct vs Plan-and-Execute 对比分析
- [[maven-lastUpdated-file]] — Maven `*.lastUpdated` 失败缓存文件的作用、副作用及清理方法
- [[sa-token-vs-jwt-spring-security]] — Sa-Token vs JWT + Spring Security 全面对比与选型分析
- [[junie-国产模型配置指南]] — 在 IntelliJ IDEA / Junie 中配置国产模型（Qwen Code / GLM Agent / 手动 ACP）操作步骤
- [[idea-ai-assistant-guide]] — IntelliJ IDEA AI Assistant 能力全貌：ACP agent / 代码补全 / 免费插件选型
- [[hand-craft-agent-guide]] — 手搓 Agent 完整指南：ReAct 循环原理、最小实现与选型建议
- [[重复消费解决方案]] — RocketMQ/Spring Cloud Stream 重复消费根因与六种幂等方案详解
- [[trae-vs-claude-code-agent-comparison]] — Trae 智能体 vs Claude Code 智能体能力对比
- [[knowledge-base-skill-solutions]] — 用 Skill 实现知识库优先检索的四种方案
- [[agent-rag-communication-comparison]] — Agent 与 RAG 通信方式对比（MCP/Tool/HTTP API/Skill 四种路径选型）
- [[openspec-brownfield-usage-guide]] - 棕地项目 OpenSpec 详细使用方案：安装初始化/Delta Spec 补录/四步工作流/AI 遗忘三层防护/SpecSuperflow 升级
- [[mvnd-complete-guide]] — mvnd（Maven Daemon）完全教程：守护进程化构建、架构原理、安装、配置、性能对比
- [[opencode-video-generation-paths]] — opencode 生成视频的三种途径对比与选型：Skill 扩展 / bash+Remotion / MCP 接入视频模型
- [[codex-desktop-多模型与插件支持现状]] — Codex 桌面版第三方模型与插件的支持现状：cc-switch vs Codex++、插件受限根因、GitHub 插件市场真相
- [[pi-扩展生态与开发指南]] — Pi 扩展生态指南：四层扩展系统、现成扩展查找渠道（pi.dev/npm/examples）、Extension 开发规范与 Package 发布规范
- [[pi-agent-complete-guide]] — Pi Agent 完全教程：安装/认证/AGENTS.md/配置/命令/快捷键/扩展/安全/工程化最佳实践
- [[agent-architecture-landscape]] — 当下 Agent 架构五层全景与区别：基础单元→执行循环→工作流→多Agent→自主智能体，Workflow 直线 vs Agent 圆环
- [[loop-vs-hermes]] — Loop Engineering 与 Hermes Agent 区别：方法论（理念层）vs 开源产品（实现层），理念→产品化关系
- [[loop-vs-harness]] — Loop Engineering 与 Harness 工程区别：Loop ⊂ Harness，Model+Harness=Agent，流程编排+安全护栏的方法论
- [[codex-operation-manual]] — Codex 从安装配置到精通的操作手册，涵盖核心能力、工作流、Skill、Java 实战
- [[java-skills-openspec-integration]] — Java 开发 Skills 与 OpenSpec 配合使用指南：Skills 列表、OpenSpec 工作流、集成方式与应用场景
- [[openspec-archive-modify-and-token-tradeoff]] — OpenSpec 归档需求修改流程与 Token 成本权衡：Delta Spec 增量变更 vs 全量重写决策指南
- [[openspec-bugfix-workflow]] — OpenSpec apply 后发现 bug 的修复流程：实现 bug 直接改代码 vs 需求 bug 走 delta spec + /opsx:sync
- [[openspec-team-sync-personal-use]] — OpenSpec 个人使用时同事代码更新后的 Spec 同步策略：拉取即核对纪律、Delta Spec 补录、分级处理
- [[project-analysis-planning-tool-selection]] — 结合项目分析的需求规划工具选型：GSD Core（map-codebase）/SpecSuperflow/OpenSpec/SpecKit/Trellis 横向对比
- [[java-mail-read-implementation]] — Java 项目实现读取邮件功能：IMAP 协议选型、Spring Boot 配置、Jakarta Mail 代码示例、生产环境注意事项
- [[speckit-usage-guide-with-openspec-comparison]] — SpecKit 使用教程（OpenSpec 命令对照版）：七阶段流水线、安装、订单导出实战示例与选型组合建议
- [[全ai开发前后端分离项目指南]] — 全 AI 开发前后端分离项目完整指南：Harness 选型、AGENTS.md 地基、Spec-Kit/OpenSpec/Superpowers 规划层、六阶段 Skill 清单（含 Spring/MyBatis-Plus/TDD/frontend-design）、7 步工作流与三条终审边界、最小起步 6 件套

## Sources (2026-08-25 新增)
- [[摘要-docker-frp-内网穿透]] — Docker + FRP 内网穿透实操：frps/frpc 架构、token 认证、--network host、五大优势与工具对比
- [[摘要-时间片-调度]] — OS 时间片与 CFS/EEVDF 调度：时间片大小权衡、sched_latency、上下文切换开销
- [[摘要-java21-虚拟线程生产落地]] — Java 21 虚拟线程生产环境三大坑（仅标题无正文，结合实践补充常见坑点）
- [[摘要-agent-skills-普通人教程-龙叔]] — Agent Skills 普通人构建教程：三步法、SKILL.md 三要素、会说话就会写 Skill
- [[摘要-声网姚光华-企业级Agent可控]] — 企业级 Agent 可控与结果付费：托付梯度、自治分级 L1-L5、Evals as PRD、围栏原则
- [[摘要-管理理解-设计生产力]] — 管理本质：设计生产力，从自己拿结果到设计系统让一群人持续做成
- [[摘要-vibe-coding-文档管理]] — Vibe coding 文档管理：上下文工程化、五类关键文档、文档即生产系统
- [[摘要-ai智能体企业5大工作流]] — 企业 Agent 5 大工作流：内容/销售/客服/知识库/管理，商业价值三问
- [[摘要-agent-skills-经济学-月增5万星]] — Agent Skills 经济学：模型能力是租的技能是自己的，mattpocock/skills 月增 5 万星
- [[摘要-huashu-excel-skill]] — 花叔 huashu-excel skill：test-time scaling、抗差统计、Twyman's Law、十份真实数据压测
- [[摘要-langgraph-server-本地部署]] — LangGraph Server 本地离线部署：llama.cpp + Qwen GGUF 量化模型 + OpenAI 兼容 API
- [[摘要-为什么越来越多人用gRPC]] — gRPC vs REST：HTTP/2 多路复用、Protobuf 二进制、四大慢点、Spring Boot 4.1 官方支持

## Sources (2026-08-26 新增)
- [[摘要-yC-投资人最在意的问题]] — YC 前总合伙人 Dalton 与 Gmail 创造者 PB 对话：财富不是零和游戏，价值创造 vs 价值捕获，10x better 原则
- [[摘要-字节AI变经营单元]] — 字节 TRAE/扣子并入豆包推出豆包工作：组织手术而非产品整合，Token 效/决策周期/增效分享三大指标
- [[摘要-miniMax-Design视频生成Agent]] — MiniMax Design 多模态创作 Agent 工作台实测：规划专业但执行有落差，Skill/3D导演台/ComfyUI 工作流
- [[摘要-视频模型横评H3vsSeedance]] — H3 vs Seedance 2.0 fast 八场景横评：Seedance 性价比之王，H3 动效/广告各有优势
- [[摘要-豆包工作与飞书打通]] — 豆包工作正式发布：飞书原生打通开箱即用，数据资产观与组织上下文核心价值

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-08-26 新增)
- [[豆包工作]] — 字节办公 Agent 产品，2026-08-25 发布，与飞书原生打通
- [[字节跳动]] — 母公司，AI 布局：豆包工作/Seedance/TRAE/扣子/飞书
- [[H3]] — MiniMax 视频生成模型，API 0.5元/秒，视觉动效/广告场景有优势
- [[Seedance]] — 字节视频生成模型系列，2.0 fast 性价比之王，2.5 为 SOTA
- [[Seedance2.0fast]] — Seedance 高性价比版本，0.6元/秒，8场景横评7胜
- [[Seedance2.5]] — Seedance SOTA 版本，断档式领先
- [[MiniMax]] — AI 公司，H3 视频模型 + MiniMax Design 工作台
- [[MiniMaxDesign]] — MiniMax 多模态创作 Agent 工作台，规划型取向
- [[LibTV]] — 视频生成 Agent 竞品，效率型取向
- [[飞书]] — 字节办公协同平台，与豆包工作原生打通
- [[飞书CLI]] — 飞书命令行工具，豆包工作的替代方案
- [[穆胜咨询]] — 组织转型咨询公司，提出 Token 效等 AI 时代人效指标
- [[穆胜]] — 穆胜咨询创始人，《平台型组织》作者

## Sources (2026-08-27 新增)
- [[摘要-豆包工作一手实测]] — 豆包工作一手实测：飞书原生打通、多 Agent 协同、Seedream/Seedance 集成、扣子工作流复用
- [[摘要-豆包Kimi月活对比]] — 豆包月活 3.8 亿 vs Kimi 月活 729 万：被吹上神的和被用脚投票的不是同一个产品
- [[摘要-汤道生复盘WorkBuddy与AI竞争]] — 腾讯汤道生深度复盘 WorkBuddy/元宝/AI 竞争：个人 Agent vs 服务 Agent、模型与产品 Co-Design、AI 原生组织
- [[摘要-Anthropic官方指南-AI-Native-SDLC]] — Anthropic 官方 AI Native SDLC 手册：committed artifact 链、六阶段 Play、Plan Mode/Skills/Hooks/CI Eval/Claude Tag 闭合循环
- [[摘要-Claude-Code与Grok-Bot被拆开后]] — Claude Code 与 Grok Bot 源码暴露事件：四层复制框架、任务托付能力五维度、AI Agent 最深护城河
- [[摘要-面试官你掌握哪些Linux常用命令]] — Linux 常用命令面试题：grep/awk/sed 文本三剑客、top/netstat/lsof/ss 性能与网络诊断、jstack/jmap/jstat/jps JVM 排查
- [[摘要-SpringEvent别瞎用]] — Spring Event 生产六大陷阱：优雅关闭/启动事件丢失/强一致性不适合/最终一致性适合/三种重试方案/幂等性

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-08-27 新增)
- [[DoubaoWork]] — 字节豆包工作办公 Agent 产品（与 [[豆包工作]] 同物，英文命名页）
- [[Doubao]] — 字节跳动 AI 助手，月活 3.8 亿
- [[Feishu]] — 字节飞书办公协同平台（与 [[飞书]] 同物，英文命名页）
- [[VolcEngine]] — 火山引擎，字节跳动云服务平台，Seedream/Seedance 模型出品方
- [[Seedream]] — 字节 AI 图像生成模型，豆包工作集成
- [[TangDaosheng]] — 腾讯集团高级执行副总裁、CSIG CEO，WorkBuddy/元宝复盘者
- [[Tencent]] — 腾讯集团，WorkBuddy/混元/元宝/CodeBuddy/ADP 出品方
- [[Hunyuan]] — 腾讯混元大模型，因算力不足拖慢训练
- [[Yuanbao]] — 腾讯元宝 AI 助手，与混元 Hy3 Co-Design 后留存提升
- [[CodeBuddy]] — 腾讯 AI Coding 工具，WorkBuddy 的前身
- [[ADP]] — 腾讯云智能体开发平台，服务 Agent 开箱即用配置
- [[CodingNet]] — 腾讯云收购的代码托管与 CI/CD 产品，WorkBuddy 起源
- [[GrokBot]] — xAI 推出的 AI Agent，0.18.0 客户端 Source Map 被外部重建
- [[LouisClaxton]] — Anthropic 工程师，AI-Native SDLC 手册作者
- [[Arthas]] — Alibaba 开源 Java 在线诊断工具
- [[SpringEvent]] — Spring 事件发布订阅机制（实体页，与概念页 [[SpringEvent]] 互补）
- [[ApplicationListener]] — Spring 事件监听者接口
- [[EventListener]] — Spring 事件监听注解
- [[SmartLifecycle]] — Spring 生命周期接口，建议在此开启入口流量
- [[ContextRefreshedEvent]] — Spring 启动完成事件
- [[SpringRetry]] — Spring 重试框架，@Retryable 注解
- [[DeadLetterQueue]] — 死信队列，消息消费失败超重试次数的兜底
- [[MQ]] — 消息队列，与 Spring Event 对比
- [[grep]] — Linux 文本搜索工具
- [[awk]] — Linux 文本处理工具
- [[sed]] — Linux 流编辑器
- [[top]] — Linux 系统资源监控工具
- [[netstat]] — Linux 网络状态查看工具
- [[lsof]] — Linux 打开文件列表工具
- [[ss]] — Linux socket 统计工具，netstat 现代替代
- [[jstack]] — JVM 线程堆栈查看工具
- [[jmap]] — JVM 内存映像工具
- [[jstat]] — JVM 统计监控工具
- [[jps]] — JVM 进程查看工具
- [[jinfo]] — JVM 配置信息查看工具
- [[jhat]] — JVM 堆分析工具

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-08-27 新增)
- [[AINativeSDLC]] — AI 原生软件开发生命周期：committed artifact 链、六阶段 Play、AI 嵌入每个节点
- [[SDLC]] — 软件开发生命周期，AI 原生 SDLC 的演进基础
- [[IntentMd]] — AI-Native SDLC 规划阶段产物，捕获任务意图
- [[SpecMd]] — AI-Native SDLC 设计阶段产物，需求设计
- [[PlanMd]] — AI-Native SDLC 构建阶段产物，实施计划
- [[ReviewMd]] — AI-Native SDLC 审查阶段产物，定义审查维度和 Important/Nit 标准
- [[AgentEval]] — AI-Native SDLC CI 持续评测，20-50 真实任务 + 事故变 eval
- [[ClaudeTag]] — Claude 以自己身份成为 Slack/Teams 频道成员，事故第一响应者
- [[Bands]] — 监控响应分级机制，bands.yaml 定义 1σ/2σ/3σ 响应
- [[PlanMode]] — Claude Code 计划模式，工程师默认起点，想清楚再做
- [[AutoMode]] — Claude Code 自动执行模式，PlanMd 接受后自主实施
- [[Subagent]] — Claude Code 子 Agent，独立上下文和工具权限，并行会话
- [[SourceMap]] — 前端源码映射文件，误发会降低外界理解产品成本
- [[TaskDelegationSystem]] — 任务托付能力五维度框架：完成/控制/验证/恢复/积累
- [[PublishSubscribePattern]] — 发布订阅模式，发布者不关心处理结果
- [[EventualConsistency]] — 最终一致性，Spring Event/MQ 适用场景
- [[StrongConsistency]] — 强一致性，Spring Event 不适用场景
- [[GracefulShutdown]] — 优雅关闭，使用 Spring Event 前提，先切断入口流量再关闭上下文

## Sources (2026-09-01 新增)
- [[摘要-es-为什么快-面试深度]] — ES 为什么快面试深度解析：倒排索引/FST+TermIndex/DocValues/Segment不可变/分片并行/NRT四层叠加
- [[摘要-5步用ai把客户常见问题变成自动回复系统]] — 用 ima/飞书/FlowUs 知识库+AI 搭建自动答疑系统五步流程，两类问题都能解决
- [[摘要-飞书豆包超级上下文]] — 飞书成豆包工作超级上下文：群聊周报/内容资产盘点/剪映操作/文件整理入飞书，有最好上下文才有最好Agent
- [[摘要-做ai产品先回答谁付钱]] — AI产品朴素五问：谁付钱/解决什么问题/需要什么数据/如何进入工作流/如何创造可衡量价值，三大非共识
- [[摘要-ai时代重写品牌战略五大理由]] — AI时代品牌大趋同危机，重写品牌操作系统五大路径：需求主导力/塑造需求逻辑/品牌实体/交互体系/资本投入论证
- [[摘要-为什么越来越多人用opensearch]] — OpenSearch从ES fork到Linux基金会托管，段复制/读写分离/9.5倍性能/混合搜索，Apache 2.0全栈免费

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-01 新增)
- [[OpenSearch]] — Linux基金会托管的开源搜索分析平台，Apache 2.0，段复制+读写分离+GPU加速向量索引

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-17 新增)
- [[JDK27]] — JDK 27 的身份定义

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-01 新增)
- [[FST]] — 有限状态转换器，Lucene Term Index 的前缀压缩结构，O(len)查询、前缀共享、内存常驻
- [[TermIndex]] — 词典查询三层结构第一层，存Term前缀常驻内存，最少一次磁盘寻址定位词典
- [[DocValues]] — 列式存储结构，排序聚合不用回源解析倒排原文，与倒排索引分工
- [[Segment]] — Lucene不可变存储单元，带来无锁读取/高压缩率/吃满PageCache三重红利
- [[AI产品]] — AI产品方法论：先回答谁付钱解决什么问题，功能无壁垒业务数据循环才有
- [[KnowledgeBase]] — 知识库作为RAG数据底座，防止AI胡说、确保答案一致、解放重复劳动
- [[SuperContext]] — 超级上下文：Agent所需背景沉淀在统一平台可直接读取，飞书是典型代表
- [[AgentWorkflow]] — Agent工作流：连接信息/人员/业务动作形成人机协同，区别于单点Agent
- [[BrandStrategy]] — AI时代品牌战略：从定位文件升级为可迭代操作系统，五大重写路径
- [[IntentEconomy]] — 意图经济：用户表达需求AI解读执行，发现/评估/购买坍缩至同一瞬间
- [[BrandFlattening]] — 品牌大趋同：复用同类AI工具/提示词/话术导致表达趋同，问题在上游战略
- [[DemandLeadership]] — 需求主导力：比同行更深读懂客户关键时刻，品类划战场需求定规则
- [[BrandEntity]] — 品牌实体：品牌在AI知识图谱中的独立身份，信息不一致则可信度不足
- [[InteractionSystem]] — 交互体系：以一次次交互取代营销战役，品牌与用户交互行动图
- [[SegmentReplication]] — 段复制：OpenSearch 2.7，主分片生成段文件直接复制给副本，副本不重新索引
- [[ReadWriteSeparation]] — 读写分离：OpenSearch 3.0，Primary/WriteReplica/SearchReplica三角色硬件级隔离
- [[HybridSearch]] — 混合搜索：BM25关键词+k-NN语义同时进行，归一化后组合，互补精确匹配与语义相似

## Sources (2026-09-01 批量 ingest - AI Agent 面试题系列)
- [[摘要-what-is-ai-agent]] — 面试题辨析 Agent 与 ChatBot 区别：Agent 有循环/工具/记忆/终止条件
- [[摘要-react-vs-cot]] — ReAct（Reasoning+Acting）模式拆解，与 CoT 和 Plan-and-Execute 对比选型
- [[摘要-what-is-context-window]] — 上下文窗口本质：LLM 单次处理最大 token 数，不是聊天窗口
- [[摘要-what-is-context-engineering]] — Context Engineering：管理上下文窗口内容的工程实践
- [[摘要-what-is-prompt-engineering]] — Prompt Engineering：设计优化 LLM 提示词的工程实践
- [[摘要-what-is-harness-engineering]] — Harness Engineering：为 LLM 搭建外壳的工程实践
- [[摘要-what-is-loop-engineering]] — Loop Engineering：设计 Agent 循环结构的工程实践
- [[摘要-plan-and-execute-vs-react]] — Plan-and-Execute vs ReAct 选型：简单用 ReAct 复杂用 Plan-and-Execute
- [[摘要-why-context-window-not-infinite]] — 上下文窗口受限原因：O(n²)复杂度/显存/注意力衰减
- [[摘要-why-llm-has-no-memory]] — LLM 无状态本质：短期记忆靠窗口，长期记忆靠外部存储
- [[摘要-ai-agent-core-components]] — AI Agent 核心组件：模型/工具/记忆/循环/规划/执行器
- [[摘要-agent-vs-chatbot]] — Agent vs ChatBot：如何从零让聊天机器人进化成 Agent
- [[摘要-agent-workflow-context-engineering]] — Agent 完整执行过程：感知→规划→工具→观察→循环
- [[摘要-function-calling-principle]] — Function Calling 原理：LLM 通过 JSON Schema 声明调用函数
- [[摘要-agent-context-explosion]] — Agent 上下文爆炸四种方案：滑动窗口/摘要/分层记忆/RAG
- [[摘要-agent-skill-hit-rate]] — Skill 命中率：描述写法/分层路由/RAG 预检索提升命中率
- [[摘要-agent-rag-pdf]] — Agent 处理 PDF 的 RAG 方案：解析→分块→Embedding→检索→Rerank
- [[摘要-agent-short-term-memory]] — Agent 短期记忆：对话历史数组+摘要压缩
- [[摘要-agent-long-term-memory]] — Agent 长期记忆：外部文件/数据库存储+启动加载
- [[摘要-agent-memory-input]] — 给 Agent 设计记忆系统：短期靠窗口长期靠外部存储
- [[摘要-react-death-loop]] — ReAct 死循环问题及终止机制设计
- [[摘要-multi-agent-collaboration]] — Multi-Agent 协作：编排器模式四步流程
- [[摘要-workflow-vs-agent]] — Workflow vs Agent：能画流程图是 Workflow 画不出是 Agent
- [[摘要-why-agent-becomes-dumb]] — Agent 变笨原因：上下文污染/无关信息干扰/注意力分散

## Sources (2026-09-01 批量 ingest - Claude Code/Codex 记忆系列)
- [[摘要-claude-code-short-term-memory]] — Claude Code 短期记忆三层机制：数组存储+摘要压缩
- [[摘要-claude-code-long-term-memory]] — Claude Code 长期记忆：CLAUDE.md 文件存储+启动加载
- [[摘要-claude-code-memory-retrieval]] — Claude Code 检索长期记忆：全文注入/关键词匹配
- [[摘要-claude-code-commands]] — Claude Code 实用命令和使用经验分享
- [[摘要-how-to-write-claude-md]] — CLAUDE.md 写法：分层组织/简洁明确/避免冲突
- [[摘要-codex-short-term-memory]] — Codex 短期记忆：与 Claude Code 差别很大的压缩策略
- [[摘要-codex-long-term-memory]] — Codex 长期记忆：SQLite 存储+记忆形成/淘汰机制

## Sources (2026-09-01 批量 ingest - Codex 版本更新系列)
- [[摘要-codex-update-2026-04]] — Codex 大版本更新：Computer Use/浏览器/图像生成/90+插件/Memory/自动化
- [[摘要-codex-april-2026-deep-review]] — Codex 深度评测：六大能力+Chronicle 屏幕记忆
- [[摘要-codex-desktop-review]] — Codex 桌面版：从 CLI 到 GUI，一人指挥 Agent 军团
- [[摘要-codex-mobile-chatgpt]] — 手机版 Codex+ChatGPT 移动端体验评测

## Sources (2026-09-01 批量 ingest - DeepSeek V4 技术系列)
- [[摘要-deepseek-v4-csa-hca-kv-cache]] — DeepSeek V4 三大技术：CSA/HCA/KV Cache 优化
- [[摘要-deepseek-v4-replace-mla]] — DeepSeek V4 用 CSA/HCA 替换 MLA 的原因分析
- [[摘要-why-post-training-beats-params]] — Flash 13B 碾压 Pro 49B：后训练比参数量更重要
- [[摘要-deepseek-v4-review]] — DeepSeek V4 灰度曝光深度体验
- [[摘要-what-is-moe]] — MoE 混合专家架构：路由激活部分专家降低计算量
- [[摘要-responses-api-vs-chat-completions]] — Responses API vs Chat Completions API 区别
- [[摘要-api-cache-pricing]] — API 缓存命中和未命中差价巨大的原因分析

## Sources (2026-09-01 批量 ingest - AI 工具评测系列)
- [[摘要-token-compression-11-tips]] — Claude Code 省 Token 神器：11 万压到 2 万
- [[摘要-23-ai-agent-tools]] — 23 个 AI Agent 工具评测精选推荐
- [[摘要-minimax-skills-review]] — MiniMax Skills 实测：AI 写代码天花板拉高
- [[摘要-claude-code-source-leak]] — Claude Code 源码泄露：6 个神级 Agent Prompt
- [[摘要-claude-code-deepseek-v4-agent]] — Claude Code+DeepSeek V4 国产最强 Agent
- [[摘要-bmad-method-review]] — BMad-METHOD 33k+ Star：敏捷开发团队搬进 AI
- [[摘要-learn-claude-code-review]] — learn-claude-code 35k+ Star：从零手搓 Claude Code
- [[摘要-rag-upgrade-to-agent]] — 一天把 RAG 升级成 Agent 实战
- [[摘要-skills-explained-trae-java]] — Skills 本质：预定义指令集三要素
- [[摘要-skill-md-23k-star]] — 一个 SKILL.md 拿下 2.3 万 Star：少说废话先给答案
- [[摘要-6-skills-recommendation]] — 6 个效率翻倍 Skills：Codex 和 Claude Code 通用
- [[摘要-claude-code-commands-20k]] — Claude Code 指南合集 20k+ Star
- [[摘要-skill-open-source-28k]] — Skill 开源 2.8K 星标：Agent 联网能力拉满
- [[摘要-skill-open-source-18k]] — Skill 开源 1.8K 星标：Agent 联网能力拉满
- [[摘要-top-10-agent-skills]] — Top 10 Agent Skills 评测：总安装量 20 万+
- [[摘要-top-3-browser-agents]] — Top 3 Claude Code 浏览器 Agent：省 90% tokens
- [[摘要-warp-best-terminal]] — Warp 终端：Claude Code/OpenClaw 最佳搭档

## Sources (2026-09-01 批量 ingest - 开源项目/Harness 系列)
- [[摘要-skillhub-open-source]] — SkillHub 官宣开源：AI Agent 技能包私有 npm
- [[摘要-skillhub-iflytek]] — 科大讯飞 SkillHub：企业级 Agent Skill 商店
- [[摘要-openharness-review]] — OpenHarness 3.9K Star：1 万行复刻 Claude Code 98%
- [[摘要-cordis-deepseek-harness]] — Cordis：DeepSeek Harness 插件系统
- [[摘要-anthropic-harness-release]] — Anthropic 官方 Harness 发布：提速 10 倍
- [[摘要-why-harness-matters-2026]] — 2026 年 Harness 成为 AI 竞争核心
- [[摘要-skills-principle-tutorial]] — Skills 底层原理/开发实战/最佳实践

## Sources (2026-09-01 批量 ingest - Embedding/Rerank)
- [[摘要-embedding-rerank-rag]] — Embedding/Rerank 原理：结合派聪明 RAG 和 PaiCLI 实战

## Sources (2026-09-01 批量 ingest - Java 八股文系列)
- [[摘要-rocketmq-23-questions]] — RocketMQ 23 道高频面试题
- [[摘要-jvm-interview]] — JVM 面试题：内存模型/垃圾回收/类加载/调优
- [[摘要-mysql-66-questions]] — MySQL 66 道高频面试题
- [[摘要-mybatis-interview]] — MyBatis 面试题：缓存/动态 SQL/映射/插件
- [[摘要-redis-50-questions]] — Redis 50 道高频面试题
- [[摘要-distributed-system-interview]] — 分布式八股文背诵版
- [[摘要-design-patterns-interview]] — 设计模式 5 道八股文 3000 字 10 张手绘图
- [[摘要-microservice-interview]] — 微服务面试题背诵版
- [[摘要-java-collections-interview]] — Java 集合框架八股文理解版

## Sources (2026-09-17 新增)
- [[摘要-jdk27-正式发布-人麻了]] — JDK 27 正式发布文章，包含G1 GC默认化、对象头压缩、后量子加密等核心变更
- [[摘要-spring-interview]] — Spring 面试题：IoC/AOP/Bean 生命周期/事务
- [[摘要-linux-interview]] — Linux 面试题 1 万字 2 张手绘图
- [[摘要-openclaw-54-questions]] — OpenClaw 54 道龙虾八股文
- [[摘要-skills-33-questions]] — Skills 33 道八股文 1 万字 40 张手绘图
- [[摘要-os-interview]] — 操作系统面试题：进程线程/内存管理/文件系统

## Sources (2026-09-01 批量 ingest - 其他)
- [[摘要-agent-cli-harness-opus]] — Claude 的 CLI/Agent/Opus 区别：分层架构
- [[摘要-free-ai-tokens]] — 20+ AI 平台免费 Token 薅羊毛汇总
- [[摘要-claude-code-skill-creator]] — Claude Code Skill Creator 原理拆解
- [[摘要-java-learning-day1]] — 离职在家学习 Java 第一天
- [[摘要-computer-network-first-book]] — 计算机网络学习资料推荐
- [[摘要-codex-markdown-to-feishu]] — Codex 插件实现 Markdown 秒传飞书

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-01 lint 修复 - 新建)
- [[Claude-Code]] — Anthropic AI 编程 Agent，短期记忆+长期记忆+工具调用+循环控制
- [[Codex]] — OpenAI AI 编程 Agent，SQLite 长期记忆，2026 年大版本更新 Computer Use
- [[Opus]] — Anthropic 旗舰模型系列，Opus 4.7 为 2026 最新版
- [[Claude]] — Anthropic AI 产品线，含模型层/CLI 层/Harness 层/Agent 层
- [[ChatGPT]] — OpenAI 对话产品，与 Codex 配合移动端使用
- [[DeepSeek-V4]] — 国产旗舰模型，CSA/HCA 替换 MLA，Flash 13B 碾压 Pro 49B
- [[SQLite]] — 轻量级嵌入式数据库，Codex 用它存储长期记忆
- [[SkillHub]] — 科大讯飞开源企业级 Agent Skill 商店，1.5K Star
- [[科大讯飞]] — 中文语音和 AI 技术公司，开源 SkillHub
- [[OpenHarness]] — HKUDS 开源 Harness，1 万行复刻 Claude Code 98%，3.9K Star
- [[Cordis]] — DeepSeek Harness 的插件系统
- [[BMad-METHOD]] — 33k+ Star，把敏捷开发团队搬进 AI 的框架
- [[learn-claude-code]] — 35k+ Star，从零手搓 Claude Code 开源项目
- [[Warp]] — Claude Code/OpenClaw 最佳终端搭档
- [[TRAE]] — AI 开发工具，用 TRAE+Java 源码实战讲解 Skills
- [[AI平台]] — AI 平台免费 Token 薅羊毛汇总概念

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-01 lint 修复 - 新建)
- [[AI-Agent]] — AI Agent：自主决策循环系统，有 Loop/Tool/Memory/终止条件
- [[ChatBot]] — 单轮对话系统，无状态无工具，与 Agent 区别在于缺三件套
- [[ReAct]] — Reasoning+Acting 交替循环，与 CoT 区别在于行动环节
- [[ChainOfThought]] — CoT 推理链，只推理不行动，ReAct 前身
- [[Plan-and-Execute]] — 先规划完整计划再逐步执行，与 ReAct 选型
- [[Multi-Agent]] — 多 Agent 协作，编排器模式中心调度
- [[Orchestrator]] — 编排器：多 Agent 中心调度，或单 Agent 内规划/执行双模型动态交接
- [[Workflow]] — 开发者预定义流程，LLM 干活不决定走向，与 Agent 区别
- [[ContextWindow]] — 上下文窗口：LLM 单次处理最大 token 数
- [[上下文爆炸]] — Agent 上下文窗口填满问题，四种方案：滑动/摘要/分层/RAG
- [[短期记忆]] — Agent 对话历史数组+摘要压缩，关机即失
- [[长期记忆]] — Agent 外部文件/数据库存储，启动加载，含形成/检索/淘汰
- [[LLM无状态]] — LLM 每次推理独立无状态，记忆靠工程实现
- [[PromptEngineering]] — 设计优化 LLM 提示词，管「怎么对模型说话」
- [[HarnessEngineering]] — 为 LLM 搭建外壳：工具/上下文/循环/错误/安全
- [[Agent架构]] — Agent 核心组件：模型/工具/记忆/循环/规划/执行器
- [[Agent面试题]] — AI Agent 高频面试题集合
- [[Skill命中率]] — 几十个 Skill 时确保选对的工程手段
- [[Token压缩]] — 降低 Agent Token 消耗的工程手段
- [[浏览器Agent]] — 让 AI Agent 直接操作浏览器的工具
- [[CLAUDE-md]] — Claude Code 长期记忆文件，项目规范/编码约定/常用命令
- [[ComputerUse]] — Codex 让 Agent 直接操作桌面应用的能力
- [[Chronicle]] — Codex 屏幕记忆功能，把屏幕内容放进记忆
- [[CLI]] — 命令行接口层，位于模型层之上 Harness 层之下
- [[CSA]] — Continuous Static Attention，DeepSeek V4 新注意力机制
- [[HCA]] — Hybrid Cache Attention，DeepSeek V4 新注意力机制
- [[MLA]] — Multi-Head Latent Attention，DeepSeek 上一代注意力机制
- [[MoE]] — Mixture of Experts 混合专家架构，路由激活部分专家
- [[KVCache]] — LLM 推理缓存 Key-Value 对避免重复计算
- [[灰度曝光]] — MoE 架构逐步激活专家的工程策略
- [[ResponsesApi]] — OpenAI 新一代接口，支持内置工具/多轮编排
- [[ChatCompletionsAPI]] — OpenAI 传统单轮对话接口
- [[API缓存]] — 大模型 API 缓存定价策略，命中未命中差价巨大
- [[Embedding]] — 文本转向量技术，RAG 基础
- [[Rerank]] — RAG 精排步骤，向量召回后重新排序
- [[Skills]] — 预定义指令集，三要素：名称/描述/文件路径
- [[Java集合框架]] — List/Set/Map 三大体系，ArrayList/HashMap 原理
- [[分布式]] — CAP/BASE/一致性算法/分布式锁/分布式事务
- [[微服务]] — 服务注册发现/配置中心/网关/熔断降级/链路追踪
- [[操作系统]] — 进程线程/内存管理/文件系统/IO/调度算法
- [[计算机网络]] — TCP/IP/HTTP/DNS/网络安全
- [[FRP]] — Fast Reverse Proxy 内网穿透工具

## 历史未同步索引补注册 (2026-09-01 lint 修复)
- [[LlamaParse]] — LlamaParse 概念页（已存在未注册）
- [[VectorStoreIndex]] — VectorStoreIndex 概念页（已存在未注册）
- [[检查点机制]] — 检查点机制概念页（已存在未注册）
- [[扣子]] — 扣子实体页（已存在未注册）
- [[豆包]] — 豆包实体页（已存在未注册）
- [[摘要-yc投资人最在意的问题]] — YC 投资人最在意的问题（已存在未注册）
- [[摘要-你的hr还在算人均营收]] — HR 人均营收分析（已存在未注册）
- [[摘要-实测minimax-design]] — MiniMax Design 实测（已存在未注册）
- [[摘要-烧掉500块实测h3-seedance]] — H3 vs Seedance 视频模型横评（已存在未注册）
- [[摘要-百度搜索结果-微信文章]] — 百度搜索结果微信文章（已存在未注册）
- [[摘要-飞书豆包合并后第一个agent产品豆包工作]] — 飞书豆包合并后豆包工作产品（已存在未注册）

## Sources (2026-09-01 新增 ingest - 6篇文章)
- [[摘要-ai时代个人持续进步5个思考]] — AI时代个人持续进步的5个思考：直面AI/带着问题学AI/重视数据质量/保留独立判断/不忘生活美好
- [[摘要-Agent上下文管理概述]] — Agent上下文组织与压缩策略：Pi Agent/OpenCode/Manus等工业级方案
- [[摘要-DeepSeekHarness-MCP-Manager插件]] — DSH的MCP管理和Skills管理插件，HMR热应用即时生效
- [[摘要-marketingskills营销技能包]] — 一套Markdown文件让AI编码智能体变成半个CMO，共享上下文设计
- [[摘要-Penpot-UIUX-Design-MCP工具链]] — 将设计判断力编码成MCP工具链的工作流，先探查再创建
- [[摘要-共享单车通信原理]] — 共享单车的智能车锁、NB-IoT、GPS定位、蓝牙通信技术原理

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-01 新增 ingest)
- [[卡神]] — AI领域创业者，其AI组织7点心得引发思考
- [[产品小球]] — 微信公众号作者，产品经理，分享AI时代个人成长思考
- [[marketingskills]] — 营销技能包项目，4.1万Star，49个营销技能
- [[CoreyHaines]] — marketingskills维护者，转化率优化出身
- [[PenpotUIUXDesign]] — Penpot设计判断力MCP工具链Skill
- [[共享单车]] — 基于物联网技术的共享出行工具
- [[SAP]] — 全球领先 ERP 软件供应商，统驭科目/自动记账/三层科目表实现业财一体化

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-01 新增 ingest)
- [[AI时代个人成长系统]] — AI时代可持续成长系统：5个思考形成飞轮
- [[AI时代不可外包的能力]] — 问题定义权/假设检查权/取舍决策权/最终责任
- [[Agent上下文管理]] — Agent运行过程中上下文组织与压缩的技术方案
- [[上下文压缩]] — 对Agent上下文进行压缩以适应有限窗口的技术
- [[Tool Result Pruning]] — OpenCode的工具结果剪枝策略
- [[结构化压缩]] — Pi Agent使用的基于提示词的结构化压缩策略
- [[KV Cache压缩]] — Transformer层的Key-Value压缩技术
- [[MCP管理]] — MCP服务器的新增/删除/启用/停用/重启等操作
- [[Skills管理]] — Agent Skills的浏览/搜索/启用/停用等操作
- [[HMR热应用]] — Hot Module Replacement模块热替换技术
- [[共享上下文]] — marketingskills的核心设计理念
- [[产品上下文]] — product-marketing.md文件，包含产品定位等信息
- [[Marketing Skills]] — 营销技能集合，覆盖全链路
- [[先探查再创建]] — penpot-uiux-design的核心架构思想
- [[API gotchas]] — Penpot Plugin API踩坑记录
- [[设计系统]] — 团队已攒的设计规范
- [[智能车锁]] — 共享单车核心硬件，集成芯片/GPS/SIM卡
- [[NB-IoT]] — 窄带物联网，共享单车主流通信技术
- [[GPS定位]] — 通过GPS获取设备地理位置信息的技术
- [[蓝牙通信]] — 短距离无线通信，作为网络通信的补充
- [[git-reset-hard]] — Git 最危险操作之一，移动 HEAD + 清空工作目录，可用 reflog 恢复
- [[git-push-force]] — 团队协作最严重错误，直接覆盖远程，应用 --force-with-lease 替代
- [[git-reflog]] — 记录本地所有 HEAD 变动，找回误删提交的保险绳
- [[force-with-lease]] — git push --force 的安全替代，检查远程分支状态后才推送
- [[git-stash]] — 暂存未提交修改到栈中，推荐 apply + drop 而非 pop
- [[合并冲突]] — merge/rebase/cherry-pick 中的冲突标记，需手动解决后提交
- [[Qwen3.8-Flash]] — 采用 Next 架构的轻量模型，125B/6B 激活，训练成本降 90%，性能超 Opus
- [[Next架构]] — 阿里为 Qwen4 准备的新架构，混合注意力+四通道读写+外挂速查手册
- [[IntelligencePerDollar]] — 英伟达提出的"每一美元能买到多少智能"新指标
- [[能力边界]] — 产品经理需明确的大模型稳定完成范围，分模型/系统/业务三层
- [[AgentLoop]] — AI Agent 核心执行循环（计划→调用→读取→决策），需设硬限制
- [[Memory治理]] — AI 记忆分类管理（会话状态/偏好/业务事实/操作记录），需权限控制
- [[评测闭环]] — 离线评测→影子模式→线上反馈→持续改进的完整质量保障机制
- [[发布门槛]] — 上线前必须满足的业务可执行条件，按参考/辅助/执行三级开放
- [[长上下文陷阱]] — "能放进去"≠"能稳定使用"，Lost in the Middle 现象需评测验证
- [[业财一体化]] — 财务数字化底座，业务动作自动触发财务凭证，通过统驭科目实现
- [[财务共享]] — 分散核算集中处理，前提是业财一体化已打通，IT 只占三成
- [[报表合并]] — 集团子公司数据合并抵消，前提是口径统一，需内部往来抵消
- [[统驭科目]] — SAP 配置，禁止总账直接录入，所有数据通过子分类账自动汇集
- [[GR-IR]] — 收货收发票过渡科目，货到票未到先挂这里
- [[集团科目表]] — 三层科目表的中间层，将子公司科目映射到集团统一口径
- [[内部往来抵消]] — 报表合并核心机制，将集团内交易在集团视角下相互抵消
- [[开源生态]] — 开源引流+算力赚钱的商业模式，适配成本构成生态壁垒
- [[Agent落地]] — Agent 从演示推向生产的关键是成本，调用越多对单价越敏感

## Sources (2026-09-03 新增 ingest)
- [[摘要-顶模-fable-51发布到底强了多少]] — Anthropic 发布 Fable 5.1 模型，长任务能力进步明显，缓存读取价降 25–45%，可一键生成 4A 游戏原型
- [[摘要-淘宝正式上线ai空间站]] — 淘宝上线"AI空间站"，大模型Token套餐作为标准化商品在电商平台销售
- [[摘要-腾讯内测cheso一个专做ppt的ai-agent]] — 腾讯内测Cheso AI Agent，专做演示文稿，集成多个国内外AI模型
- [[摘要-一个项目管理软件的诞生九从project到space]] — 企业研发平台信息组织问题，区分Project（临时交付）和Space（长期归属）
- [[摘要-ai写blog全套sop让内容产出效率提升20倍]] — 结合AI的Blog写作SOP，从关键词研究到内容更新的完整流程
- [[摘要-公司空降一个cto禁止在项目中使用date类]] — Java Date类设计缺陷与迁移到java.time包的完整方案
- [[摘要-再见navicatxshell一款高颜值的数据库sshdocker管理工具]] — HexHub全栈开发运维工具，集成数据库管理、SSH终端、Docker管理

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-03 新增 ingest)
- [[Fable 5.1]] — Anthropic 最强大语言模型，100万Token上下文，擅长长任务编码
- [[Mythos 5.1]] — Fable 5.1 姊妹模型，安全限制更大，面向网络安全和生命科学机构
- [[Anthropic]] — AI安全公司，Claude系列模型开发公司
- [[淘宝]] — 阿里巴巴旗下电商平台，上线AI空间站销售Token套餐
- [[AI空间站]] — 淘宝Token充值中心，AI服务标准化销售平台
- [[智谱]] — 中国大模型公司，GLM-5.3模型，首批入驻AI空间站
- [[Kimi]] — 中国大模型公司，首批入驻AI空间站
- [[MiniMax]] — 中国大模型公司，首批入驻AI空间站
- [[腾讯]] — 中国互联网科技公司，开发Cheso AI Agent
- [[Cheso]] — 腾讯内测AI Agent，专做演示文稿，集成多个AI模型
- [[WeLM]] — 微信开发的大语言模型
- [[腾讯混元]] — 腾讯开发的大语言模型
- [[Google Gemini]] — Google开发的大语言模型
- [[DeepSeek]] — 中国AI公司开发的大语言模型
- [[GLM]] — 智谱公司开发的大语言模型
- [[阿里巴巴Qwen]] — 阿里巴巴公司开发的大语言模型
- [[Jira]] — Atlassian公司开发的项目管理工具
- [[飞书项目]] — 字节跳动开发的项目管理工具
- [[ONES]] — 中国公司开发的项目管理工具
- [[TAPD]] — 腾讯开发的项目管理工具
- [[Atlassian]] — 澳大利亚软件公司，Jira开发公司
- [[HexHub]] — 全栈开发运维工具，集成数据库管理、SSH终端、Docker管理
- [[Navicat]] — 流行的数据库管理工具
- [[FinalShell]] — SSH终端工具
- [[Portainer]] — Docker容器管理工具
- [[Date]] — Java中需要废弃的日期时间类
- [[java.time]] — Java现代日期时间API包
- [[LocalDateTime]] — java.time包中表示日期时间的类
- [[Instant]] — java.time包中表示时间戳的类
- [[DateTimeFormatter]] — java.time包中日期时间格式化类

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-03 新增 ingest)
- [[Vibe Coding]] — 通过自然语言提示让AI模型生成完整代码的工作流程
- [[长任务编码]] — AI模型处理需要较长时间和大量计算资源的编码任务
- [[游戏生成]] — 使用AI技术自动生成游戏内容、场景、玩法等元素
- [[Token套餐]] — 大模型厂商提供的标准化订阅服务
- [[订阅制]] — 用户定期支付费用以获得持续产品或服务访问权的商业模式
- [[数字水电煤]] — AI服务像水、电、煤一样成为日常生活必需品的趋势
- [[AI Agent]] — 能够感知环境、做出决策并采取行动的人工智能系统
- [[演示文稿生成]] — 使用AI技术自动生成演示文稿的过程
- [[多模型路由]] — 根据任务需求和模型能力动态选择最合适的AI模型
- [[Project]] — 项目管理软件中的顶层容器，传统上用于一次性交付项目
- [[Space]] — 项目管理软件中用于长期归属的容器
- [[长期归属]] — 工作项在企业研发平台中的稳定、长期的所属关系
- [[交付上下文]] — 工作项在企业研发平台中参与的一次性交付活动
- [[工作项]] — 企业研发平台中的基本工作单元
- [[视图]] — 面向决策的投影，同一对象网络的查询与操作入口
- [[仪表盘]] — 跨多个空间的数据组合入口
- [[个人工作台]] — 以人为中心的跨空间入口
- [[信息架构]] — 企业研发平台的信息组织方式
- [[责任关系]] — 用户与工作项之间的责任关联
- [[SEO]] — 搜索引擎优化，通过优化网站内容和结构提高搜索排名
- [[E-E-A-T]] — Google评估内容质量的核心原则
- [[搜索意图]] — 用户在搜索引擎中输入查询时背后的真实目的
- [[关键词集群]] — 围绕核心主题的一组相关关键词
- [[内容日历]] — 规划和安排内容发布的时间表
- [[内容差距分析]] — 分析自身网站与竞品网站在内容主题上的差异
- [[SEO内容大纲]] — 为SEO优化的文章生成的详细结构规划
- [[AI初稿]] — 使用AI工具根据SEO内容大纲生成的初始文章草稿
- [[On-Page SEO]] — 针对网页内容本身进行的搜索引擎优化
- [[内容质量审查]] — 对内容进行全面质量评估
- [[事实核查]] — 对内容中的事实性声明进行核实
- [[去AI味]] — 将AI生成的内容重写使其读起来像人类专家写
- [[内容更新策略]] — 对已发布内容进行定期审查和更新
- [[Topic Cluster]] — 一种内容组织模型，围绕核心主题创建支撑内容
- [[API迁移]] — 将代码从旧的有缺陷的API迁移到新的更好的API
- [[不可变性]] — 对象一旦创建后就不能被修改的特性
- [[时区处理]] — 在日期时间处理中正确处理时区差异
- [[数据库管理]] — 对数据库进行设计、操作、维护和优化
- [[SSH终端]] — 通过SSH协议连接到远程服务器进行命令行操作
- [[Docker管理]] — 对Docker容器进行管理、监控和维护
- [[全栈开发运维]] — 将开发、测试、运维等多个环节集成在一个工具中

## Sources (2026-09-07 新增 ingest - 3篇文章)
- [[摘要-数字员工落地第一步]] — 企业配数字员工两年实战：落地第一步是交接单而非Agent，人机协同三阶段与三类卡点
- [[摘要-对话OpenRouter-CEO-Harness取代超级App]] — OpenRouter CEO Alex Atallah 对谈：Harness 取代超级 App，所有软件只是 Agent 的后台工具，杰文斯悖论与模型路由
- [[摘要-GPT-6-Astra改变技术栈]] — GPT-6 Astra 正式登场后技术栈变化：AgentRuntime/TaskConsole/AIControlPlane 三层架构、Responses API 成主流、ToolSearch、任务级成本

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-07 新增 ingest)
- [[OpenSea]] — NFT 交易平台，Alex Atallah 联合创始人，其工程经验迁移到 OpenRouter
- [[AlexAtallah]] — OpenRouter CEO，OpenSea 联合创始人，提出 Harness 取代超级 App 判断

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-07 新增 ingest)
- [[数字员工]] — 企业内承担具体工作流的 AI Agent，落地第一步是交接单而非 Agent 本身
- [[交接单]] — 数字员工落地的第一步：把人类工作流拆解为可交接给 Agent 的结构化任务描述
- [[AgentRuntime]] — GPT-6 Astra 时代技术栈底层：模型执行环境，类比操作系统的内核态
- [[TaskConsole]] — GPT-6 Astra 时代技术栈中层：任务编排与监控控制台
- [[AIControlPlane]] — GPT-6 Astra 时代技术栈顶层：AI 控制平面，统一调度模型与工具
- [[杰文斯悖论]] — 技术进步降低资源使用成本反而增加总消耗，AI 推理成本下降将带来更多 Agent 调用
- [[模型路由]] — 根据任务特征将请求分发到最合适模型的技术，OpenRouter 核心能力
- [[多模型并用]] — 同一工作流中调用多个模型各取所长，取代单一模型包打天下
- [[蒸馏]] — 用大模型输出训练小模型的技术，降低成本与延迟的常用手段
- [[多层记忆]] — Agent 记忆分层架构：短期会话/中期任务/长期知识，GPT-6 Astra 时代标配
- [[ToolSearch]] — GPT-6 Astra 时代工具发现机制：Agent 按需搜索工具而非预装全部
- [[任务级成本]] — 以单个任务为单位的 AI 成本计量方式，取代 Token 级计费，GPT-6 Astra 时代趋势

## Sources (2026-09-09 新增 ingest - 5 篇文章)
- [[摘要-小米mimo-desktop邀测]] — 小米 MiMo Desktop 邀测 + MiMo-X 预览模型：交付导向桌面 Agent，混合素材直投/真页面预览/局部编辑/Smart 调度/浏览器验收
- [[摘要-harmonyos-7十大升级一]] — HarmonyOS 7.0 十大 Kit 升级（系列第一篇）：ArkUI 文本选择/ArkWeb 模拟点击检测/AVCodec 多格式软解码等 + 对齐 Android 生态分析
- [[摘要-codex重置的真正原因]] — Codex 五个月 36 次重置中 61.1% 与故障无关，事件营销 + Tibo 个人 IP 接住 Claude 迁移窗口的打法拆解
- [[摘要-fastthreadlocal为啥快]] — Netty FastThreadLocal 数组下标实现对照 JDK ThreadLocal 哈希查找：核心源码（netty-4.1.34）与三种回收机制
- [[摘要-日志分析命令组合拳]] — tail/less/grep/sed/awk 五类命令的生产日志排查场景化速查（发版监控/反向搜索/上下文还原/时间窗口切片/IP 聚合）

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-09 新增 ingest)
- [[MiMoDesktop]] — 小米交付导向桌面 AI Agent（2026-09-08 开放邀测），混合素材直投 + 局部编辑 + Smart 调度
- [[MiMo-X]] — 小米 MiMo 团队新一代模型系列预览版（MiMo-X-Pro-Preview / MiMo-X-Flash-Preview）
- [[HarmonyOS]] — 华为操作系统，HarmonyOS 7.0 于 2026-09-07 发布，十大 Kit 特性增强
- [[Tibo]] — OpenAI Codex 负责人，被用户称为"重置之神"与"赛博义父"，实体重置按钮的所有者
- [[ArkUI]] — HarmonyOS 方舟 UI 框架，7.0 新增 TextController.setTextSelection 文本选择能力
- [[ArkWeb]] — HarmonyOS 方舟 Web 框架，7.0 新增模拟点击检测接口（带调用配额）
- [[VCard]] — 电子名片文件格式标准（.vcf），HarmonyOS 7.0 Telephony Kit 新增导入/导出模块
- [[FastThreadLocal]] — Netty 线程本地变量实现，数组下标访问替代 JDK ThreadLocal 哈希查找
- [[InternalThreadLocalMap]] — Netty ftl 底层存储：32 槽 UNSET 数组 + 存值而非 entry + cleanFlag 防重复注册
- [[FastThreadLocalThread]] — 聚合 InternalThreadLocalMap 的线程类，发挥 ftl 性能优势的必要前提
- [[PoolThreadLocalCache]] — Netty ByteBuf 内存池化内部类，ftl 最重要用法（线程私有 PoolArena 缓存）
- [[ThreadLocal]] — JDK 线程本地变量类，ThreadLocalMap 用线性探测解决 hash 冲突，是 ftl 的对照实现
- [[tail]] — Linux 文件尾部查看命令，-f 实时监控 / -n 限定行数
- [[less]] — Linux 分页浏览工具，按需加载 + 反向搜索 + Shift+F 实时滚动
- [[Figma]] — 云协作设计工具，MiMo Desktop MCP 设计工作流的可控执行目标

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-09 新增 ingest)
- [[Smart调度]] — MiMo Desktop 三层调度：任务评估 / 模型路由 / Harness-Agent-Skill 路由，把"选哪个模型"从用户手里拿走
- [[桌面Agent]] — 以"交付可继续使用的成果"为核心目标的桌面端 AI Agent 形态，评分标准从答得对不对转向活干完没
- [[局部编辑]] — 选区限定 + 部分重生成 + 版本回退，"玩票"与"真能用"的分水岭
- [[上下文缓存]] — 任务/会话级重复前缀缓存（MiMo 官方实测同会话 99%/跨会话 95%），长任务降本三路径之一
- [[事件营销]] — 把正在发生的产品动作（故障/发版/竞品危机）重包装为公开可传播事件，同一动作承担不同增长任务
- [[个人IP]] — 产品负责人具名形象成为传播渠道，用户互动自发扩散、无需重复购买流量
- [[竞品迁移窗口]] — 竞品风控/封号引发用户不确定性时的有限机会窗口，降低体验门槛即可承接迁移
- [[模拟点击检测]] — 判定 Web 点击是真人还是自动化/设备墙的机制，HarmonyOS ArkWeb 带配额限制
- [[Exif元数据]] — 嵌入图像的扩展元数据（创作者/镜头参数/地理位置），上传网络前默认应剥离敏感项
- [[线性探测]] — 开放寻址冲突策略：slot 被占按步长向后连续尝试，JDK ThreadLocalMap 采用
- [[内存池化]] — 预分配按线程切分内存块，热路径无锁化，Netty ByteBuf 分配实践
- [[日志分析]] — 实时监控/回溯浏览/上下文还原/时间窗口切片/统计聚合五条能力路径，生产排障基本功

## Sources (2026-09-14 批量 ingest - 29 篇文章)
- [[摘要-领导商量其实是通知]] — 职场沟通：领导"商量"实为通知，识别权力语言与应对策略
- [[摘要-产品人失守的三道门]] — 产品经理失守路径：伪需求/甩锅/附和老板，三道门一步步退让
- [[摘要-elk日志系统搭建教程]] — ELK 日志系统从零搭建：Filebeat + Logstash + ES + Kibana 保姆级教程
- [[摘要-gpt-image-2.5做图工作流]] — GPT Image 2.5 从"生图"到"做图"工作流体验
- [[摘要-ai大厂抢输入法入口]] — 输入法成为 AI 大厂争夺的下一个超级入口
- [[摘要-agentmemory开源记忆层]] — AgentMemory 开源记忆层解决 AI 编程助手"失忆"问题
- [[摘要-claude-code-8问最狠难题怎么破]] — Claude Code 8 个最狠难题排障指南
- [[摘要-ai长剧的尴尬降本容易赚钱难]] — AI 长剧降本容易赚钱难的商业模式困境
- [[摘要-模型发布比快递还快AI产品经理该怎么选]] — 模型选型四点建议：AI 产品经理在模型快速迭代中如何选
- [[摘要-小米的营销真的有点可怕]] — 小米营销方法论与需求分类解析
- [[摘要-向量检索引擎从embedding到相似度匹配的工程实践]] — 向量检索引擎工程实践：从 Embedding 到相似度匹配
- [[摘要-美国版豆包又更新了]] — Gemini Desktop 与 Antigravity 撞车，"美国版豆包"又更新了
- [[摘要-gavin-baker-所有人都在等ai泡沫但算力还是不够]] — Gavin Baker：所有人都在等 AI 泡沫，但算力还是不够
- [[摘要-codex差点把我搞疯]] — Codex 部署踩坑实录
- [[摘要-4万弹珠机项目程序员ai提效20天交付]] — 4 万弹珠机项目，程序员 AI 提效 20 天交付
- [[摘要-prompt-skill-做减法]] — 模型越聪明，Prompt 和 Skill 越要做减法
- [[摘要-ai产品商业模式拆解]] — 拆解 AI 产品商业模式：别迷信技术，这才是真相
- [[摘要-openai产品设计负责人对话]] — 对话 OpenAI 产品设计负责人：只会往聊天框里堆功能的产品设计师只是在假装做 AI 产品
- [[摘要-ai客服项目复盘72%接管率]] — 从 0 到 72% 接管率：一个 AI 客服项目的完整复盘
- [[摘要-ai产业升级与普通人成长困境]] — AI、产业升级与普通人的成长困境
- [[摘要-阿里不推荐keyset遍历hashmap]] — 为什么阿里不推荐使用 keySet() 遍历 HashMap
- [[摘要-短剧app广告变现策略]] — 短剧 APP 广告变现策略与商业模式
- [[摘要-用扣子搭ai客服接单教程]] — 用扣子搭 AI 客服从 0 到 1 接单保姆级教程
- [[摘要-产品经理行业赛道全景与能力差异]] — 同样叫产品经理，换个行业为什么面试难度和薪资差这么多
- [[摘要-ai-native组织运行方式]] — 当 Agent 成为正式参与者，AI Native 组织如何运行
- [[摘要-sqlite嵌入式数据库引擎]] — SQLite 3.x 全球部署最广泛的零配置嵌入式 ACID 关系型数据库引擎
- [[摘要-ai文案工具架构复盘]] — 30 秒出一条多渠道电商文案：AI 文案工具架构复盘
- [[摘要-10亿数据快速插入mysql方案]] — 阿里终面：10 亿数据如何快速插入 MySQL
- [[摘要-字节开源openviking-agent上下文数据库]] — 字节开源 OpenViking Agent 上下文数据库

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-14 新增 ingest)
- [[Filebeat]] — Elastic 开源轻量级日志采集器，ELK 第一环
- [[AgentMemory]] — 开源 AI Agent 记忆层项目，解决编程助手"失忆"问题
- [[GavinBaker]] — 知名科技投资人/分析师，AI 算力需求乐观派
- [[HashMap]] — Java 核心数据结构，基于哈希表的键值对存储

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-14 新增 ingest)
- [[向量检索引擎]] — 基于 Embedding 向量进行相似度匹配的检索引擎
- [[ELK日志系统]] — Elasticsearch + Logstash + Kibana 组合的日志采集分析系统
- [[短剧广告变现]] — 短剧 APP 通过广告投放实现流量变现的商业模式
- [[AI客服]] — 基于 AI 的自动客服系统，核心指标为接管率
- [[AI文案工具]] — 基于 AI 自动生成营销文案的工具
- [[批量数据插入]] — 大规模数据高效写入数据库的技术方案
- [[上下文数据库]] — 火山引擎 OpenViking 提出的虚拟文件系统，统一知识库/记忆/技能
- [[输入法入口]] — AI 大厂争夺的下一个超级入口，输入法作为 AI 交互第一触点
- [[产品经理行业差异]] — 不同行业的产品经理在面试难度、薪资、能力要求上差异巨大
- [[PromptSkill做减法]] — 模型越聪明，Prompt 和 Skill 越需要精简的趋势

## 2026-09-15 新增 ingest（7 篇文章）
- Sources: [[摘要-huashu-report-skill]]、[[摘要-weknora-微信ai知识库开源]]、[[摘要-codex-gpt6-astra额度优化]]、[[摘要-gpt-image-2-5-提示词教程]]、[[摘要-openwiki-为什么越来越多人用]]、[[摘要-itext9-java-pdf]]
- Entities: [[Huashu-Report]]、[[WeKnora]]、[[GPT-Image-2.5]]、[[DeepAgents]]、[[iText9]]
- Concepts: [[Claims溯源]]、[[编译器模式vs解释器模式]]、[[报告原型分类]]
- 更新: [[OpenWiki]]、[[花叔]]、[[Codex]]、[[腾讯]]、[[小锋]]、[[LLMWiki]]、[[上下文压缩]]
- 重复副本归档: SpringBoot 获取真实客户端 IP（见 [[摘要-springboot获取真实客户端ip]]）

## 2026-09-15 lint 修复 - 新建 104 页

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[办公Agent]] — 面向办公场景的 Agent 形态：文档生成、数据清洗、会议总结、日程协作；豆包工作、千问办公、W…
- [[本地部署]] — 把模型部署在自有机器而非云端的做法，涉及 GGUF 量化、显存估算、Swap 配置与离线数据闭环
- [[变更治理]] — 对配置与规则的变更做申请、评审、灰度、回滚的全流程管理，是企业配置中心的成熟度标志
- [[不确定性上浮]] — 与「确定性下沉」相对的设计取向：让不确定性越靠上、越接近人决策的层，底座保持确定可测
- [[产品经理角色]] — 产品经理的职责边界与定位：定义问题、定义成功标准、协调资源；也是「领导商量其实是通知」等职场议题…
- [[传统RAG]] — 原始 RAG 范式：切块、嵌入、向量库、检索、拼接上下文、生成；检索过程黑盒、用完即弃，可审计性…
- [[创业方法论]] — 创业从 0 到 1 的方法体系，核心争论是价值创造还是价值捕获、是抢存量还是造增量
- [[代理认证]] — 通过代理访问目标服务时的身份认证机制（HTTP 代理 Basic/NTLM、SOCKS5 用户名…
- [[代码能力]] — AI 模型完成编程任务的能力维度：代码生成、理解、调试、重构与端到端交付；前沿模型竞争的核心指标…
- [[代码审查]] — 通过人工或 AI 评审他人代码来保障质量、传递知识、约束规范的过程；Open Code Revi…
- [[递归式自我改进]] — AI 系统用自身产出参与自身训练或优化的循环（RSI），GPT-6 训练后期被工程师称为「递归式…
- [[关键词研究]] — 找出目标用户真实搜索词的调研过程，是 SEO 与内容策略的起点；工具如 Ahrefs、Semru…
- [[国产芯片]] — 中国自主 AI 训练与推理芯片（华为昇腾、寒武纪、海光等），是超大规模推理集群的国产化路径，也是…
- [[过拟合]] — 模型在训练集上表现好但泛化差的现象；LoRA 微调小数据集时的高频风险，需用验证集与早停控制
- [[激素监测]] — 通过可穿戴传感器持续采集生理信号并反推激素变化（如经前期波动）的技术方向，Clair 女性健康手…
- [[可穿戴设备]] — 佩戴在身上的传感终端形态（手环、贴片、戒指），是健康数据的持续采集入口
- [[可观察检索]] — 让检索过程可被观察、评估与调试的检索范式，与黑盒检索相对，是 RAG 可审计化的方向
- [[幂等性]] — 同一操作执行一次与多次效果相同；消息重试、表单重复提交、分布式协调都必须解决的性质
- [[内容版本管理]] — 对内容稿件做版本留痕、比对与回滚的能力，是 CMS 在 AI 参与创作后的必要约束
- [[配置复用]] — 让同一份配置在多个环境与服务间共享并保持一致的机制，与配置作用域共同决定配置的可维护性
- [[配置中心]] — 集中管理应用配置并提供动态下发、权限、审计与灰度能力的平台（Nacos、Apollo、Consu…
- [[确定性工程]] — 把不确定的 LLM 输出用确定性流程（校验、规则、编译期检查）约束为可交付结果的工程方法
- [[人效管理]] — 以单位人力产出为核心指标的管理方法；AI 时代的度量正从人均营收转向 Token 效率等新型指标
- [[认知偏差]] — 人类系统性偏离理性判断的思维倾向（确认偏误、锚定效应等）；也是理解 AI 讨好偏见的对照概念
- [[沙箱]] — 隔离执行环境：为 Agent 工具调用提供受限的文件系统、进程与网络边界，即使出错也不影响宿主系…
- [[审核流程]] — 内容从草稿到发布的评审路径（自审、他审、合规审），常与状态机一起设计
- [[数据分析Agent]] — 以 Agent 形态执行数据分析任务（取数、清洗、口径核对、出图），核心难点是口径标准而非模型能…
- [[数据治理]] — 对数据的质量、口径、权限、生命周期做统一管理的体系；AI 项目里数据清洗规则必须可回滚、可审计
- [[推理系统]] — 承接模型上线后请求的整套软件栈（调度、批处理、KV 管理、量化、多卡切分），决定单位 Token…
- [[维度文档]] — 明确每个分析维度（城市、渠道、时间粒度）定义与口径的文档，是数据分析 Agent 对齐口径的依据
- [[物联网]] — 通过传感器与网络让物理设备联网交换数据的技术体系（NB-IoT、MQTT、LoRa），GPS 定…
- [[向量数据库]] — 以高维向量为主键并提供 ANN 近似最近邻检索的数据库（Faiss、Milvus、Chroma、…
- [[虚拟文件系统]] — 用统一文件系统接口封装异构数据源（知识库、记忆、技能）的抽象层，OpenViking 与 LLM…
- [[语音AI]] — 语音识别与合成能力在 AI 产品中的集成形态，女性健康手环等产品用它做语音交互
- [[灾难性遗忘]] — 模型在继续训练后丢失原有能力的现象，是 LoRA/SFT 微调的核心风险之一
- [[张量并行]] — 把单层权重矩阵按维度切分到多卡并行计算的推理与训练策略，与流水线并行互补，用于单步加速
- [[长上下文]] — 模型支持超长输入窗口的能力（128K 到 1M token），带来窗口利用、KV Cache 成…
- [[知识库]] — 组织或个人结构化沉淀的知识集合；AI 时代的核心问题是「怎么把散落的知识喂给 Agent」，而不…
- [[知识库数据资产]] — 把知识库当作可复用、可估值的数据资产来运营，与「一次性检索工具」相对
- [[职场弱势]] — 组织中信息不对称导致的话语权弱势状态（如「领导商量其实是通知」），是职场沟通技巧的讨论起点
- [[状态机]] — 用有限状态与受控迁移描述对象生命周期的建模方法；CMS 审核流、共识算法、任务调度都靠它
- [[组织变革]] — 组织结构、流程与人员配置的系统性调整；Agentic Organization 背景下表现为拆墙…
- [[组织数据资产]] — 组织内部沉淀的结构化数据（客户、交易、行为、知识库）作为核心资产的视角；飞书与豆包打通后的关键议…
- [[最终一致性]] — 放弃强一致、允许短暂不一致以换取可用性与性能的分布式一致性模型；Spring 事件与消息队列场景…
- [[ABAC]] — 基于属性的访问控制：用主体、资源、环境属性组合表达式做授权决策，比 RBAC 更细但更难治理
- [[AGI]] — Artificial General Intelligence：具备通用人类水平智能的 AI；B…
- [[AI安全]] — 确保 AI 系统不被滥用、不造成危害的工程与治理体系；GPT-6 是首个触到网络安全 Criti…
- [[AI对齐]] — 让 AI 目标与人类意图保持一致的研究方向；「智能的进步不保证对齐的进步」是 Pachocki …
- [[AI内容生产]] — 用 AI 生成并批量产出内容（文案、图片、视频）的生产方式，倒逼 CMS 重做版本、审核与数据回…
- [[AI视频生成]] — 用扩散或 DiT 模型从文本、图片生成视频的技术与产品形态，2026 年赛道竞争激烈
- [[AI讨好偏见]] — 模型倾向迎合用户观点的偏差（Sycophancy），会降低事实性；对抗方法是钢人论证与双向对称对…
- [[B端Agent]] — 面向企业客户的 Agent 产品分层：规则、Workflow、LLM 节点、Agent；确定性下…
- [[ChatML]] — Chat 模型的对话标记格式（system、human、gpt 轮次），SFT 微调数据集的常用…
- [[DPO]] — Direct Preference Optimization：绕开显式奖励模型，直接在偏好对上优…
- [[FDA510k]] — 美国 FDA 的上市前通知程序，二类医疗器械通用审批路径；女性健康手环等消费健康设备需评估是否适…
- [[FDE]] — Forward Deployed Engineer：深入客户现场、把通用能力工程化为可交付产品的…
- [[FOR压缩]] — Frequent OR 编码：倒排索引 Posting List 的压缩方案，用 WAND/BM…
- [[GroundTruth]] — 人工确认的标准答案集合，用于评估数据分析 Agent 与 RAG 的准确性；口径管理的基础设施
- [[KV缓存压缩]] — 降低 Transformer 推理时 KV Cache 显存占用的技术族：量化、共享、驱逐、滑动…
- [[LayerSplit]] — 把模型层按 Layer 切分到多设备执行的技术，与张量并行、流水线并行共同构成大模型分布式推理的…
- [[Marketplace]] — 双边或多边市场：平台同时服务供给方与需求方，价值随两侧规模共同增长（网络效应），核心是撮合而非卖…
- [[Paxos]] — 经典分布式共识算法（Lamport 1990）：通过 Prepare/Promise/Accep…
- [[PermissionRequest]] — Claude Code Hooks 事件：工具调用请求权限时触发，可拦截或自动批准
- [[PostToolUse]] — Claude Code Hooks 事件：工具调用成功返回后触发，可用于校验输出、注入上下文
- [[PreCompact]] — Claude Code Hooks 事件：上下文压缩前触发，用于在压缩前抢救关键信息
- [[PreToolUse]] — Claude Code Hooks 事件：工具调用前触发，是「防危险命令」的第一道闸门
- [[QLoRA]] — 量化版 LoRA：把基座模型量化到 4-bit 后只训练低秩适配器，显著降低微调显存门槛
- [[Raft]] — 可理解的分布式共识算法（Ongaro & Ousterhout 2014），拆成领导者选举（随机…
- [[ReBAC]] — 基于关系的访问控制：沿「用户到组到资源」的关系图判定权限，适合多租户与共享资源场景
- [[Resume模式]] — 从已保存状态恢复执行的模式（Agent 会话、工作流、终端会话），减少重复上下文开销
- [[RLVR]] — Reinforcement Learning with Verifiable Rewards：用…
- [[SessionStart]] — Claude Code Hooks 事件：新会话启动时触发，可注入项目上下文、恢复记忆
- [[SFTP传输]] — 基于 SSH 的文件传输协议，比 SCP 更安全可控；FinalShell、Xshell 等运维…
- [[Stop]] — Claude Code Hooks 事件：Agent 停止响应时触发，可检查是否真的完成、追加总…
- [[TD残差]] — Temporal Difference 误差：当前估值与「下一步估值加奖励」之差，是 Actor…
- [[TermDictionary]] — 倒排索引中间层：存储词项并指向 Posting List 的位置，通常配合 FST 做压缩与二分…
- [[VSCode扩展]] — 在 VS Code 内以插件形态提供能力的载体；AIAgentsTerminal 这类「一键启动…
- [[OpaqueRecurrence]] — 不透明递归（opaque recurrence）：指大模型在推理时把一部分本来可以监控的中间推理…

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[阿里巴巴]] — 中国电商与云计算集团，旗下有阿里云、通义千问、ModelScope，并开源了 Open Code…
- [[阿里云]] — 阿里巴巴的云计算业务，提供通义千问、ModelScope、DashScope API 与算力，是…
- [[机器人]] — 具备感知与执行能力的物理自动化设备；AI 泡沫讨论中常被拿来类比自动驾驶
- [[即梦]] — 字节跳动 AI 视频与图像生成产品，主打中文创作者场景
- [[可灵]] — 快手 AI 视频生成产品，以高质量长视频生成见长
- [[千问办公]] — 阿里通义千问的办公 Agent 产品，把大模型能力嵌入文档、表格与协作流，与豆包工作、飞书构成办…
- [[自动驾驶]] — 车辆自主驾驶技术；与机器人一起被视为 AI 落地的长期赛道，也是 AI 泡沫争论的反例论据
- [[Autowired]] — Spring 依赖注入注解：按类型自动装配 Bean，是动态切换实现类、Smart DI 等方案…
- [[ClaudeFable5]] — Anthropic Claude 的旗舰模型档位，常被拿来做 GPT-6 Astra 的能力对标
- [[ComfyUI]] — 基于节点的 Stable Diffusion 工作流工具，用可视化 DAG 编排采样与后处理，适…
- [[GoogleADK]] — Google Agent Development Kit：Google 面向 Agent 开发的…
- [[Hermes]] — Nous Research 的开源模型与编程 harness 系列，以工具调用与自我进化见长
- [[Jackson3TypeHandler]] — Jackson 3 对应的 MyBatis TypeHandler，负责 JSON 字段与 Ja…
- [[ModelScope]] — 阿里达摩院开源的模型社区与框架，提供模型下载、微调与部署工具链
- [[OFD]] — 国产版式文档格式（Open Fixed-layout Document），与 PDF 并列；kk…
- [[OiiOii]] — AI 动画与视频生成产品，常被用来与 MiniMax Design、Runway 做横评
- [[PDF.js]] — Mozilla 开源的浏览器端 PDF 渲染库，是 kkFileView 在线预览 PDF 的底…
- [[Pika]] — AI 视频生成公司，主打图生视频、文生视频与视频编辑
- [[Python]] — 通用解释型编程语言，AI 生态的主导语言；requests、aiohttp、httpx 等库的 …
- [[Qwen2]] — 阿里通义千问第二代模型系列，常被用作 GGUF 量化与本地部署的基座模型
- [[RoaringBitmaps]] — 面向整型集合的高效压缩数据结构，倒排索引 Posting List 常用它替代传统 FOR 编码
- [[Runway]] — AI 视频生成公司，Gen 系列主打影视级生成与编辑，是视频生成赛道头部玩家
- [[S4HANA]] — SAP 的 HANA 内存计算企业套件，是财务数字化三层架构中报表合并与集团科目的典型实现
- [[Stargate]] — OpenAI 位于得州的超大规模训练基地，GPT-6 预训练动用了超 10 万块 GPU
- [[Transformers]] — Hugging Face 的模型训练与推理框架，是 LoRA-SFT 微调的标准工具链
- [[ZonedDateTime]] — java.time 中携带时区信息的日期时间类型，跨时区处理应优先于 Date 与 LocalD…


## 2026-09-15 lint 修复 - 补登记 31 页

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[动态映射]] — 动态映射（Dynamic Mapping）是 Elasticsearch 在未显式定义 Mapp…
- [[多Agent共享记忆]] — 多 Agent 共享记忆是指通过统一的上下文数据库（如 OpenViking），让不同 Agen…
- [[口径管理]] — 口径（Ground Truth）是一个指标的计算规则——分子是什么，分母是什么，哪些场景计入，哪…
- [[配置作用域]] — 配置作用域回答"规则在哪里有效"，不是一棵树，而是一组解析条件。最终配置是系统在"空间 × 类型…
- [[确定性下沉]] — 确定性下沉是 Agent 产品的核心架构原则：能写成规则的不要交给大模型，能固化成 Workfl…
- [[上下文分层]] — 上下文分层是 OpenViking 的核心检索机制，为内容生成三层上下文：L0摘要层→L1概览层…
- [[Agent扩展层级]] — Agent 扩展层级是指对 AI Agent 系统进行能力扩展时的不同深度等级。不同层级修改的对…
- [[ESKeyword]] — keyword 是 Elasticsearch 中用于精确匹配、排序和聚合的字符串类型，不会被分…
- [[ESMapping]] — Mapping 是 Elasticsearch 中定义索引字段名、数据类型及相关配置的过程，类似…
- [[ESNested]] — nested 是 Elasticsearch 中用于存储嵌套对象的特殊数据类型，能够保持嵌套对象…
- [[ESObject]] — object 是 Elasticsearch 中用于存储 JSON 对象的默认数据类型，支持嵌套…
- [[ESText]] — text 是 Elasticsearch 中用于全文检索的字符串类型，会被分词器处理，将文本拆分…
- [[ESType]] — Type 是 Elasticsearch 7.0 之前用于在索引内逻辑分组文档的概念，类似于关系…
- [[GraphWorkflow]] — Graph Workflow 是 Google ADK 2.0 引入的工作流编排模式，将 Age…
- [[LLM Loop]] — LLM Loop（大模型循环）是 AI Agent 的核心运行机制：大模型在一个循环中不断思考、…
- [[PostingList]] — Posting List（倒排列表）是倒排索引三层结构的底层，存储每个词条对应的文档信息列表，包…
- [[RepairLoop]] — Repair Loop（自动循环修复）是 Agent 的自我纠错机制：Agent 修改代码后进入…
- [[scaled_float]] — scaled_float 是 Elasticsearch 中用于存储精确数值的浮点类型，通过指定…
- [[AI产品]] — 以模型能力为产品核心链路的一类产物：模型不再是产品的附属功能，而是定价、交付与迭代节奏的决定项。…

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[人人都是产品经理]] — 中国产品人社区与内容平台（woshipm.com），聚集产品经理与运营从业者，既有产品方法论与增…
- [[Ahrefs]] — 专业的SEO工具平台，提供关键词研究、竞品分析、内容差距挖掘等功能。
- [[AIAgentsTerminal]] — AI Agents Terminal 是一个 VS Code 扩展，把本机已安装的 AI CLI…
- [[ClairHealth]] — Clair Health 是一家专注于女性健康的可穿戴设备公司，通过多模态生物传感和机器学习实现…
- [[OpenCodeReview]] — Open Code Review 是阿里巴巴开源的 AI 代码审查 Agent，源自内部官方 A…
- [[OpenViking]] — OpenViking 是火山引擎开源的面向 AI Agent 的上下文数据库，以虚拟文件系统统一…
- [[Pi (coding harness)]] — Pi（pi.dev）是 Earendil Inc. 出品的**极简终端编程 Agent 基座**…
- [[Semrush]] — 专业的SEO工具平台，提供关键词研究、竞品分析、内容差距挖掘等功能。
- [[SpringSmartDI]] — `spring-smart-di` 是一个扩展 Spring `@Autowired` 注入逻辑…

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-16 新增)
- [[QQ互联]] — 腾讯开放平台第三方登录授权服务，基于 OAuth 2.0 协议，支持网站应用接入 QQ 账号登录
- [[程序员小灰]] — 微信公众号「程序员小灰」作者，专注 AI 工具、Skills 生态、AI 副业变现等领域的平民化教程分享
- [[ClaudeObsidian]] — 开源知识库管理工作流工具，封装规则/检索脚本/一致性校验器，自生长知识库的进阶工程化方案

### Sources (2026-09-16 新增)
- [[摘要-pi-agent-study-01-pi-overview]] — 本篇是 Pi (pi.dev) 系统学习的第一课笔记，主要讲解 Pi 的定位、核心理念以及与其他…
- [[摘要-pi-study-02-architecture]] — 本篇是 Pi (pi.dev) 系统学习的第二课笔记，详细讲解 Pi 的整体架构。Pi 采用"小…
- [[摘要-spring-smart-di-动态切换实现类]] — `spring-smart-di` 是对 Spring `@Autowired` 注解的创新性扩…
- [[摘要-elasticsearch-深度分页]] — 犬小哈从面试视角深度剖析 ES 深度分页问题
- [[摘要-oauth2-第三方登录]] — 犬小哈 OAuth 2.0 第三方登录完整教程
- [[摘要-workbuddy-15技能推荐]] — 程序员小灰 2026-09 WorkBuddy 最值得推荐 15 个技能
- [[摘要-workbuddy-obsidian-知识库]] — 苏三 2026-09-16 WorkBuddy + Obsidian 自生长知识库保姆级教程

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-17 新增)
- [[AIXTV]] — AI 视频/漫剧创作平台，影视片场四步流水线 + Skill 导演对话式两种创作模式，支持 Seedance 2.5 和 MiniMax H3
- [[Doubao-Seed-2.1-Pro-0915]] — 火山方舟 Seed 模型升级版，1M 上下文 + 256k 深度思考，Agent 长任务防摆烂 + 降低工具幻觉
- [[DeepSeek-V4.1-Flash]] — DeepSeek V4 升级版，技术文件指出不同 Harness 影响结果，Claude Code 接入开箱即用接近峰值
- [[Next.js]] — 基于 React 的全栈前端框架，常与 FastAPI/PostgreSQL 搭配 Docker Compose 部署
- [[怪哥]] — AI 产品方向自媒体作者，提出模型超市策略与飞轮效应分析 WorkBuddy vs 豆包工作
- [[月鹿造物]] — AI 视频/漫剧创作方向作者，用 AIXTV 把《聊斋》做成动画
- [[卡尔的AI沃茨]] — AI 模型实测方向作者，五任务连测 Doubao-Seed-2.1-Pro-0915，提出 QBS 法
- [[码农刚子]] — 全栈开发方向作者，六年 ERP 经验，Docker 全栈部署实录提出国内源三件套
- [[老章]] — AI 编程方向作者（公众号 Ai 学习的老章），DeepSeek V4.1-Flash 四 Harness 横评

## 2026-09-20 新增 ingest（19 篇文章）

### Sources
- [[摘要-1panel-ai网关独立部署]] — 1Panel 开放 AI 网关独立部署，10 人及以下团队免费，集中管理多模型密钥/权限/配额
- [[摘要-gpt6-tripo-清明上河图3d游戏]] — GPT-6 Astra + Tripo + Three.js 把《清明上河图》做成 3D 游戏，Tripo 秒级生成生产级 3D 资产
- [[摘要-llamaindex-postgresql-rag持久化]] — CentOS 编译安装 PostgreSQL 18.6 + pgvector，对接 LlamaIndex 实现 RAG 向量持久化
- [[摘要-zvec-多平台支持全景]] — Zvec 进程内向量数据库多平台支持全景：六 SDK、四标准、索引平台适用性
- [[摘要-中美头部agent走向开放]] — OpenAI/Anthropic/腾讯不约而同开放 Agent 底座，竞争落到 Context，三条开放路径
- [[摘要-ai协作协议三层框架]] — AI Native 终局是组织协议，L1 人机/L2 团队/L3 组织价值三层协议
- [[摘要-flova-电商视频工作流]] — Flova 把详情页变成 16 秒宣传片，AI 视频工具竞争从"生成"转向"交付"
- [[摘要-workbuddy-12条使用技巧]] — WorkBuddy 踩坑 3 个月总结 12 条使用技巧，月访问量第一、安装量超 3000 万
- [[摘要-minimax-code-cli开源]] — MiniMax 开源 Code CLI（MIT），基于 Pi 框架，Turn Loop + 钩子机制
- [[摘要-阿里qovest金融投研agent]] — 阿里内测 Qovest 金融投研 Agent，"你负责判断，研究交给 Qovest"
- [[摘要-豆包座舱助手]] — 豆包与火山引擎发布座舱助手，参与汽车感知-决策-执行，首搭上汽荣威家越07
- [[摘要-wechat-ahp]] — VS Code 的 WeChat AHP 扩展，微信与 VS Code Agent session 双向实时同步
- [[摘要-工作记忆vs长期记忆上下文工程]] — 用工作记忆/长期记忆框架管理 AI 上下文，长对话先收口再开新对话
- [[摘要-anthropic优化生物模型]] — Anthropic 让 Claude 优化 30+ 生物模型，FlashPairformer kernel 加速，蛋白设计成本降 98%
- [[摘要-kimi向左claude-gpt向右]] — Kimi Code 桌面客户端做加法，Claude/ChatGPT 合并客户端做减法
- [[摘要-seed-2-1-pro升级实测]] — Seed-2.1-pro 升级实测：小游戏/建模/办公题，字节基模后劲来了
- [[摘要-workbuddy-腾讯乐享知识库]] — WorkBuddy + 腾讯乐享搭建团队知识库，解决文档半衰期
- [[摘要-10道ai-agent高频面试题]] — 万字详解 10 道 AI Agent 高频面试题：Workflow/单多Agent/ReAct/CoT/Function Calling/MCP/RAG/Pass@k
- [[摘要-kimi-code桌面版体验]] — Kimi Code 桌面版体验：K3/K2.7 模型、Vite+Three.js 实测、Harness 成主角

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[1Panel]] — 37K Star 开源 Linux 服务器管理工具，开放 AI 网关独立部署
- [[Tripo]] — 3D 基座模型，文字/图片秒级生成生产级 3D 资产，P2.0 模型
- [[Flova]] — AI 视频生成工作流，把详情页变成宣传片，看成工作流而非模型
- [[Qovest]] — 阿里内测金融投研 Agent，面向专业个人投资者
- [[WeChatAHP]] — VS Code 微信同步扩展，AHP 解决多 Client 实时同步 Agent Session
- [[MiniMaxCode]] — MiniMax 开源 Code CLI，基于 Pi 框架，FrontierHarness Eval SOTA
- [[KimiCode]] — Kimi 桌面编程 Agent 客户端，K3/K2.7 模型，支持第三方模型
- [[Seed-2.1-pro]] — 字节自研基座大模型，Seed-Evolving 持续迭代，0915 固定版本
- [[腾讯乐享]] — 腾讯企业 AI 知识库，Agent 自主建库分类，解决文档半衰期
- [[豆包座舱助手]] — 豆包与火山引擎智能座舱 Agent，参与汽车感知-决策-执行
- [[Blender]] — 开源 3D 建模渲染软件，与 Tripo 等 AI 建模对比
- [[Three.js]] — JavaScript 3D 库，AI 生成 3D 资产的落地承载层

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-09-22 新增)
- [[Jev]] — 判断模型：不生成文本只输出结构化决策，RLCD训练/70-500ms/快193倍/输出免费
- [[TypeSafeAI]] — Jev母公司，前OpenAI研究员Diogo Almeida创办
- [[Perplexity]] — 答案引擎：月活破亿/估值200亿/引用优先架构/Comet浏览器赌注
- [[FDE]] — 前线部署工程师：平台落地最后一公里，国内同名不同岗
- [[Molio]] — 个人智能体平台：Agent+Wiki+Skill+Memory四要素，用户控制
- [[空气小猪]] — 语言学习App，AI客服七层能力架构实践案例
- [[ping命令]] — TCP/IP网络诊断工具，通过ICMP报文检测连通性，支持多种参数组合
- [[TradingAgents]] — 多智能体金融研究框架，基于LangGraph，GitHub 10.8万+ Star
- [[awesome-seedance]] — AI视频提示语模版开源项目，463条提示语实测，14个模版+25个Skills
- [[QoderSites]] — Qoder的发布能力，把本地原型变成可管理、可继续发布的在线站点

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-09-22 新增)
- [[RLCD]] — 校准决策强化学习：Jev训练方法，优化带诚实概率的答案
- [[SystemOne]] — 快思考模型：不思考直接反应，70-500ms给出判断结果
- [[粉色大象效应]] — 负向禁止在注意力机制植入错误答案的陷阱
- [[剪枝优化]] — 解决粉色大象效应：在分叉根部剪掉歪枝
- [[闭集白名单]] — 剪枝优化的提示词实现：正向约束替代禁止
- [[快慢分工]] — Agent架构共识：大模型慢思考+Jev快判断
- [[置信度校准]] — Jev每个答案附带校准概率，校准误差仅0.07
- [[网络连通性测试]] — 使用工具检测网络设备间通信能力的过程
- [[TTL]] — Time To Live，IP数据包生存时间，用于防止无限循环
- [[DOS攻击]] — 拒绝服务攻击，通过消耗资源使目标系统不可用
- [[NetBIOS]] — 网络基本输入输出系统，局域网内计算机通信协议
- [[多智能体金融研究]] — 使用多个AI智能体分工协作，模拟真实交易机构的研究、讨论和风控流程
- [[校准决策]] — 模型判断时给出概率，且概率在统计意义上可信
- [[AI视频提示语]] — 用于指导AI视频生成模型创建特定类型视频的结构化文本描述
- [[视频模版]] — 针对特定类型视频的结构化提示语模板
- [[判断模型]] — 专门训练用于处理分类、评分、选择等判断任务的AI模型
- [[Agent中间步骤]] — Agent工作流中不需要语言输出的大量判断、分类、路由等中间环节
- [[AI生成能力进生产管线]] — AI生成能力从效果演示走向能进生产管线
- [[原型发布]] — 将设计原型从本地文件或截图转换为可访问、可交互、可分享的在线链接
- [[同链接重新发布]] — 原型或网站更新后，使用相同的域名和链接发布新版本
- [[反馈数据持久化]] — 用户在原型或网站中提交的反馈数据能够被保存到数据库
- [[AI桌面宠物]] — 使用AI技术生成的桌面互动元素，提升打工人幸福感
- [[桌面视频壁纸]] — 使用AI生成的动态视频作为电脑桌面背景
- [[情绪价值]] — 产品为用户提供的情感满足和心理慰藉
- [[具身智能]] — AI系统与物理世界交互的能力，通过机器人等实体设备实现
- [[模型分工]] — 在AI系统中，将不同类型的模型分配到各自擅长的任务上
- [[Chunk分块]] — 将长文档切分成适合向量化和检索的小段文本的过程
- [[Embedding向量化]] — 将文本转换为向量（语义坐标）的过程
- [[向量检索]] — 通过计算语义相似度来查找相关内容的检索方式
- [[ContextualRetrieval]] — 在嵌入之前先给每个chunk补一段上下文说明的优化方法

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[AI网关]] — 集中管理多模型密钥/权限/配额/路由的中间层
- [[CoT]] — 思维链，推理前引导模型逐步推导
- [[Self-Refine]] — 自我修正范式，生成后审查修正
- [[RRF]] — 倒数排名融合，无监督融合多检索器结果
- [[Pass@k]] — k 次尝试至少一次成功的评估指标
- [[Pass^k]] — k 次尝试全部成功的评估指标
- [[ContextRot]] — 上下文腐烂，长上下文注意力稀释早期约束失效
- [[Lost-in-the-Middle]] — 中间迷失，模型对长文本中间位置注意力弱
- [[MCP协议]] — 模型上下文协议，标准化 Agent 与外部工具连接
- [[单Agent]] — 单 Agent 独立完成任务，路径写不死时使用
- [[多Agent]] — 多 Agent 分工协作，拆分能多出新信息时使用
- [[工具路由]] — 决定用哪个工具的路由策略
- [[上下文溢出]] — 上下文窗口满了，与 ContextRot 区分
- [[KV Cache]] — 缓存历史 token 的 KV 向量，降低推理成本
- [[AI Native]] — AI 原生组织形态，终局是组织协议
- [[组织协议]] — 多团队交换能力/价值/资源的协议
- [[智能座舱]] — 汽车内以 AI 为核心的交互控制系统
- [[手车互联]] — 手机与汽车能力协同，汽车可能比手机更适合 Agent
- [[知识治理]] — 团队知识资产的组织/维护/反哺/更新
- [[文档半衰期]] — 文档内容随时间过时失效的速度
- [[AI金融投研]] — 面向投资者的 AI Agent 应用方向
- [[Agent平台化]] — 头部厂商开放 Agent 底座让第三方开发
- [[Turn Loop]] — Agent 核心执行循环，每轮状态隔离 + 钩子机制
- [[Hook机制]] — Agent 生命周期事件挂载自定义逻辑
- [[扩展注册表]] — Agent 管理扩展的机制，生命周期状态机
- [[动画重定向]] — 把动作动画迁移到其他人物模型
- [[绑骨]] — 给 3D 人物架设骨骼系统产生动作
- [[进程内向量数据库]] — 嵌入宿主应用进程的向量数据库
- [[元数据过滤]] — 向量检索时按元数据过滤实现多租户隔离
- [[kernel优化]] — 定制 GPU kernel 提升计算效率
- [[蛋白设计]] — 用 AI 设计具有特定功能的蛋白质

### 更新
- [[WorkBuddy]]、[[DoubaoWork]]、[[Kimi]]、[[MiniMax]]、[[Pi]]、[[Claude]]、[[ChatGPT]]、[[Anthropic]]、[[OpenAI]]、[[腾讯]]、[[Doubao]]、[[VolcEngine]]、[[Tesla]]、[[Codex]]、[[ClaudeCode]]、[[Doubao-Seed-2.1-Pro-0915]]、[[上下文工程]]、[[长期记忆]]、[[ContextEngineering]]

## 2026-09-28 批量 ingest（43 篇文章）

### Sources
- [[摘要-面试官select-poll-epoll]] — select/poll/epoll 三代 IO 多路复用方案演进与面试精讲
- [[摘要-分库分表vs-newsql对比]] — 分库分表与 NewSQL 的架构对比与选型思考
- [[摘要-tidb-newsql入门]] — NewSQL 三代演进与 TiDB 技术路线科普
- [[摘要-atomic语言层三性质]] — Atomic 背后的原子性、可见性与有序性跨语言对比
- [[摘要-openclaw-net-nacos集成]] — OpenClaw.NET 集成 Nacos 实现 AI 工具零 LLM 治理
- [[摘要-服务器入侵应急处置]] — 服务器被入侵后的排查、清除与加固全流程
- [[摘要-github-cloudflare-picgo图床]] — GitHub + Cloudflare + PicGo 搭建免费图床
- [[摘要-workbuddy-5个产品经理skill]] — 实测 5 个 WorkBuddy 产品经理 Skill 全流程能力
- [[摘要-workbuddy-一句话需求实测]] — WorkBuddy 一句话需求生成产品的实测
- [[摘要-workbuddy-美业四场景]] — WorkBuddy 在美业行业的四个落地场景
- [[摘要-workbuddy-美图设计室ppt美化]] — WorkBuddy 外接美图设计室补齐 PPT 设计感
- [[摘要-豆包工作竞品视觉分析]] — 用豆包工作做竞品视觉分析与云电脑操作
- [[摘要-飞书豆包工作知识库邪修]] — 飞书插件 + 豆包工作搭建个人知识库的邪修玩法
- [[摘要-calendar-门店数据可视化]] — Calendar 日历表在门店数据可视化中的应用
- [[摘要-meta-muse-个人ai助理体验]] — Meta Muse 个人 AI 助理的体验测评
- [[摘要-扎克伯格谈muse-全栈护城河]] — 扎克伯格谈个人 Agent 必须从预训练开始设计
- [[摘要-meta-muse-承诺税]] — Meta 为超级智能愿景支付的"承诺税"分析
- [[摘要-a社o社价格战]] — Anthropic 与 OpenAI 大模型价格战的连锁反应
- [[摘要-pixverse-r2-世界模型产品流程]] — PixVerse R2 体验与世界模型产品流程变化
- [[摘要-豆包创意设计-seedream50flash]] — 豆包创意设计内测与 Seedream 5.0 Flash 特性
- [[摘要-ai自动下单消费的信任困局]] — AI 自动帮下单消费的信任与边界问题
- [[摘要-基元律动发布NeoHorse-Jev评测第一]] — 基元律动发布 NeoHorse-Jev，开源 Jev 评测登顶
- [[摘要-Jev爆火背后AI-Agent从三体人变地球人]] — Jev 爆火背后的判断模型经济逻辑
- [[摘要-拆100个Seedance提示词切片粒度黄金分割点]] — Seedance 提示词切片粒度的三个黄金分割点
- [[摘要-开源AI视频复刻神器Hypit]] — 开源 AI 视频复刻工具 Hypit 的玩法与生态
- [[摘要-3个人把AI动漫做成短剧平台Mochi]] — 3 人团队用 AI 动漫打造短剧平台 Mochi
- [[摘要-韩国短剧Vigloo加大AI投入]] — 韩国短剧产品 Vigloo 的 AI 投入与市场表现
- [[摘要-实测LibTV1.5五大新功能]] — LibTV 1.5 五大新功能与 AI 短剧工作流实测
- [[摘要-claude-code-多agent账单分层路由]] — Claude Code 多 Agent 账单翻倍的分层模型路由解法
- [[摘要-claude-code-agent视图与goal]] — Claude Code 改造成任务调度器的 Agent 视图设计
- [[摘要-claude-code-skill-7大反模式]] — 写了 50 个 Skill 总结出的 7 大反模式
- [[摘要-show-me-少写字多画图]] — ShowMe Skill 让 AI 少写字、多画图
- [[摘要-orca-ade多agent协作]] — Orca 多 Agent 协作与手机远程指挥的开源神器
- [[摘要-mobile-mcp-手机操作]] — MobileMCP 让 AI 操作安卓与 iPhone 手机
- [[摘要-为什么越来越多人用AutoGen]] — AutoGen 多智能体框架流行的原因解析
- [[摘要-vibe-coding-api-key泄露]] — 非技术背景做 Vibe Coding 踩过的 API Key 泄露坑
- [[摘要-机器视觉缺陷检测闭环]] — 一条机器视觉缺陷检测需求的完整闭环
- [[摘要-为什么越来越多人用onlyoffice]] — OnlyOffice 流行原因与 document.key 机制
- [[摘要-阿里云2026-agent调研报告解读]] — 阿里云 2026 AI Agent 开发者调研报告解读
- [[摘要-agent任务闭环五层模型]] — 对话框只是入口，Agent 核心是任务闭环五层模型
- [[摘要-deepseek-harness桌面客户端]] — DeepSeek Harness 官方桌面客户端体验
- [[摘要-倦怠社会]] — 《倦怠社会》读后感：你不是累了，是把自己活成了机器

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[TiDB]] — PingCAP 开源的分布式 NewSQL HTAP 数据库
- [[PingCAP]] — TiDB 背后的开源数据库公司
- [[黄东旭]] — PingCAP 联合创始人
- [[AtomicInteger]] — Java 提供无锁原子整型并发类
- [[张善友]] — 推动 OpenClaw.NET 集成 Nacos 的技术作者
- [[PicGo]] — 图床上传与图片管理工具
- [[老王霸]] — WorkBuddy 产品经理 Skill 的作者
- [[马佳彬]] — WorkBuddy 美业落地场景分享者
- [[美图设计室]] — 美图旗下设计工具，为 WorkBuddy 提供 PPT 美化能力
- [[杜小虎]] — 豆包工作竞品视觉分析实践者
- [[詹师兄]] — Calendar 门店数据可视化教程作者
- [[MetaMuse]] — Meta 推出的个人 AI 助理产品
- [[扎克伯格]] — Meta CEO，个人 Agent 全栈设计理念倡导者
- [[Meta]] — 推出 Muse 的社交与 AI 巨头
- [[Amazon]] — 被引作对照的科技巨头
- [[PixVerse]] — AI 视频生成产品，R2 版本探索世界模型流程
- [[支付宝]] — AI 自动下单消费场景涉及的支付平台
- [[基元律动]] — 发布 NeoHorse-Jev 的模型公司
- [[NeoHorse]] — 基元律动开源的 Jev 判断模型系列
- [[Hypit]] — 开源 AI 视频复刻工具
- [[Mochi]] — 3 人团队打造的 AI 动漫短剧平台
- [[ReelShort]] — 短剧出海头部产品
- [[Vigloo]] — 加大 AI 投入的韩国短剧产品
- [[Spoonlabs]] — Vigloo 背后的开发公司
- [[Krafton]] — 韩国游戏巨头，短剧领域相关方
- [[KukuTV]] — 印度短剧产品对照对象
- [[ShowMe]] — 让 AI 少写字、多画图的 Skill
- [[Orca]] — 多 Agent 协作、手机远程指挥的开源 ADE
- [[MobileMCP]] — 让 AI 操作手机的开源项目
- [[AutoGen]] — 微软开源的多智能体协作框架
- [[张亮-leo]] — Vibe Coding API Key 泄露复盘作者
- [[互联网产品经理Mik]] — 机器视觉检测产品文章作者
- [[小白跃升坊]] — 阿里云 Agent 调研报告解读作者
- [[Zoe产品手记]] — Agent 任务闭环文章作者
- [[欧阳俊杰]] — DeepSeek Harness 客户端文章作者
- [[韩炳哲]] — 《倦怠社会》作者，功绩社会理论提出者
- [[楼仔]] — 《倦怠社会》读后感作者

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[IO多路复用]] — 单线程监听多 socket 的机制，select/poll/epoll 为三代实现
- [[newsql]] — 融合 NoSQL 扩展性与 SQL 事务性的新一代数据库
- [[分布式事务]] — 跨库跨节点场景下保障数据一致性的机制
- [[htap]] — 同时支撑事务与分析的混合负载数据库架构
- [[原子性-可见性-有序性]] — 并发编程语言层的三大基本性质
- [[服务器入侵应急响应]] — 入侵后的排查、清除、加固五步处置流程
- [[图床]] — 托管图片并对外提供外链的存储服务
- [[数字外脑]] — 用 Skill 把个人经验沉淀为 AI 外部大脑
- [[一句话需求]] — 一句话描述即驱动产品的交互方式
- [[违禁词审查]] — 内容合规审查的自动化能力
- [[PPT成品感五要素]] — 判断 PPT 是否具备成品感的五个视觉要素
- [[竞品视觉分析]] — 用多模态模型批量分析竞品设计的方法
- [[知识入库复盘]] — 个人知识归档入库的复盘流程
- [[带双行描述的日历]] — 门店数据可视化中的日历表形态
- [[personal-ai-agent]] — 必须从预训练阶段开始设计的个人 AI Agent
- [[最小权限原则]] — 系统仅持有完成任务所需的最小权限集
- [[承诺税]] — 为宏大 AI 愿景提前支付的成本
- [[大模型价格战]] — 头部厂商模型 API 连续降价的竞争态势
- [[世界模型]] — 理解并模拟世界运行规律的模型方向
- [[画布式创作]] — 以无限画布为载体的创意设计交互范式
- [[消费执行Agent]] — 替用户执行下单支付的 Agent 形态
- [[决策接口]] — 判断模型对外暴露的决策调用接口
- [[决策数据]] — 用于训练判断能力的决策轨迹数据
- [[智能压缩]] — 把上下文压缩为高密度判断信息的机制
- [[经验编译器]] — 把经验编译为可复用决策的机制
- [[切片粒度]] — 视频提示词中片段划分的粗细程度
- [[视频工程]] — AI 视频复刻的工程化方法
- [[微短剧]] — 短小剧集内容形态，AI 深度渗透的赛道
- [[付费密度]] — 单位内容或用户的付费集中度指标
- [[导演Agent]] — 统筹剧组各环节的 AI 导演智能体
- [[3D运镜预演]] — 用 3D 预演规划镜头运动的方法
- [[agent-view]] — Claude Code 的任务调度视图与目标收敛机制
- [[agent-development-environment]] — 面向多 Agent 协作的开发环境
- [[mobile-agent]] — 操作移动端设备的 Agent 形态
- [[group-chat]] — AutoGen 的多智能体群聊协作模式
- [[API密钥安全]] — API Key 管理与防泄露的安全卫生实践
- [[机器视觉检测]] — 基于机器视觉的工业缺陷检测技术
- [[document-key机制]] — OnlyOffice 防重复编辑冲突的文档标识机制
- [[任务闭环]] — Agent 从受理到交付验收的完整闭环
- [[功绩社会]] — 韩炳哲提出的自我驱动式剥削社会形态
- [[规训社会]] — 韩炳哲所论靠禁令运作的前现代权力社会
- [[深度无聊]] — 产生创造力的无目的放空状态

### 更新
- [[WorkBuddy]]、[[DoubaoWork]]、[[Feishu]]、[[沉默王二]]、[[OnlyOffice]]、[[苏三]]、[[阿里云]]、[[ClaudeCode]]、[[模型路由]]、[[Subagent]]、[[DeepSeek]]、[[goals]]、[[Worktree]]、[[Skill]]、[[SkillSoftLink]]、[[程序员追风]]、[[VibeCoding]]、[[企业Agent落地]]、[[AgentEval]]、[[DeepSeekHarness]]、[[办公Agent]]、[[OpenClaw]]、[[Anthropic]]、[[Opus]]、[[OpenAI]]、[[GPT-6]]、[[Fable 5.1]]、[[Kimi]]、[[Cursor]]、[[AI视频生成]]、[[AI视频提示语]]、[[Seedream]]、[[Seedance2.5]]、[[豆包]]、[[Jev]]、[[判断模型]]、[[LibTV]]、[[微短剧]]、[[ShardingSphere]]、[[sharding]]、[[CAP理论]]、[[Paxos]]、[[Golang]]、[[Python]]、[[Nacos]]、[[OpenClawNET]]、[[AI Registry]]、[[Linux]]、[[Cloudflare]]、[[GitHub]]、[[小哈]]


## 2026-09-29 批量 ingest（5 篇文章）

### Sources
- [[摘要-idea-2026-2-必装插件-top100]] — IDEA 2026.2 必装插件 Top 100 与三大趋势（AI 原生化/MCP 标准化/LSP 开源化）
- [[摘要-dsh桌面版-electron源码解析]] — DeepSeek 桌面版 Electron 架构、profile 插件隔离与无沙箱风险源码解析
- [[摘要-豆包vibe-coding淘宝宣传页]] — 非技术背景用豆包工作完成淘宝宣传页的实测与延迟切换技巧
- [[摘要-marvis团队管家升级]] — Marvis 新增团队管家/本地知识库/硬件生态的大升级解读
- [[摘要-claude-code-skill删80%精选]] — Claude Code Skill 断舍离：描述预算坑与精选 10 个 Skill

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[Marvis]] — 腾讯 AI 硬件管家产品，团队管家与 NAS 生态布局
- [[通义灵码]] — 阿里 AI 编码插件，IDE 插件市场安装量 2.5M+
- [[GitHubCopilot]] — 2026.2 起在 IDEA 中从插件变为原生内置
- [[antigravity-awesome-skills]] — 37K star、1400+ Skills 的生态聚合仓库
- [[安全沼]] — 豆包工作 Vibe Coding 实测作者
- [[Electron]] — 跨平台桌面框架，DSH 桌面版打包载体

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[Logpoints]] — 非侵入式日志断点调试方式（IDEA 2026.2 内置）
- [[everything-is-a-plugin]] — DeepSeekHarness 一切皆插件的架构理念与代价
- [[Skill描述预算]] — Claude Code 预加载 Skill 描述的 1% 上下文预算机制
- [[团队管家]] — Marvis 按管家角色拆分子 Agent 的产品形态

### 更新
- [[苏三]]、[[IntelliJIDEA]]、[[DeepSeekHarness]]、[[沉默王二]]、[[Cordis]]、[[码哥字节]]、[[豆包工作]]、[[腾讯]]、[[WorkBuddy]]、[[Superpowers]]、[[Seedance]]

## 2026-10-08 ingest（71 篇新增）

### Sources
- [[摘要-豆包Spell对标Muse]] — 字节4月起内测个人助理代号Spell对标Muse，梳理Muse/GrokBot/Manus战局与字节三道坎
- [[摘要-workbuddy-agnes-短视频]] — WorkBuddy总导演+Agnes免费出图+ffmpeg本地合成的零成本短视频七步流水线
- [[摘要-hi-ic与组织变革]] — Elena Verna提出HI-IC：AI把影响力与headcount分开，管理应是职业路径而非晋升
- [[摘要-重读苦涩的教训]] — 用Bitter Lesson的scaling逻辑推翻垂直Agent平台创业设想，Agent强化终被模型智能抹平
- [[摘要-产品经理转型FDE指南]] — PM转FDE六步路径：扎进客户现场交付并回流产品，破除三个错觉
- [[摘要-windows-cli-引号陷阱]] — cmd.exe把单引号当字面字符导致--resume 'uuid'失败，三shell引号语义差异
- [[摘要-Manus2通用Agent]] — Manus 2.0用新Harness+Cascade把通用做成体验，Studio/Cue整合入口与调度能力
- [[摘要-instinct创始人对话个人agent]] — Instinct创始人：个人Agent自研混合推理管线降本，商业模式终局是AI版苹果商店
- [[摘要-openclaw-agent浪潮养虾养不活]] — OpenClaw 24.8万星登顶但封装层产品集体撤退：无壁垒+边际成本压垮免费模式
- [[摘要-jev哑巴模型产业改变]] — "哑巴模型"Jev只输出判断不聊天，是模型分档趋势的极端样本，凸显多模型路由价值
- [[摘要-openai-devday-2026-gpt61sol-dots]] — OpenAI DevDay连发20+：Dots自带云电脑7×24主动干活，GPT-6.1 Sol价格砍80%
- [[摘要-muse爆火大厂冲进personal-agent]] — Muse点燃三周集体冲锋：腾讯三线、阿里押记忆、字节Spell，真战场是平台那堵墙
- [[摘要-anthropic-glm53网络安全评估]] — Anthropic评估GLM-5.3已能自主开发端到端漏洞利用且护栏易绕过
- [[摘要-a16z-personal-agent对话]] — a16z：省钱场景切入、Proactivity是护城河但有红线、Invisible Agent是理想形态
- [[摘要-idea五款代码质量检查插件]] — 五款IDEA代码质量插件选型：Alibaba规约查规范，PMD+FindBugs+SonarLint找bug
- [[摘要-instinct-客服决策模型]] — ZooWork开源客服决策模型Instinct：5B定制+校准输出替代通用LLM做售后决策
- [[摘要-personal-agent六条海外路线]] — 入口/上下文/权限/执行/信任五维度拆解六条海外路线，胜负手是默认委托权
- [[摘要-gemini4-argon发布与刷榜质疑]] — Gemini 4 Argon跑分领先但遭Benchmaxxing质疑，真实业务落地有距离
- [[摘要-claude-code-mcp-unity游戏]] — Claude Code+动态注册MCP服务器从空文件夹做出可玩Unity游戏，附Skill/MCP开销权衡
- [[摘要-ai产品经理经营判断力]] — AI消解执行瓶颈后判断力成新瓶颈，Cynefin分域+半人马模型定义人机分工
- [[摘要-spring-retry-vs-guava-retry]] — Spring-Retry只按异常重试，Guava Retrying还可按返回值重试，附策略与退避对比
- [[摘要-微服务多级缓存架构]] — 本地缓存→Redis→MySQL分级兜底+MQ双写一致性的多级缓存设计
- [[摘要-独立开发者推广困局]] — 推广从写第一行代码前开始：公开构建攒信任+ASO长尾获客
- [[摘要-谷歌发布gemini4-argon]] — Gemini 4定位"工作模型"、分阶段开放，内部案例与定价解读
- [[摘要-9家ai大厂token福利]] — 国庆前后9波AI大厂模型/会员免费福利汇总（附到期时间）
- [[摘要-clawgod解锁claude-code]] — 一行命令解锁Claude Code全部权限的开源补丁ClawGod：解锁清单、卸载与风险
- [[摘要-gemini4-argon长程工程智能体]] — 谷歌无预告发布Gemini 4 Argon：100万输出Token支撑长程工程闭环与安全霸榜
- [[摘要-opus55代码做视频]] — 火的不是视频生成模型，而是让Claude Code/Codex写HTML/Canvas/Remotion动画逐帧导出MP4
- [[摘要-workbuddy-建筑业四场景]] — 建筑项目部标书/周报/专项方案/竣工资料四大文书场景的WorkBuddy落地方案
- [[摘要-小豆个人agent卡位]] — 字节个人助理应用内部定名「小豆」，腾讯三路推进，个人Agent已成大厂组织能力之战
- [[摘要-mybatisplus-pro-crud自动化]] — MybatisPlus Pro用BaseController+反射自动生成QueryWrapper消灭重复代码
- [[摘要-workbuddy-微信小程序教程]] — WorkBuddy小程序生成/预览/发布链路四步流程与两个关键坑
- [[摘要-agent-意图路由设计]] — 生产级意图路由分层：规则/向量/决策模型/大模型/问用户，配合handoff与回退上限
- [[摘要-anthropic-人人都得学会当pm]] — Anthropic对谈：AI没取消PM而是换掉最贵部分（判断、推进、收拢）
- [[摘要-deepseek-16000张卡]] — 买16000张昇腾卡是"多掏钱换确定拿卡的时间"，开源六组件把算子适配变成换编译器
- [[摘要-workbuddy-vs-豆包工作-10维对比]] — 十维实测WorkBuddy vs豆包工作，选型看资料、团队、用量三问
- [[摘要-qtscrcpy多机群控]] — 32.1k Star安卓投屏工具，免Root，独有群控与按键映射
- [[摘要-spring-ai-alibaba停更分析]] — Release停了commit没停是"换心脏"养护模式；Java AI分三层台阶选型
- [[摘要-chatgpt-dot实测]] — ChatGPT Dot实测：云端9核Debian通宵交付，硬伤是国内生态孤岛
- [[摘要-腾讯企鹅微单接单平台]] — 腾讯微信内AI接单平台，定金+验收信任中介撮合需求方与OPC手艺人
- [[摘要-哑铃图门店bi可视化]] — 哑铃图用于门店BI两期数据对比的适用场景与局限
- [[摘要-workbuddy建站工作流]] — 一句话需求经专家团四阶段SOP 35分钟交付可运营外贸站
- [[摘要-豆包千问元宝转向personal-agent]] — 豆包/千问/元宝三家集体转向Personal Agent的三种切入方式
- [[摘要-腾讯四款muse产品盘点]] — 腾讯至少4团队做腾讯版Muse（小微/LightVela/HandyBot/元宝）+ Agent战场三段论
- [[摘要-tencent-handybot官方回应]] — 官方否认TX Handy Bot传闻，"Personal AI Agent"一词被重新占据
- [[摘要-ai创业劝退指南]] — AI外包/培训创业真实成单率不足10%的劝退实录与三条出路
- [[摘要-claude-code-mods机制]] — Claude Code v2.1.287推出Mods进程内事件中间件，与DeepSeek Harness同向但API不兼容
- [[摘要-ai时代私域用户认知系统]] — AI读懂用户需求，倒逼私域从"反复触达"重构为企业用户认知系统
- [[摘要-ai时代事务型csm]] — 事务型工作交给AI，懂业务的CSM反而更值钱（CS=CO+CX四层模型）
- [[摘要-分布式session实现难点]] — Nginx轮询致Session不共享频繁掉线，四种方案对比+Spring Session/Redis落地
- [[摘要-ollite-rt-旧手机ai服务器]] — 开源OlliteRT把闲置安卓手机变成OpenAI兼容的24小时本地推理服务器
- [[摘要-agent提示词9技巧]] — 不换模型不换Harness提升Agent输出质量的9个官方提示词技巧
- [[摘要-workbuddy-汽车业四场景]] — 4S店销售/售后/二手车/店总四类角色的AI办公落地场景
- [[摘要-grok-bot-六助理ai团队]] — Grok Bot六个分工助理搭AI团队，Personal Agent四条判定标准与"第一指令"群规
- [[摘要-deepseek-harness-错题本插件]] — 三条提示词让DeepSeek Harness自组subagent团队零代码造出错题本插件
- [[摘要-lora微调五步教程]] — Qwen2.5-0.5B+LLaMA-Factory五步LoRA微调并接入Dify，全程不到6元
- [[摘要-deepseek-harness-桌面版万字拆解]] — 从任务入口/定制三层/三阶段评审/竞品对比拆解Harness桌面版
- [[摘要-github定律-openxxx复刻]] — "xxx刷屏次日Openxxx上热榜"的GitHub定律，差距在判断力、品味与渠道运营
- [[摘要-claude-code-mod-雨姐面板]] — 六步实测Claude Code Mod搭自定义面板：三文件结构、三种钩子、marketplace分发
- [[摘要-agent任务取消机制]] — Agent取消四位一体方案：信号传递+Loop主动检查+杀进程组+补齐tool_result
- [[摘要-20个9月github热门开源项目]] — 2026年9月GitHub增星榜20个项目盘点，头部几乎全是Agent生态配套
- [[摘要-机器视觉验收99量产95]] — 验收99%、量产95%纠纷四窟窿：分母口径/过杀成本/复现性漂移/合同字段
- [[摘要-向量库伪命题与知识图谱本体论]] — 向量库语义检索脆弱，图谱+RAG三层防御解医疗幻觉，本体论是灵魂
- [[摘要-nanowork-personal-agent省200刀]] — 国内平替纳米Work以"敏感操作等确认+截图留底"省下200多刀并查出密钥泄露
- [[摘要-产品指标从业务倒推]] — 指标从业务结果倒推：四要素定口径、三层指标树（结果/流程/行为状态）
- [[摘要-deepseek拟人形象大战]] — 鲸鱼娘社区共识vs个人作品，两种社区文化撞车的结构性冲突复盘
- [[摘要-ogilvy-25条大师心法]] — 奥格威25条广告与经营心法：不能提升销售则无创意，品牌形象年复一年持续呈现
- [[摘要-workbuddy-宠物店四场景]] — 宠物店到期提醒、寄养日报、科普获客、档案小系统四场景提示词
- [[摘要-retention-is-distribution]] — Tibo访谈：agent分发看留存与使用质量，质量本身即分发，脚手架随模型升级贬值
- [[摘要-cline-free-models]] — ClineFreePool把Cline轮换免费模型经多账号池反代接入任意Agent
- [[摘要-java-cpu-troubleshooting]] — CPU打满不重启，进程→线程→堆栈→代码行五步用top/jstack定位根因

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[华为]] — 中国科技公司，国产AI芯片（昇腾系列）与超节点组网的供应方
- [[卢诗翰]] — 微信公众号「诗翰」作者，长期观察网文、二次元与开源社区文化冲突
- [[纳米Work]] — 360推出的超级个人云端助理，7×24云电脑+100多款大模型
- [[企鹅微单]] — 腾讯微信内AI创作接单平台，撮合需求方与OPC手艺人
- [[昇腾]] — 华为国产AI加速芯片系列，中国大模型公司受限下的主力国产算力
- [[小豆]] — 字节即将推出的独立个人助理应用内部定名，李福祥主导、Spell供端侧能力
- [[叶小钗]] — 人人都是产品经理平台作者，AI客服、RAG与生产级智能体落地经验
- [[中芯国际]] — 中国大陆先进制程AI芯片唯一量产产线拥有者，供应链产能瓶颈
- [[a16z]] — 美国顶级风投Andreessen Horowitz，通过播客输出AI产业趋势一线判断
- [[Agnes]] — 提供图像生成与图生视频的AI平台，免费档可经MCP接入Agent工具
- [[AI产品经理老猫]] — 人人都是产品经理原创作者，主张指标从业务结果倒推而非先找漂亮数字
- [[Archify]] — 开源Agent Skill，把系统描述或代码仓库画成交互式架构/流程/调用图表
- [[ClawGod]] — 开源（GPL-3.0）Claude Code本地补丁工具，一行命令解锁全部权限
- [[Cline]] — 编程Agent，提供轮换免费模型额度，多账号池反代可接入任意Agent
- [[DavidOgilvy]] — 大卫·奥格威，奥美广告创始人，品牌形象理论奠基人，"广告教皇"
- [[DiogoAlmeida]] — TypeSafeAI创始人，前OpenAI研究员，RLHF与ChatGPT早期贡献者
- [[Dots]] — OpenAI DevDay 2026发布的常驻自主智能体，GPT-6 Astra驱动的云电脑
- [[ElenaVerna]] — 增长领域知名负责人（SurveyMonkey/Miro/Reforge），HI-IC概念提出者
- [[Gainsight]] — 客户成功领域代表性SaaS厂商，按客户价值与复杂度设计触点的方法论
- [[Gemini4Argon]] — Google DeepMind 2026-09年度旗舰大模型，定位从聊天模型转向"工作模型"
- [[GLM-5.3]] — 智谱AI旗舰大模型，首个通过NIST CAISI独立评估的开源前沿模型
- [[GuavaRetrying]] — 按异常与返回值双重条件重试的Java框架，Guava第三方扩展
- [[HandyBot]] — 腾讯"Your Personal AI Agent"微信服务号，官方否认独立App传闻
- [[Instinct]] — Noah Shinn创立的个人Agent公司，无界面形态（专属电话/邮箱配Agent）
- [[Instinct决策模型]] — ZooWork推出的客服场景系列决策模型，校准输出替代作文式JSON
- [[LightVela]] — 腾讯云轻量云团队云端Agent托管平台，背后跑开源智能体Hermes Agent
- [[Manus]] — 定位General Agent的AI产品，2.0用新Harness+Cascade把通用做成体验
- [[MybatisPlusPro]] — MyBatis-Plus增强工具，BaseController+反射自动生成CRUD消灭重复代码
- [[NoahShinn]] — 个人Agent公司Instinct创始人兼CEO，将公司带到100亿美元估值
- [[OlliteRT]] — 把闲置安卓手机变成OpenAI兼容本地推理服务器的开源项目（Apache-2.0）
- [[QtScrcpy]] — 免费开源安卓投屏控制工具（32.1k Star），免Root、独有群控与按键映射
- [[RichardSutton]] — 强化学习奠基者，2019年写下《The Bitter Lesson》
- [[Scrcpy]] — 开源安卓屏幕投射与控制项目，QtScrcpy等衍生工具的上游基础
- [[SkillSpector]] — NVIDIA开源Agent Skill安全扫描工具，查提示注入/数据外传/危险代码
- [[Spell]] — 字节豆包内部个人助理探索产品代号，被普遍视为"字节版Muse"
- [[SpringSession]] — 把HttpSession透明切换到Redis等外部介质的分布式Session框架
- [[TileLang]] — 面向GPU/NPU算子开发的DSL，DeepSeek开源工具链的语言层
- [[UnityMCP]] — 跑在Unity Editor里的MCP插件，AI从空文件夹操控Unity工程
- [[ZooWork]] — 企业AI平台公司（团队来自谷歌/阿里/字节），推出开源客服决策模型Instinct

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[半人马模型]] — 业余棋手+普通商用电脑胜顶级棋手+超算，人机协作中判断力高于纯算力
- [[本体论]] — 规定实体类型与关系的建模规则，让知识图谱具备行业KnowHow的灵魂层
- [[常驻智能体]] — 拥有独立云端计算环境、7×24小时主动运行的Always-on Agent
- [[超级个体]] — 熟练指挥Agent编队完成整段工作流的个人，团队协作协议的基本单元
- [[大创意]] — 奥格威核心概念：没有大创意，永远不会赢得名声和财富
- [[代码做视频]] — 让Agent编写HTML/WebGL/Remotion动画逐帧导出MP4的视频制作方式
- [[多级缓存]] — 本地缓存→Redis→MySQL由近到远逐级兜底的缓存设计+MQ双写一致性
- [[多账号池轮询]] — 多账号组成资源池轮询切换，规避单账号429限流
- [[二级监控]] — 用另一套算力持续盯着主Agent是否风险过高或被prompt injection
- [[复购留存运营]] — 线下小店以绑定客户与档案为核心的留存复购经营方法
- [[公开构建]] — 写第一行代码前就开启推广，在垂直阵地分享过程而非推销产品
- [[机器视觉验收指标口径]] — 把"准确率≥99%"展开成可对账、可仲裁一张表的方法论
- [[静态代码检查]] — 不运行程序分析源码发现规范问题与潜在bug的自动化手段
- [[留存即分发]] — 分发由agent决定而agent看留存，质量本身就成了分发
- [[模型安全护栏]] — 限制强能力模型被滥用的安全机制及其三层失效路径
- [[模型分化]] — 按任务复杂度/频率/速度/成本切分模型档位，而非一个最强通用模型打天下
- [[默认委托权]] — 用户把事交给某Agent从偶尔尝试变成默认习惯，Personal Agent赛道胜负手
- [[品牌形象理论]] — 奥格威奠基：产品如人有个性，品牌形象必须年复一年持续呈现
- [[瓶颈理论]] — 整体产能由最弱核心工序决定，只有打通瓶颈才能提升整体产出
- [[私域]] — AI时代重新定义为企业"用户认知系统"，而非反复触达的流量渠道
- [[通用Agent]] — 不聚焦单一场景，自主判断调用工具承担跨任务链条入口与调度
- [[围墙花园]] — 超级平台用规则与风控封闭生态，Agent最难的是"别人让不让你办"
- [[哑铃图]] — 两点连线表示差异的可视化图表，适合两期数据对比，超10组类别失色
- [[言语化采样]] — 提示词强制模型输出多个候选答案及各自概率，对抗典型性偏差
- [[意图路由]] — 用户一句话进来先判断交给哪条处理路径（子Agent/工作流/模型档位）
- [[长程工程智能体]] — 依托超大单次输出能力，在一次会话内完成长链条工程任务
- [[指标树]] — 结果/流程/行为状态三层指标结构，为每个数字规定用途而非堆看板
- [[Agent边际成本]] — 每次调用燃烧Token，用户越活跃亏损越汹涌的反向互联网公式
- [[Agent任务取消]] — 信号传递+Loop主动检查+杀进程组+补齐结果四位一体的取消方案
- [[Agent原生软件]] — 人能做的事agent也应该能做的软件取向，内建primitives基础设施
- [[Agent主动性]] — agent主动发现机会、规避风险、把事做掉的能力，有红线的护城河
- [[AgentSkill安全扫描]] — 安装第三方Skill前静态检查提示注入/数据外传/危险代码的防护流程
- [[AI建站工作流]] — 一句话模糊需求变可运营网站的四阶段SOP（澄清建团/路由调度/连接确认/落地收尾）
- [[AI拟人形象]] — 社区为AI模型创作的二次元人格化形象及其背后的社区文化冲突
- [[ASO]] — 应用商店优化，通过标题、关键字与评论获取自然搜索流量的获客方式
- [[Benchmaxxing]] — 模型针对benchmark优化导致跑分与真实能力落差的"刷榜"现象
- [[BitterLesson]] — Sutton 2019随笔：最终取胜的往往是算力与学习方法而非人类知识
- [[CDSS]] — 大模型之前基于规则推理的临床决策支持系统，知识图谱的经典形态
- [[CSM]] — 客户成功经理，核心公式CS=CO+CX，对客户留存与增长负责
- [[Cynefin框架]] — 把场景划分为清晰/繁杂/复杂/混沌域的感知与应对问题决策体系
- [[GitHub定律]] — xxx刷屏次日Openxxx上热榜，商业产品与开源复刻间隔已缩到天
- [[HI-IC]] — 高影响力个人贡献者：独立发现问题、决策并跨职能执行到底
- [[Java高CPU排障]] — 进程→线程→堆栈→代码行五步排查链路，保留现场优先、不急于重启
- [[JavaAI三层台阶]] — 接入层/编排层/运行时层的Java AI框架三层选型模型
- [[Mods]] — Claude Code v2.1.287引入的进程内事件扩展机制，TS/JS函数挂生命周期钩子
- [[WindowsShell引号陷阱]] — cmd.exe把单引号当字面字符，Bash习惯导致Windows CLI参数失败

## 补充（2026-10-08）
- [[摘要-openmuse-agent工位与浏览器接管]] — OpenMuse 单 Agent 执行环境与浏览器接管设计的摘要。
- [[OpenMuse]] — CopilotKit 开源的个人 Agent"工位"，可接管实时浏览器会话。

## 同步（2026-10-08 lint 修复）
### Sources
- [[摘要-豆包工作浏览器操作录成Skill]] — 沉默王二介绍豆包工作的「浏览器录制与回放」Skill：用户先在豆包工作浏览器里正常操作一次，AI 同步解析调试协议获取 DOM 与语义上下文，再把操作流程固化为...
- [[摘要-粉色大象提示词剪枝优化]] — 本文揭示一个反常识现象：你越警告 AI 不要做什么，它越会在输出里做什么，这不是模型智商问题，而是提示词中的负向禁止在自注意力机制里植入了错误答案（心理学"粉色...
- [[摘要-阶跃step5会员福利]] — 怪哥分享阶跃星辰 Step Plan 订阅会员福利：登录账号送 15 天、完成首次模型调用再送 15 天、每邀请一位好友加 15 天、最多 3 位好友共 45 ...
- [[摘要-两年实战生产级AI客服]] — 叶小钗整理空气小猪与一个电商陪跑项目的两年 AI 客服实践，核心观点是：生产级 AI 客服最难的不是模型，而是知识整理、意图识别、检索兜底、场景 SOP 放权、...
- [[摘要-你越让AI不要做什么它越做什么]] — 陈与小金指出：越警告 AI「不要做什么」，它反而越容易做错，这不是模型智商问题，而是负向禁止在自注意力机制里植入了错误答案。文章以粉色大象实验说明，模型自回归生...
- [[摘要-手写企业级微服务开放平台]] — 冰河介绍 open-system 项目：一个基于 Spring Boot + Dubbo + Nacos + MyBatis Plus 的企业级微服务开放平台，...
- [[摘要-为什么越来越多人用jev]] — 苏三拆解 Jev 三大原语 Choice（候选项 + 完整概率分布）、Score（2-10 级有序量表加权位置）、Noul（0 到 1 的是/否概率），并解释其...
- [[摘要-长对话先收口-工作记忆vs长期记忆]] — 本文用认知心理学的「工作记忆 vs 长期记忆」框架解释 AI 长对话越聊越乱的现象：大模型本身 LLM无状态，唯一能"想起来"的只有当前窗口里几万 token ...
- [[摘要-agent平台两种哲学]] — 文章以 WeKnora 与 Molio 对比，提出 Agent 平台存在两种哲学：一种是组织治理型 AI 平台，平台定义能力、统一权限、审计、知识、Agent ...
- [[摘要-fde这么火pm要不要跟]] — 作者以泼冷水视角审视 FDE（前线部署工程师）热潮：数据真实——2025 年底岗位约 922 个、一年涨五倍，2026 年 9 月美国 462 家公司招 982...
- [[摘要-jev工程实践把agent判断题拆出来]] — daryl（腾讯技术工程）的工程实践长文，核心论断是 Agent 里很多模型调用不是为了生成答案，而是替代码做一次判断——Jev 把"生成"变"判断"，输出从文...
- [[摘要-jev路线靠谱吗]] — David Lee（公众号"David的AI全景图"）批判性梳理 Jev 的"判断模型"路线：Jev 由前 OpenAI 研究员、RLHF 早期贡献者 Diog...
- [[摘要-jev判断模型靠谱吗]] — David Lee 梳理 Jev 的「判断模型」路线：它由前 OpenAI 研究员 DiogoAlmeida 创办的 TypeSafeAI 发布，不生成文本，只...
- [[摘要-jev试用心得]] — 产品老高从使用体验角度写 Jev 试用心得：它不生成文字，而是对给定状态和选项返回概率或判断，作者把它接入自建知识图谱系统的决策模块，替代了原先写死的缺货处理规...
- [[摘要-jev是什么]] — Jev 是一个专门做"判断"的模型（System 1 模型），由曾在 OpenAI 任职的研究员开发，与传统大模型 GPT/Claude 的根本区别在于它不组织...
- [[摘要-perplexity-200亿美元平台拆解]] — 葱葱从产品经理视角拆解 Perplexity：它不是普通搜索引擎，而是把「搜索-综合-引用-追问」压缩成一次交互的答案引擎，目前月活破亿、估值 200 亿美元、...
#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[小飞哥笔记]] — 人人都是产品经理平台的作者，微信公众号「小飞哥笔记」，专注于 AI Native 组织设计与 AI 协作协议等 AI 产品、组织话题。
- [[ChenYuXiaojin]] — ChenYuXiaojin（陈与小金）是「人人都是产品经理」平台作者，提出剪枝优化、闭集白名单与物理级静默三条提示词法则，并配套整仓粉色大象体检 Prompt。
- [[COMET]] — COMET 是 Perplexity 自研的 AI 浏览器，被视为公司从「搜索目的地」升级为「智能体平台」的关键赌注。它支持 Computer 智能体模式，可跨...
- [[Daryl]] — Daryl 是高级前端开发，也是「腾讯技术工程」公众号文章作者，负责撰写一万字 Jev 工程实践长文，提出把 Agent 里的「判断题」从生成式大模型中拆出来的...
- [[LangMem]] — LangMem 是 LangChain 官方推出的长期记忆 SDK，为 AI Agent 提供跨会话记忆能力，本质是"自动收口 + 按需检索"。
- [[Mem0]] — Mem0 是一个面向生产级 AI Agent 的可扩展长期记忆层（Long-term Memory Layer），本质是"自动收口 + 按需检索"，给 Agen...
- [[OpenSystem]] — OpenSystem（open-system）是 冰河 主导手写的企业级微服务开放平台，作为统一服务接入层为多个业务系统提供标准化 RESTful API，解决...
- [[Palantir]] — Palantir 是 FDE（前线部署工程师）岗位的老祖宗公司，其工程师很早就直接扎进客户组织，拿公司的平台去解决具体业务问题。
- [[Step5Preview]] — Step 5 Preview 是 阶跃星辰 于 2026-09-20 发布的旗舰大模型，面向 AI Coding、软件工程与 Agent 重度场景，600B 总...
- [[SuSan]] — 苏三，技术博主，撰写《苏三说技术》公众号文章。擅长Java生态、AI Agent开发以及技术评测。多篇文章通过 Codex/ Claude Code 等 AI ...
- [[SystemOneModels]] — System One Models 是 TypeSafe AI 提出的新品类，取自卡尼曼《思考，快与慢》中那种不用过脑子、凭直觉瞬间给出的判断。Jev 是该品类...
- [[Zep]] — Zep 是一个基于时间知识图谱（Temporal Knowledge Graph）架构的 Agent 记忆系统，为 AI Agent 提供跨会话的长期记忆能力。
#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[答案引擎]] — 答案引擎是新一代 AI 搜索的产品形态：不再返回链接列表或流式散文，而是把「搜索-综合-引用-追问」压缩进一次交互，每个论断都带可点击验证的来源编号。
- [[粉色大象]] — 粉色大象是提示词工程中的隐喻，指那些你越警告 AI “不要出现”，模型越容易被诱导出现的错误答案。心理学经典实验：“不要想一头粉色大象”，听者脑海里反而会浮现粉...
- [[粉色大象陷阱]] — 粉色大象陷阱 指提示词中的负向禁止（"不要 X"）在自注意力机制里植入错误答案，导致 AI 越被警告不要做什么越做什么的现象。名字源于心理学"粉色大象实验"——...
- [[工作记忆]] — 工作记忆（Working Memory）来自认知心理学，指大脑的"临时草稿纸"——容量有限，只能同时放下少量信息。经典"7±2"理论认为人一次可处理约 7 个组...
- [[上下文保留决策]] — 上下文保留决策是用 Jev 对 Agent 历史中的工具调用做**"保留价值判断"、而非"改写总结"**的上下文压缩模式，源自 GitHub 项目 fast-j...
- [[上下文腐化]] — Context Rot（上下文腐化/退化）指长上下文中注意力被稀释、早期约束最先失效、无关内容占比升高、有用信息越来越难被"看见"的系统现象。它是长对话里"越聊...
- [[收口]] — 收口是长对话管理的一个操作：在任务告一段落时，把当前对话中有价值的信息提炼成"未来用得上的骨架"，写入长期记忆，下一局开新对话时只读回"对的"那部分，而不是整段...
- [[物理级静默]] — 物理级静默是文档治理手法：对已废弃的工具、路径、规则或背景，从文档里**彻底删除、一个字不留**，当作它从未存在过，而不是保留长篇记叙说明“它为何被弃用”。
- [[信任工程]] — 信任工程是 AI 产品通过引用、可点击来源、流式过程可见与语义颜色标记，让用户相信答案有据可查的工程化设计。在 AI 文本与人写文本模糊的世界里，信任不是靠口号...
- [[影子系统]] — 影子系统 是放权前的一种验证机制：让人工照常处理、AI 在背后同步跑一遍并留下日志，用于验证 AI 能力；真实写操作必须隔离，不能人工提交一次售后 AI 又提交...
- [[知识飞轮]] — 知识飞轮是 AI 客服或知识库系统里由「未解决问题」驱动持续补强知识与场景的闭环机制。系统记录答不上来的问题，人工审核后补知识、补规则或补工具，再把新知识投入生...
- [[指代消解]] — 指代消解 是结合历史对话把"它""这个""那个"等指代词还原成具体对象的 NLP 技术，在意图识别之前执行，以免后续检索因主语缺失而失败。
- [[中间迷失]] — Lost-in-the-Middle（中间迷失）指模型对长文本**中间位置**的注意力显著弱于首尾，是 Liu et al. 2023 提出的经典结论。开头定下...
- [[Agent快慢分工]] — Agent 快慢分工是正在成为共识的 Agent 架构模式：**昂贵的大模型负责规划、推理、生成这类"慢思考"，高频、原子化的分类、选择、评分这类"快判断"交给...
- [[AI客服七层能力]] — AI客服七层能力 是作者两年生产级 AI 客服实践（自有产品 空气小猪 + 电商陪跑项目）总结出的一套完整框架，描述一套生产级 AI 客服大致需要的七层能力。
- [[AI协作协议]] — AI 协作协议是 AI Native 时代让「一群人和一群 Agent」协同工作的组织协议框架，主张「AI Native 的终局不是工具，而是组织协议」。它把协...
- [[BrowserAgent]] — 浏览器 Agent（BrowserAgent）是让 AI Agent 以类人方式操作网页的工具类别：能打开页面、点击、输入、截图、读取 DOM、填写表单并完成任...
- [[RPA]] — RPA（Robotic Process Automation，机器人流程自动化）是通过录制鼠标坐标、键盘输入与界面规则，把重复性业务流程固化为自动脚本的技术路线...
- [[SystemOneModel]] — System One Model 指只做**快速判断、不生成文本**的模型类别，对标诺贝尔经济学奖得主丹尼尔·卡尼曼《思考，快与慢》中的两种思考系统：
### Syntheses
- [[synthesis-spring-ai-rag-vs-agent]] — RAG 是 Spring AI **最常见、最易上手**的落地场景，但并非"唯一"或"最前沿"的应用方向。当前 Spring AI 生态的应用分布大致是：

## 同步（2026-10-08 lint 修复 - 补建页注册 77）
#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (31)
- [[菜根老谭]] — 「菜根老谭」是 AI 领域内容作者，自称普通 IT 老兵，在「人人都是产品经理」等平台发文，讨论 AI 时代的就业、个人成长与杠杆效应。
- [[苍何]] — 苍何是《WorkBuddy + 腾讯乐享，原来知识库还能这么用》一文的作者，分享了用 [[WorkBuddy]] 与 [[腾讯乐享]] 搭建团队知识库的实践（WeSight 项目）...
- [[产品笔记]] — 「产品笔记」是来源文章的作者：《阿里 Qovest 金融投研 Agent》一文由其撰写。
- [[点金智能工作台]] — 点金智能工作台是阿里云推出的金融投研类 AI 工作台，在金融投研 Agent 赛道中被列为 [[Qovest]] 的竞品之一（见 [[摘要-阿里qovest金融投研agent]] ...
- [[钉钉]] — 钉钉是阿里巴巴推出的企业协同办公平台。在本知识库的企业 AI 落地案例中，它被用作知识库机器人的入口。
- [[豆宝宝]] — 豆宝宝是 [[AI桌面宠物]] 场景中的虚拟形象案例，作为常驻桌面的桌宠角色使用（见 [[摘要-AI桌面宠物提升幸福感]]）。
- [[逛逛GitHub]] — 「逛逛GitHub」是技术内容作者，撰文介绍 1Panel 开放 AI 网关独立部署能力（10 人及以下团队免费使用）。
- [[鲸选AI]] — 「鲸选AI」是来源文章的作者：《从 Demo 到 3D 游戏，GPT-6 加 Tripo 把清明上河图"整活"了！》一文由其撰写，介绍用 GPT-6 调度 Tripo 生成 3D ...
- [[卡尼曼]] — 丹尼尔·卡尼曼（Daniel Kahneman）是诺贝尔经济学奖得主、心理学家，《思考，快与慢》的作者。他与合作者提出的 System 1（快思考）/ System 2（慢思考）框...
- [[敏尔说]] — 「敏尔说」是《穿透查询怎样升级为穿透管控？》一文的作者（自媒体/公众号名称），文章以敏尔集团采购案例切入，讨论集团穿透式管理从查询升级为管控的路径。
- [[摸鱼小李]] — 摸鱼小李是 AI 模型实测内容的作者，《Seed 2.1 pro 升级实测》一文的作者，对 [[Seed-2.1-pro]] 与 [[Doubao-Seed-2.1-Pro-091...
- [[上汽荣威]] — 上汽荣威是上汽集团旗下的汽车品牌。在本知识库中，其车型是豆包座舱助手的首款搭载车型。
- [[王在行]] — 王在行是一名手术医生，也是「人人都是产品经理」等平台的产品类文章作者，其《产品经理的体面》一文提出「产品经理三道门」。
- [[赵晗]] — 赵晗是微信公众号「AI奇妙夜」作者，《让AI真正赋能企业（初探）》一文的作者，提出以 MCP 开放通用能力的企业 [[Agent中枢]] 架构（见 [[摘要-让AI真正赋能企业初探...
- [[Agent Rosetta]] — Agent Rosetta 是 formulahendry 领导的 Universal Agent Host 项目（AHP × ACP），据来源文章介绍，获第一届 CoreAI C...
- [[AIOverviews]] — AIOverviews 即 Google 搜索中的 AI 概览（AI Overviews）功能，直接在搜索结果中给出 AI 生成的答案；在 Perplexity 相关拆解中被列为「...
- [[AlphaFold3]] — AlphaFold3 是 Google DeepMind 开发的蛋白质结构预测模型，可预测蛋白质等生物分子的结构及其复合物。在本知识库中，它属于 Anthropic 用 kerne...
- [[Astra]] — Astra 是 [[GPT-6]] 的旗舰版本代号，在本知识库多篇 GPT-6 相关资料中作为核心模型被讨论（[[摘要-OpenAI总裁Brockman最新采访]] 中称其为「GP...
- [[ChatGPTSearch]] — ChatGPT Search 是 OpenAI 在 ChatGPT 中提供的 AI 搜索功能，返回带引用的实时联网答案；在本知识库中被列为 Perplexity 的搜索竞品。
- [[DiskANN]] — DiskANN 是一种面向大规模向量数据的磁盘级近似最近邻（ANN）检索算法/索引，主打内存受限场景下在磁盘上保持高效检索。在本知识库中，它作为磁盘级检索的对照出现在 [[进程内向...
- [[FlashPairformer]] — FlashPairformer 是 [[Claude]] 在优化生物研究模型过程中开发的自定义 kernel，专门加速 triangle attention 与 triangle ...
- [[formulahendry]] — formulahendry（韩老师）是开发者与技术作者，发布 VS Code 的 WeChat AHP 扩展，让微信与 VS Code 的 Agent session 双向实时同步...
- [[HuggingFace]] — Hugging Face（常写作 HuggingFace）是开源 AI 模型与数据集的社区平台。在本知识库中，它以「Hugging Face 事件」当事方的身份出现——该事件被 [...
- [[IlyaSutskever]] — Ilya Sutskever（伊利亚·苏茨克弗）是 OpenAI 联合创始人、首任首席科学家，深度学习研究者，早期 GPT 系列方向的重要推动者。
- [[K2.7]] — K2.7 是 [[Kimi]] 系列的大模型版本之一，据 [[Kimi]] 与 [[KimiCode]] 记载，其产品定位是高速模型（见 [[摘要-kimi-code桌面版体验]]...
- [[K3]] — K3 是月之暗面 [[Kimi]] 系列的大模型版本。据 [[Kimi]] 记载，K3 于 2026-07 发布，在 Artificial Analysis 综合智能指数上开源第一...
- [[Lively Wallpaper]] — Lively Wallpaper 是一款开源的 Windows 动态壁纸工具，可将视频、动图设置为桌面壁纸，是 [[AI桌面宠物]] 与 [[桌面视频壁纸]] 实现动态桌面的支持工...
- [[NVIDIA]] — NVIDIA（英伟达）是 GPU 与加速计算芯片公司，其 GPU 是大模型训练与推理的主要算力载体——生物模型优化资料中即以单张 NVIDIA GPU 节点作为推理单位（见 [[摘...
- [[Sonar]] — Sonar 是 [[Perplexity]] 的模型系列，在相关拆解中被描述为「Perplexity 自研模型」，为 Perplexity 的答案引擎（搜索—综合—引用—追问）提供...
- [[WeChatACP]] — WeChatACP 是 formulahendry 发布的微信连 Agent 扩展，让微信连上 Claude、Codex、Copilot、Qwen、Gemini、OpenCode ...
- [[WeSight]] — WeSight 是来源文章作者苍何使用的项目：在该项目中配合 WorkBuddy 与腾讯乐享搭建团队知识库，乐享 Agent 为其自主建库并按产品与业务、技术与工程、设计与规范、运...
#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (46)
- [[产品经理]] — 产品经理（PM）是负责定义产品问题与成功标准、协调资源推动产品落地的职业角色。在本知识库中，它主要作为 FDE 职业转型讨论的对比对象（产出 PRD、对市场成功负责、通常不亲手构建...
- [[非结构化数据]] — 非结构化数据指文档、图片、音视频等不具备固定表结构的数据。相关资料认为，AI 智能体普及后，企业核心资产不再是算力，而是可沉淀、可检索、可复用的非结构化数据（见 [[摘要-ADri...
- [[非自回归]] — 非自回归（Non-Autoregressive）指不逐 token 依次生成、而是单次并行输出结果的推理方式，跳过自回归解码。来源文章指出，Jev 的速度优势即来自非自回归单次并行...
- [[费用分配]] — 费用分配是成本核算中把制造费用等间接费用按一定标准分配计入各成本对象的环节，要求分配规则可解释、可审计。
- [[分镜脚本]] — 分镜脚本是把视频拆解为逐镜头的画面、动作、运镜与时长描述的脚本，是 [[视频模版]] 组织镜头提示语的方式，也是 AI 视频从创意走向成片的中间产物（见 [[摘要-awesome-...
- [[风险管理]] — 风险管理指识别、评估与控制风险的环节。在 TradingAgents 多智能体金融研究框架中，它承担审核机制的角色：对多空辩论形成的研究结论进行风控把关。
- [[工单分类]] — 工单分类是把客户工单自动归类并路由到对应处理队列的任务，是客服系统的典型环节。在 [[快慢分工]] 架构中，这类高频、原子化的「快判断」被作为 [[Jev]] 这类轻量决策模型的典...
- [[规则版本化]] — 规则版本化指管控规则保留历史版本，每次规则命中都能带出当时的规则版本与判断时点，使异常处置在事后可解释、可审计——合同容差、审批权限等规则会变，只保留当前版本将解释不清当时为什么允...
- [[角色一致性]] — 角色一致性指 AI 视频生成中，让同一角色在不同镜头、不同提示语下保持外观与特征不漂移的能力，是 [[视频模版]] 与 [[AI视频提示语]] 工程关注的关键技术（见 [[摘要-a...
- [[决策引擎]] — 决策引擎指根据输入状态直接产出可执行结论的系统。在本知识库中，Jev 被类比为决策引擎——传统 LLM 像秘书只给材料由人决策，决策引擎直接给结论，可由系统自动执行（如知识图谱按概...
- [[控制事实]] — 控制事实是穿透管控数据模型中与「业务事实」并列的一类数据，包含事件、规则、异常、任务、责任人与证据。业务事实回答「发生了什么」，控制事实记录「能不能继续、谁来处理」（见 [[穿透式...
- [[零幻觉]] — 零幻觉指模型输出不编造不存在的选项：判断结果始终落在给定候选项之内（类型安全），但这不保证判断正确，仍可能选错。
- [[浏览器自动化]] — 浏览器自动化指由程序驱动浏览器完成点击、输入、采集等操作的技术。豆包工作的浏览器录制回放 Skill 按操作意图语义录制（页面布局变化仍可定位元素），区别于按像素坐标录制的传统 R...
- [[幂等性设计]] — 幂等性设计指在接口与消息层面保证同一请求重复执行结果一致的设计实践，核心手段是为请求分配唯一标识（如 transId）并在消费端去重。[[OpenSystem]] 把它作为核心设计...
- [[确定性]] — 确定性指系统输出可预期、可复现：同样的输入给出稳定的结论。在本知识库中，它是企业级场景对决策模型的核心诉求——来源文章的判断是「企业需要的是确定性而非多样性」。
- [[生产订单]] — 生产订单是成本核算中作为成本对象的生产任务单据，用于归集该批次生产发生的材料、人工与制造费用（见 [[成本核算]] 与 [[摘要-成本核算系统设计全流程]]）。
- [[时机]] — 时机指产品推出的时间窗口与需求成熟相契合，是产品成功的重要因素。来源文章认为，判断模型 Jev 恰好出现在业界普遍厌倦 Agent 系统中间步骤浪费的时间点，因此走红很快。
- [[数据迁移]] — 数据迁移指把数据从一个存储位置搬迁到另一个位置（如表与表、库与库之间）的操作过程。在本知识库中主要指用 `INSERT INTO SELECT` 等方式在数据库表之间搬迁历史数据的...
- [[伪能力]] — 伪能力（Pseudo Competence）指因长期守不住底线而形成的惯性能力：做多了成为习惯，看起来什么都会，实为惯性堆积；在真创业或操盘大项目时会原形毕露，基本以失败告终。
- [[问责制]] — 问责制指「AI 完成任务、但责任仍由人承担」的治理要求。在 [[AI杠杆效应]] 与 [[AGI]] 的相关讨论中，它被表述为 AI 时代人类应保留的价值：AI 放大产出，最终为结...
- [[校准误差]] — 校准误差（如 ECE）衡量模型输出的概率与实际准确率之间的偏差，是判断模型置信度是否可信的指标。来源文章给出的数据：Jev 的校准误差约 0.07，约为基线模型的一半。
- [[业务事项ID]] — 业务事项ID 是穿透管控在单据链之上建立的可持续跟踪对象：从合同建立开始生成，后续订单、收货、发票、付款、凭证与变更都挂在同一事项下，避免相邻单据号一对多、跨期、变更导致的串链断裂...
- [[异常堆栈]] — 异常堆栈是异常抛出时 JVM 记录的方法调用序列，用于定位错误发生的位置，是排查问题的核心线索。JVM 的 Fast Throw 优化会省略重复抛出异常的堆栈，导致日志中丢失排查线...
- [[异常分级]] — 异常分级把管控中的异常按风险分为低、中、高三级，分别对应只提示、加签说明、真正阻断三种处置动作；每一级还要设计谁有权放行、放行理由，避免所有异常都拦截导致业务绕过系统。
- [[引用错误率]] — 引用错误率指 AI 答案中引用来源与实际内容不符的比例。[[摘要-perplexity产品拆解]] 把 37–45% 的引用错误率列为 [[Perplexity]] 最大的裂缝——...
- [[用户控制]] — 用户控制是个人智能体平台的一条哲学原则：由用户自己选择与配置 Agent、组织知识、管理自己的环境，而不是由平台预先定义并约束 Agent；与 [[WeKnora]] 代表的「平台...
- [[余弦相似度]] — 余弦相似度通过两个向量夹角的余弦值衡量方向上的接近程度（取值 -1 到 1），是 [[向量检索]] 中基于 [[Embedding向量化]] 结果计算语义相似度的常用度量。
- [[约当产量]] — 约当产量是成本核算中将期末在产品按完工程度折算为相当于完工产量的计算方法，用于把成本在完工产品与在产品之间进行分配。
- [[知识工程]] — 知识工程指对知识进行采集、组织、沉淀与调用的工程化实践。在 Agent 平台讨论的语境下，它指「Agent 时代知识」的组织方式——把分散资料整理成 Agent 可以长期读取与使用...
- [[知识检索]] — 知识检索指从知识库中召回与用户问题相关内容的过程，是 RAG 链路的核心环节（向量层面的实现见 [[向量检索]]）。在生产级 AI 客服实践中，它是回答质量的前置环节（见 [[摘要...
- [[驻场实施]] — 驻场实施指按合同到客户现场部署交付、按期验收的实施角色，以配置为主。在 FDE 讨论中它是区分真假 FDE 的对照：缺乏可复用平台与需求回流机制的 FDE，会退化为「换了马甲的实施...
- [[Agent平台]] — Agent 平台指承载 Agent 运行、配置与能力组织的平台类产品。来源文章提出 Agent 平台存在两种哲学：WeKnora 代表「组织的 AI 平台」，平台定义能力并约束 A...
- [[AI落地]] — AI 落地指把 AI 能力真正部署进企业业务场景、并产生可衡量价值的过程。在本知识库中，它与 FDE 把平台能力交付到客户「最后一公里」的讨论密切相关。
- [[AI智能体数据持久化]] — AI 智能体数据持久化指把 AI 智能体的工作目录映射到云端存储，使智能体生成的文件、运行数据与技能记忆得以沉淀、复用的场景。它是 [[ADrive]] 等智能网盘主打的核心场景，...
- [[API网关]] — API 网关是系统对外暴露 API 的统一接入层，负责路由转发、鉴权、限流等横切职责，让内部服务只关注业务本身（通用概念详见 [[网关]]）。在 [[OpenSystem]] 这类...
- [[DefenseFactory]] — 防御工厂（Defense Factory）是 [[OpenAI]] 内部提出的安全自动化范式：把「发现漏洞 → 分类 → 修复 → 部署 → 验证」做成全流程自动化流水线，使防御者...
- [[FrontlineDefenders]] — Frontline Defenders（前线防御者计划）是 [[OpenAI]] 宣布的 10 亿美元安全计划，为医院、水务公司、政府关键基础设施等不具备采购能力的组织提供免费或折...
- [[ICMP]] — ICMP（Internet Control Message Protocol，互联网控制报文协议）是 TCP/IP 协议族中用于传递差错与控制消息的协议。ping 通过 ICMP ...
- [[Memory]] — 在 Agent 语境中，Memory（记忆）指智能体「记得什么」——跨轮次、跨会话保存与召回信息的能力，是 [[Molio]] 四要素（Agent / Wiki / Skill /...
- [[RaBitQ]] — RaBitQ 是面向向量检索的量化压缩方法，把向量压缩为低比特表示，以减小索引体积、降低存储与相似度计算开销，同时尽量保持召回精度。
- [[Seed-Evolving]] — Seed-Evolving 是字节跳动发布 Seed 2.1 时同步推出的模型持续迭代机制，主张「一次发布，无限进步」——模型发布后持续更新进化；[[Doubao-Seed-2.1...
- [[SelfAttention]] — SelfAttention（自注意力）是 Transformer 的核心机制，为序列中每个 token 分配注意力权重，使模型捕捉上下文之间的依赖关系。在 [[粉色大象效应]] 的...
- [[TCP-IP]] — TCP/IP 是互联网通信所依据的协议簇：IP 负责寻址与分组转发，TCP 在其上提供面向连接的可靠传输。在本知识库中，它是 ping、TTL、NetBIOS 等网络诊断类概念共同...
- [[ToB]] — ToB（To-Business）指面向企业客户的产品与服务市场，与面向消费者的 ToC 相对。在本知识库中，它是有 ToB 行业经验者转型 FDE 的讨论背景。
- [[triangle attention]] — triangle attention（三角注意力）是 AlphaFold3、OpenFold3、Boltz-2 等蛋白结构模型大量使用的注意力计算模式，也是生物模型 kernel ...
- [[VectorStoreRetriever]] — VectorStoreRetriever 是来源文章中基于向量存储的检索组件：把查询向量送入向量库并返回相似文档。在 LlamaIndex + PostgreSQL 方案中，它与 ...

## 2026-10-09 ingest（11 篇新增）

### Sources
- [[摘要-sql八种性能陷阱写法]] — 8 种坑人的 SQL 写法（深分页、隐式转换、混合排序、EXISTS 等）与重写方案，附 7 秒降到 2 毫秒案例
- [[摘要-openmuse-轻量muse复刻]] — CopilotKit 开源 OpenMuse（MIT、三端同码），拆解检查点、SQL 租约 CAS 与 SSRF 防护
- [[摘要-opencodereview-workbuddy代码体检]] — Open Code Review 验收闭环：WorkBuddy 开发→OCR 检查→修复→复查，Delegation Mode 委托各编程工具
- [[摘要-走心差异化战略]] — 走心力=看见×承担×表达×坚持，功能差异化燃尽后的四条落地切口与自检三关
- [[摘要-dsh-合成大鲸鱼插件]] — DSH 侧边栏小游戏插件，"交作业奖励"把摸鱼动机反转为回看 AI 成果
- [[摘要-agent信任与决策权100条]] — 以 Instinct 为样本推演委托经济学：权限深度/委托钱包份额指标、信任三重结构、终局两三个委托入口
- [[摘要-personal-agent-技术内核与医疗落地]] — 三支柱（分层记忆/MCP/权限分级）+ 医疗试金石，对比 Dots/Gemini Spark/Claude Cowork/DAX Copilot
- [[摘要-ai转型一号位产品负责人]] — AI 原生转型一号位应是产品负责人，阻碍五阶段、暗坑两大与节奏四步
- [[摘要-token焦虑与agent入口分化]] — Chat/Coding/Work 入口分化后工具与业务价值的空白暴露，解释 FDE 为何走红
- [[摘要-zxing条码库]] — ZXing 34K star、2007 年 Google 20% 项目起家，编解码与纠错级别的底层拆解
- [[摘要-podroid-安卓容器指南]] — 免 ROOT 在安卓跑真 Docker：QEMU+Alpine+Podman/Docker/LXC，与 Termux 的关键区别与性能坑

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[ZXing]] — 开源多格式条码库，扫码生态的底层标准之一
- [[PoDroid]] — Android 免 ROOT 容器环境应用（ExTV/Podroid），旧手机变身自托管服务器
- [[GeminiSpark]] — Google Personal Agent，谷歌生态的生活调度员
- [[DAXCopilot]] — 微软/Nuance 垂直医疗 Agent，只写病历不诊断的落地最成功临床智能体
- [[ClaudeCowork]] — Anthropic 本地虚拟机路线 Personal Agent，数据不离设备的文档处理专家

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[走心差异化战略]] — 把行业默认忽略的事当成责任并付出可计量成本的差异化方法论
- [[AI原生组织转型]] — 业产研一体化的组织变革，产品负责人任一号位，20/40/40 人的转化


## 2026-10-09 ingest（4 篇新增）

### Sources
- [[摘要-workbuddy文件浏览器]] — WorkBuddy 独立文件浏览器：人机双写存回原文件、顺手入库 ima，提炼"文件入口反转"范式
- [[摘要-医疗大模型院内落地四重障碍]] — 352 个医疗大模型过剩下的四重结构性障碍与因果破除次序，讯飞/京东/商汤三条路径对比
- [[摘要-openai-math仓库722手稿]] — OpenAI math 仓库 722 篇手稿、372 个结果家族与"数学之死"之争
- [[摘要-2026年AI工具选型12款]] — 200+ 款实测后的选型方法论：先选模型再选外壳、编码三形态、免费三原则

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[讯飞医疗]] — 星火医疗大模型，数据飞轮+按病历采纳量计费的院内 AI 路径
- [[京东健康]] — 京医千询/卓医，AI+供应链闭环绕开医疗服务收费难题
- [[商汤医疗]] — "大医"通专融合，主攻影像/病理/科研高壁垒专科

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[Agent文件入口反转]] — 从"文件进工作区"到"Agent 坐在打开文件的地方"的交互范式转向
- [[医疗大模型落地四重障碍]] — 数据治理/临床信任/工作流嵌入/收费模式的因果序落地框架
- [[AI数学证明]] — 大模型批量攻克开放数学问题+Lean 形式化验证的研究范式与伦理争议
- [[AI工具选型方法论]] — 先选底层模型再选交互外壳，主用 1 款深耕副用 1 款互补

## 2026-10-10 ingest（3 篇新增）

### Sources
- [[摘要-ip2region离线ip库]] — IP 归属地显示的离线实现：ip2region 准确率 99.9%、10MB、0.0x 毫秒查询，Java 三步接入
- [[摘要-claude-code四步差距]] — 《Claude Code 实战》四件套（CLAUDEmd/Hook/Skill/子Agent）拉齐团队效率，判断权不能外包
- [[摘要-java转python决策]] — "不需要转，需要扩展"：Java 做骨架 Python 做大脑的三诉求决策框架

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[ip2region]] — 开源离线 IP 地址定位库，多语言绑定与三种查询算法

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[Java与Python分工]] — Java 与 Python 的分工不是替代关系，骨架/大脑模型与三诉求决策表

## 2026-10-12 ingest（17 篇新增）

### Sources
- [[摘要-workbuddy-15技能推荐-10月]] — 程序员小灰 10 月版 WorkBuddy 15 技能推荐：五方向全新清单，与 9 月版不重叠
- [[摘要-workbuddy文件浏览器人机双写实测]] — 三哥实测 WorkBuddy 文件浏览器：右键打开本地文件、AI 改完自动存回，一套产品两种形态
- [[摘要-生图skill字典化]] — 两个开源生图 Skill 用"编号字典"与"原子模块"两条路线解决画风漂移与版式难控
- [[摘要-data-inspector数据分析skill]] — 冰河自写只读数据分析 Skill：纯文本操作手册 + 六步流程 + 三道红线，重复 SQL 核对安全外包给 AI
- [[摘要-personal-agent-open-source-alternatives]] — Rakazo/OpenMuse/OpenDots 三款 Personal Agent 的 GitHub 开源平替盘点
- [[摘要-agent-hallucination-governance]] — Agent 幻觉的五类分类与"真实环境核对+错误回灌"治理方法
- [[摘要-doubao-work-travel-ppt]] — 豆包工作用 Skill 录制+三 Agent 并行把几十小时旅行攻略浓缩成 20 页 PPT
- [[摘要-doubao-work-replace-20-apps]] — 一个月实测 20 个场景，一个输入框替代手机 20+ 单功能 App
- [[摘要-pm-finding-real-requirements]] — 合同审批案例拆解：把模糊功能诉求翻译成风险分级、权限边界与责任追溯的可执行规则
- [[摘要-ai-product-experience-evaluation]] — 论证 AI 体验评测的必要性：技术评测不可替代，互联网框架不能照搬
- [[摘要-claude-gpt-video-seedance-moat]] — Claude/GPT 跨界做视频的两条路线与专业视频模型的全链路护城河应对
- [[摘要-openai-mathematician-anxiety]] — 722 份数学手稿后数学家的职业焦虑：研究计划作废、提前交卷困境与探索价值之问
- [[摘要-quarkus-cloud-native]] — 拆解 Quarkus 以构建期处理解决 Java 在云原生环境启动慢、内存大、预热久三重困境的原因与性能数据
- [[摘要-ai-voice-input-8-apps]] — 八款 AI 语音输入法横评：千问准确率登顶、OpenLess 开源可配，"忠实记录 vs 理解重写"两条路线与三件套方案
- [[摘要-os-thread-scheduler-runtime]] — 从 Java Thread/Goroutine/CPython Thread 三案例解析执行单元经 Runtime 与 OS 两级调度在 CPU 执行的共同机制
- [[摘要-multi-account-unified-login]] — 多账号统一登录的账号表设计演进（用户表+授权表一对多）与运营商一键登录方案
- 说明：《2026-10-08 服务器被入侵怎么办》与既有 [[摘要-服务器入侵应急处置]] 为同一篇文章，已增量合并，未新建重复页

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[Waza]] — tw93 开源的工程习惯技能集（/think、/hunt 等 8 个子技能）
- [[UIUXProMax]] — 一句话生成整套设计系统的设计 Skill
- [[HandrawStyle]] — 324 风格 / 161 图型 / 36 主题色的编号化手绘生图字典
- [[AwesomeGptImage2]] — 3.4 万 Star 的 Prompt as Code 生图工程库
- [[DataInspector]] — 冰河的只读数据核对 Skill（含完整 SKILL.md 要点）
- [[Rakazo]] — Grok Bot 的开源平替（多 Bot 分工、模型/电脑环境自选）
- [[OpenDots]] — OpenAI Dots 的开源平替（CopilotKit/AG-UI 多助手工作台）
- [[剪映]] — 字节跳动剪辑产品，剪映Hub/剪映助手构成生态入口
- [[Quarkus]] — 面向 Kubernetes 的 Java 云原生框架，构建期处理 + Native Image
- [[OpenLess]] — 开源本地优先 AI 语音输入工具（MIT，模型/风格/词典可配）
- [[千问输入法]] — 阿里通义千问产品线 AI 语音输入法，横评准确率冠军

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[生图提示词结构化]] — 编号字典 vs 原子模块两条互补路径的生图控制方法论
- [[Skill安全红线]] — "红线先行、流程在后、环境兜底"的 Skill 安全设计方法论
- [[Agent幻觉]] — 五类分类（推理/执行/感知/记忆/通信）+ 真实环境核对、错误回灌等治理方法论
- [[意图驱动软件]] — "功能退居幕后，意图走向台前"，一个输入框收敛单功能 App
- [[浏览器录制回放]] — 示范一次→Agent 识别步骤→复用方法的 Skill 方法论
- [[需求翻译方法论]] — 功能诉求→业务规则的四步翻译框架
- [[AI体验评测]] — 面向真实用户的体系化体验评测及其与技术评测的分工
- [[视频模型全链路布局]] — 字节/MiniMax/快手向上游延伸加固护城河的竞争策略
- [[AI对学术职业的冲击]] — 自动化工具对成熟专业领域职业节奏的普遍冲击
- [[构建期处理]] — 把扫描/解析/代理生成前移到构建阶段的框架架构模式
- [[G-M-P调度]] — Go Runtime 用户态两级调度模型
- [[GIL]] — CPython 全局解释器锁（执行约束而非第二套调度器）
- [[一键登录]] — 运营商本机号码认证登录
- [[统一账号体系]] — 用户基础信息表 + 用户授权信息表一对多账号模型

## 2026-10-13 ingest（10 篇新增）

### Sources
- [[摘要-mysql索引失效8个场景]] — MySQL 索引失效八大场景：多数"失效"实为优化器认为全表扫描更划算，只有违反最左匹配/函数/计算/左模糊/单侧 OR 必然失效
- [[摘要-财务数字化100个核心指标]] — 100 个财务数字化指标按十大环节给出计算口径，主张指标先统一口径再谈分析、成组使用、选指标三条件
- [[摘要-产品定义三层方法论]] — 产品定义 = 用户层 + 方案层 + 价值层，本质是取舍，附四个完整产品案例
- [[摘要-electron41-vite8-deepseek桌面ai]] — Electron 41 + Vite 8 + OpenAI SDK 接 DeepSeek-V4.1-Flash 桌面 AI 客户端，工程量在渲染层与体验细节
- [[摘要-intelligent-ui模型交互界面]] — OpenAI Intelligent UI 让模型长出交互界面，"手搓 AI 应用"可能成为被跨过去的弯路
- [[摘要-aipm-lab产品经理工作台]] — AIPM Lab 把六个产品文档入口装进同一项目空间，解决换任务反复交代背景
- [[摘要-一文搞懂agent-memory]] — Agent Memory 三条主线：记什么（三型记忆）、存哪里（Token-level）、如何运转（Write/Maintain/Retrieve）
- [[摘要-dsh插件生态解析]] — dsh 插件生态 4,349 仓库全量数据：头部化、类目冷热、semver 预发布陷阱与安全提醒
- [[摘要-workbuddy次卡本小程序]] — 先想清楚给谁做再用 WorkBuddy，「次卡本」反向验证 PMF 的完整案例
- [[摘要-xxl-job接入ai]] — XXL-JOB v3.1.0 起 AI 执行器把 AI 调用变成标准 Bean Handler，与普通任务共用调度/重试/日志

#- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities
- [[Letta]] — 原 MemGPT，让 Agent 自主管理记忆的开源项目（Core/Recall/Archival 三层）
- [[MemGPT]] — 提出"Context Window = RAM、外部存储 = 磁盘"记忆管理思路的研究项目
- [[AIPMLab]] — AI 产品经理个人工作台，六类文档入口 + 项目制上下文复用
- [[蚂蚁灵光]] — 蚂蚁 AI 应用生成产品，从"生成应用的工具"转型为"托管事务的助理"
- [[腾讯吐司]] — 腾讯 AI 应用生成平台，从 C 端创意生成转向 B 端"一站式上架"
- [[微信小微]] — 微信 AI 助手方向，从生成小工具延伸到调度微信生态既有能力
- [[抖音AI工坊]] — 抖音内测 AI 应用创作分发能力，AI 应用以"兴趣卡"进推荐流

#- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts
- [[最左匹配原则]] — 联合索引必须从最左字段连续匹配，遇到范围查询即停止
- [[索引失效]] — 八类失效场景，区分"优化器主动放弃索引"与"写法必然失效"
- [[财务数字化指标]] — 十大环节的经营指标体系，核心是口径统一与成组使用
- [[产品定义]] — 决定产品"是什么 + 不是什么"的三层结构方法论
- [[StopDoingList]] — 明确"不做什么"的取舍清单，用放弃换聚焦
- [[POD与POP]] — 差异点决定为什么选你，共同点决定有没有资格进入比较
- [[IntelligentUI]] — OpenAI 让模型根据问题自动生成可交互界面组件的能力
- [[手搓AI应用]] — 把应用开发权交给普通用户的赛道，集体转向托管式助理
- [[AI产品经理工作台]] — 以项目制组织 AI 文档生产、让上下文可复用的工具形态
- [[Agent记忆三型]] — 情景/语义/程序记忆三分法（记什么）
- [[Token级记忆]] — 外部文本记忆 + 检索后注入 Prompt，商业 API 开发者首选（存哪里）
- [[插件生态]] — Harness 插件生态的规模/活跃度/头部化/横向依赖/安全五维分析框架
- [[PMF]] — 产品与市场匹配：有没有人真的需要还愿意掏钱，附三道关判据
- [[AI执行器]] — 把 AI 调用封装为标准任务 Handler，与普通任务共用调度/重试/日志
- [[SSE流式输出]] — LLM 逐段推送边收边渲染的传输方式与前端渲染层工程

### 更新
- [[MySQL]]、[[Electron]]、[[Vite]]、[[DeepSeek-V4.1-Flash]]、[[OpenAI]]、[[ChatGPT]]、[[ClaudeCode]]、[[Mem0]]、[[WorkBuddy]]、[[DeepSeekHarness]]、[[XXL-JOB]]、[[Ollama]]、[[Dify]]、[[AgentMemory]]、[[个人工作台]]

## Sources (2026-10-14 新增)
- [[摘要-github开源ai宝典6本]] — 逛逛GitHub 盘点 6 本 GitHub 开源中文 AI 教材（深入理解AI Agent 4.9万Star/AI Infra/蒲公英书/强化学习数学原理/Agentic设计模式中文版/Hands-On Modern RL）
- [[摘要-蚂蚁灵光内测新版personal-agent]] — 蚂蚁灵光新版内测：每用户 24h Linux 云电脑 + 长期记忆 + 长程任务托管，Personal Agent 进入稳步爬升期
- [[摘要-红绿灯提示语]] — 不到 300 字的绿黄红进度提示语，治 Agent 刹不住车浪费 token 的老毛病
- [[摘要-workbuddy自动签到云端]] — refresh_token + 金山文档 AirScript 云端定时签到，不开机也 7×24 领 100 积分/天
- [[摘要-mqtt生产实战开篇]] — 8 年 MQTT 四大选型理由、六大生产坑与六阶段学习路线，MCP over MQTT 新趋势

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-14 新增)
- [[深入理解AIAgent]] — 博杰开源的 AI Agent 教材（4.9万Star），核心公式 Agent = LLM + 上下文 + 工具
- [[AgenticDesignPatterns]] — 谷歌工程师所著 21 个 Agent 设计模式，xindoo 中文译本（8K Star）
- [[IT规划师]] — 博客园作者，8 年 .NET 物联网后端，MQTT 生产实战系列创作者
- [[MQTTnet]] — .NET 生态主流 MQTT 客户端/服务器开源库
- [[EMQX]] — 大规模分布式 MQTT Broker，生产选型候选
- [[Mosquitto]] — 轻量级开源 MQTT Broker，本地实验环境首选
- [[金山文档]] — 在线协作文档平台，被用作免费云端脚本运行环境（AirScript）
- [[晓庄AI创业笔记]] — 微信公众号作者，WorkBuddy 自动签到系列教程创作者
- [[GoodCaseAI]] — 卡尔的AI沃茨的 AI 提示语案例库，1700+ 案例三模型校准评估

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-14 新增)
- [[云电脑]] — Personal Agent 每用户 24h 云端运行的独立 Linux 机器，Agent"你不在也在跑"的物理载体
- [[Agent基础设施]] — Personal Agent 公式中间层：浏览器/电脑/邮箱/飞书/MCP/CLI/Skill 等连接件
- [[Gartner曲线]] — 技术成熟度曲线，用于判断 Personal Agent 从期望膨胀期进入稳步爬升期
- [[QoS]] — MQTT 三档消息质量等级（至多一次/至少一次/只有一次），控制指令必须 QoS1+幂等
- [[遗嘱消息]] — MQTT LWT 机制，客户端异常掉线时 Broker 代发遗嘱通知
- [[CleanSession]] — MQTT 会话保持标志，频繁断网设备须 false + 订阅恢复逻辑
- [[KeepAlive]] — MQTT 心跳保活，Broker 1.5 倍间隔无报文判离线，配置不当致"假在线"
- [[红绿灯提示语]] — 绿/黄/红三态进度汇报提示语，给 Agent 能力装制动装置
- [[AirScript]] — 金山文档云端脚本+定时任务能力，零成本免服务器的自动化运行时
- [[AIInfra]] — 大模型算力账方法论：逐项估计算量/显存/带宽/功耗再推导系统设计
- [[强化学习]] — 状态→动作→奖励试错学习范式，LLM 后训练（RLHF/GRPO）的学科基础，两本开源教材盘点

## 更新 (2026-10-14)
- [[蚂蚁灵光]]（+新版 Personal Agent 内测：云电脑架构/接管 Agent 实测/增长纪录/赛道判断）、[[personal-ai-agent]]（+灵光新版、Personal Agent 公式、Gartner 阶段判断）、[[WorkBuddy]]（+Buddy 加油站签到机制/AirScript 云端签到方案/接口逆向细节）、[[卡尔的AI沃茨]]（+红绿灯提示语/GoodCase.ai）、[[逛逛GitHub]]（+六本开源 AI 教材）、[[MQTT协议]]（+四大选型理由/六大生产坑/MCP over MQTT）、[[Harness]]（+"模型之外的工程能力才是竞争力"教材论断）

## Sources (2026-10-14 ingest: REA 教程)
- [[摘要-rea保姆级教程-deepseek-harness实操]] — 沉默王二的 REA 保姆级教程：REA 凭什么让 Agent 做逆向（MCP 工具化/套路固化/Evidence 证据链三件事）、DeepSeek Harness 用 cordis.patch.yml 手动接入 MCP 三步、恐龙游戏逆向案例与验收

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-14 ingest: REA 教程)
- [[REA]] — Reverse Engineer Anything 逆向万物开源工程（17 万 Star），让 Agent 无源码反推功能实现，6.4.0 共 170 个 MCP 工具

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-14 ingest: REA 教程)
- [[逆向工程]] — 无源码从安装文件和运行轨迹反推功能实现的方法论，Agent 时代证据链（观察/推断/不确定）是可信度基石

## 更新 (2026-10-14 ingest: REA)
- [[DeepSeekHarness]]（+MCP 接入方式：cordis.patch.yml YAML 补丁与 mcpServers JSON 的差异、+REA 逆向实战案例）、[[MCP协议]]（+不同 Harness 的 MCP 配置格式差异、+REA 170 工具规模案例）、[[沉默王二]]（+REA 教程来源）


## Sources (2026-10-15 ingest)
- [[摘要-支付系统流程拆解与结构设计]] — 支付系统"模块拆解→流程时序→数据结构"三步设计方法论：四模块/三阶段/TCC/加锁重试/对账核验
- [[摘要-agent-permission-mode深度解析]] — Agent 权限模式深度解析：Claude Code 六模式与 auto 分类器内部机制、deny 规则+沙箱、Pi 权限立场（沉默王二）
- [[摘要-腾讯rena览财个人投研agent]] — 腾讯内测个人投研助手 Rena 览财：市场速读/个股跟踪/AI 问答三模块 + 微信 ClawBot 入口
- [[摘要-豆包工作多agent并行实测]] — 豆包工作多 Agents 并行竞品追踪、跨对话写 PRD、录制回放+定时任务自动周报（杜小虎）
- [[摘要-workbuddy浏览器操控能力]] — WorkBuddy 浏览器操控 Beta：Chrome/Edge/QQ 扩展，简单任务自主跑、敏感操作交回人工（三哥）
- [[摘要-superpowers五大核心skill拆解]] — Superpowers 五大核心 Skill 源码级拆解：brainstorming HARD-GATE/systematic-debugging 四阶段/writing-plans 2-5 分钟粒度（码哥字节）

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-15 新增)
- [[Rena览财]] — 腾讯内测的个人投研 AI 助手，PC+小程序+微信 ClawBot 三入口，投研工作流三模块，只做投研辅助不输出投资建议

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-15 新增)
- [[权限模式]] — Agent 动手前问不问人的安全配置维度，与沙箱互补；各产品模式谱系 + auto 分类器机制 + allow/ask/deny 规则体系
- [[支付系统设计]] — 支付系统"拆解→时序→结构"设计方法论：四模块/三阶段/分层数据结构/TCC/对账核验五关键

## 更新 (2026-10-15)
- [[ClaudeCode]]（用户视角六模式、auto 分类器剔除工具结果与自身输出、0.4%/17% 官方数据、deny 优先级）、[[auto-mode]]（分类器内部机制与默认 auto）、[[Superpowers]]（五大核心 Skill 源码级拆解与两个常见坑）、[[WorkBuddy]]（浏览器操控能力 Beta）、[[DoubaoWork]]/[[豆包工作]]（多 Agents 并行/跨对话 PRD/定时周报）、[[Qovest]]（Rena 览财竞品）、[[Pi]]（无内置权限系统的资源边界立场）、[[沉默王二]]（权限模式解析文章）

## Sources (2026-10-15 ingest: 需求澄清 / 游戏即 Harness / AI 编译器)
- [[摘要-用户需求模糊时Agent怎么澄清]] — 面试题拆解 Agent 需求澄清四层答案：Discoverable facts vs Preferences/AskUserQuestion 的 Schema 约束与权限通道挂起/无人在场的工具拦截与 Assumptions 兜底
- [[摘要-你的游戏本身就是Harness]] — Kyle Kukshtel 长文：LLM 读不懂游戏是上下文工程问题，把游戏本身做成 Harness 的八条工程原则
- [[摘要-张江芯片员工与AI编译器面试题]] — 算力红利观察 + AI 编译器岗位五连问（岗位职责/CPU vs GPU/GPU 存储层级/LLVM 与 MLIR/AI-GPU DSL 图谱）

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-15 新增（第二批）)
- [[KyleKukshtel]] — 15 年资深独立游戏工程师，《Cantata》制作人、Depot 作者，"游戏即 Harness"方法论提出者
- [[Cantata]] — Kyle Kukshtel 的独立策略战棋游戏，游戏即 Harness 架构的实践载体
- [[Depot]] — 为 Cantata 开发的游戏数据编辑器，外部化数据 + 免编译热重载的工作流载体
- [[odiff]] — 开源命令行图像差分工具，把像素差异与相似度数值喂给多模态模型
- [[samply]] — 免费现代的命令行性能分析工具，把采样结果 Dump 到终端供 Agent 解析
- [[leikooo]] — 博客园技术作者，《Your Game Is A Harness》中文编译者
- [[Triton]] — GPU 算子开发事实标准：只管数据块级逻辑，块内映射与共享内存交给编译器
- [[CUDA]] — NVIDIA GPU 并行计算平台与编程模型，GPU 架构论断与共享内存规则的官方出处
- [[StableHLO]] — 介于框架代码与底层指令之间的机器学习中间表示，ByteIR 前端载体
- [[Helion]] — Meta 开发的高层 GPU 算子框架，编译产物是自动调优后的 Triton 代码
- [[cuTile]] — CUDA 13.1 引入的 tile 级编程模型（Tile IR + cuTile Python + SASS 编译器）
- [[ChrisLattner]] — LLVM 创建者，2019 年提案把 MLIR 引入 LLVM 官方体系
- [[ByteIR]] — 字节跳动基于 MLIR 的模型编译方案，前端转 StableHLO、pass 与上游兼容
- [[Flux]] — 字节开源的通信与计算融合实现，把集合通信融进矩阵乘法 kernel
- [[TritonDistributed]] — 字节基于 Triton 的通信融合编程模型，对称内存 + 信号同步，MoE 算子加速超 40 倍
- [[AscendC]] — 华为昇腾的底层自定义算子语言，在 C/C++ 基础上裁剪扩展
- [[CANN]] — 华为昇腾 AI 软件栈，triton-ascend 的底层依赖（社区版 9.0.0）
- [[寒武纪]] — 国产 AI 芯片公司，全自研 BANG/BANG C/CNCC/MLISA/CNAS/BANGPy 工具链

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-15 新增（第二批）)
- [[需求澄清]] — 模糊需求处理四步法：分类未知信息→结构化提问→提问做成工具→无人在场兜底
- [[DiscoverableFacts]] — 代码库里能查到的事实，硬性规定"先探索后提问"
- [[偏好与取舍]] — 代码里查不到且会改变结果的信息，唯一该拿去问用户的部分
- [[AskUserQuestion]] — Claude Code 的提问工具：JSON Schema 锁死问法 + 复用权限审批通道挂起循环
- [[Assumptions假设清单]] — 无法获得用户回答时按推荐项继续执行，并在交付物中逐条声明代做的假设
- [[命令模式]] — 把每次状态变更封装为可序列化命令对象，支撑回放复现与免编译文本驱动
- [[FatStruct]] — 单一 Thing 大结构体建模，"树就是狗"洞察下的唯一真理源
- [[图像差分]] — 只把真正的像素差异与量化相似度喂给多模态模型，替代全图对比
- [[无头模拟内核]] — 把模拟逻辑剥离图形引擎，做成可被测试与 Agent 直接注入指令的纯逻辑库
- [[纯文本性能分析]] — 性能剖析工具应输出结构化文本而非图形火焰图，让 Agent 自治调优
- [[上下文污染]] — 劣质信息（错误尝试/幻觉代码/无效日志/高分辨率截图）持续误导后续推理
- [[外部化数据管理]] — 静态配置数据外置为 JSON/配置表，与逻辑解耦实现秒级热重载
- [[Agent迭代飞轮]] — 游戏即 Harness 的闭环形态，把 Agent 迭代从数十分钟压缩到数秒
- [[AI编译器]] — 把算子数学描述翻译成硬件最快机器码的软件系统
- [[GPU架构]] — CPU vs GPU 三大区别：晶体管用途、SIMT 线程组织、规模与优化方向
- [[GPU存储层级]] — 寄存器/L1共享内存/L2/显存，以及 TMA、线程块簇、张量内存等新增机制
- [[MLIR]] — 多层中间表示与渐进式降级，方言体系解决 LLVM IR 抽象层次过低的问题
- [[DSL]] — GPU 算子编程的五层抽象图谱：CuTe DSL/ThunderKittens → Triton → Helion → cuTile
- [[TMA]] — Hopper 的异步张量内存加速器，显存与共享内存间直接搬运一维到五维张量
- [[线程块簇]] — Hopper/CUDA 9.0 引入的线程组织层，用分布式共享内存拼出更大片上空间
- [[张量内存]] — Blackwell 数据中心版专为第五代张量核心新增的 256KB 片上存储
- [[访问合并]] — 让 warp 内 32 线程读连续地址以合并访存请求的 GPU 优化手段
- [[算力红利]] — AI 算力结构性紧缺使"离硬件近"的岗位（AI 编译器/算子开发）成为高薪方向

## 更新 (2026-10-15 第二批)
- [[Codex]]（+Plan 模式未知信息二分法、request_user_input 线程限制与 elicitation 取消、Assumptions 兜底）、[[ClaudeCode]]（+AskUserQuestion 源码级拆解与"Never ask what you could find out by reading the code"；+通用 Harness 读不懂领域语义的短板）、[[Pi]]（+questionnaire 的 allowOther 与 TUI 检查）、[[计划模式]]（+AskUserQuestion 三条设计）、[[Harness]]（+游戏即 Harness 的领域定制论断）、[[HarnessEngineering]]（+领域定制 Harness 章节）、[[ContextEngineering]]（+接龙式重放机制、上下文污染、像素级污染案例）、[[确定性]]（增量合并游戏工程语境：固定随机种子与状态精确还原）、[[LLVM]]（+AI 场景抽象层次短板与 MLIR 补齐）、[[NVIDIA]]（+PTX/SASS/cubin 指令链与 Hopper/Blackwell 代际）、[[昇腾]]（+triton-ascend 与 CANN 9.0.0、Ascend C）、[[字节跳动]]（+ByteIR/Flux/TritonDistributed 算力底座开源项目）、[[Meta]]（+Helion）

## Sources (2026-10-16 ingest)
- [[摘要-mysql-9-7-lts]] — MySQL 9.7.0 LTS 发布：企业版功能批量下放社区版（复制可观测性/超图优化器/PGO/JSON Duality Views DML），向量相似度仍锁 HeatWave（苏三）

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-16 新增)
- [[Percona]] — MySQL 生态开源公司/发行版，Peter Zaitsev 超图优化器警告、PGO 基准测试、9.7.2 补上 DISTANCE() 向量函数
- [[HeatWave]] — Oracle 云 MySQL 托管版本，独占 DISTANCE()/VECTOR_DISTANCE() 向量相似度函数

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-16 新增)
- [[HypergraphOptimizer]] — 超图 + 动态规划的查询优化器，9.7 下放社区版，改善多表 JOIN 但写密集场景可能退化
- [[ProfileGuidedOptimization]] — 按剖析引导的编译器优化，32GB Buffer Pool 平均提速 12.2%，零配置升级
- [[JSONDualityViews]] — 关系表/JSON 文档双模访问视图，9.7 社区版从只读开放为完整 DML

## 更新 (2026-10-16)
- [[MySQL]]（+9.7.0 LTS 章节：8 年支持周期、企业版功能下放清单、向量搜索缺失、旧变量移除升级提示）、[[Oracle]]（+MySQL 出品方与 HeatWave 独占说明）、[[苏三]]（+MySQL 9.7 文章来源）

## Sources (2026-10-19 ingest)
- [[摘要-产品策略四大模块与竞品分析]] — 产品策略四模块（定位/产品屋/矩阵/生命周期）+ 洞察·营销·输出全流程与 FAB/POD/POP 竞品分析（藏锋）
- [[摘要-fbincon-claude-code-statusline]] — fbincon 的 claude-code-statusline 工具：v3 npm/TypeScript 重构、主栏 60 项 + 子 Agent 行 14 项、三配置入口
- [[摘要-为什么越来越多人用MinerU]] — RAG 上限在文档解析层；MinerU 4.0 定位器（Locator）、四档解析、渐进式读取与 Java HTTP 集成（苏三）
- [[摘要-try-catch性能实测]] — 异常表机制 + 解释/编译双模式基准：未抛异常时 try catch 近乎零开销（小哈）
- [[摘要-deepseek-v41-flash-1017]] — 1017 版本：性能-费用帕累托改进、自反馈 RL 支撑许愿式编程、Search/Fetch API 开放（5 元/千次，11-01 起计费）
- [[摘要-四大personal-agent实测33委托率]] — 四款 Personal Agent 两周 300 刀实测可委托率 33%，附多任务进度条/六道门/融合日报三个提示语（卡尔的AI沃茨）
- [[摘要-workbuddy企业微信打通]] — WorkBuddy×企微一句话闭环实测：检索讨论→改 PRD→关联埋点→同步回群，外部顾问→驻场顾问（怪哥）
- [[摘要-野心提问法-felix长文]] — 拆解 Felix Rieseberg 万字长文：高度/深度/广度三维度 + 黄金深度提示词 + 自我效能感与审查成本冷思考（老章）
- [[摘要-github三个开源项目-text-to-cad]] — text-to-cad（Agent CAD 建模 Skill）、pdoom-video（MV 制作开源）、Jev 聊天助手（安卓）（程序汪）

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-19 新增)
- [[FelixRieseberg]] — Anthropic 工程主管，Be More Ambitious 长文作者
- [[ClaudeCodeStatusline]] — fbincon 的 Claude Code 状态栏工具（v3 npm 版）
- [[藏锋]] — 产品策略方向作者（策略人藏锋）
- [[TextToCad]] — 给 Agent 加 CAD 建模能力的开源插件与 Skill
- [[PdoomVideo]] — Claude Code 协作完成的开源音乐 MV 项目
- [[JevChatJarvis]] — 安卓开源聊天回复建议应用（与判断模型 Jev 同名不同物）

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-19 新增)
- [[产品定位]] — 三决策：切细分市场/打差异化/占心智，须落在品牌定位之下
- [[产品屋]] — 定位→心智→论点→论据→落地五层信息闭环，产品三层价值（功能/情感/人设）
- [[产品矩阵]] — 组合宽/长/深三维度 + 引流/利润/形象/防御/测试五角色与协同检查
- [[产品生命周期]] — 四判据定阶段、四阶段策略，接棒窗口在成熟期中段
- [[野心提问法]] — 高度/深度/广度三维度向模型提问的方法论（老章拆解 Felix 长文）
- [[自我效能感]] — 解释"不敢放手想象"的心理学概念（丹齐格/班尼斯特/林纳斯三案例）
- [[驻场顾问]] — Agent 从外部顾问进化为自行查上下文、关键操作找人确认的企业角色
- [[许愿式编程]] — 极少提示词从零构建完整项目，DeepSeek 1017 自反馈 RL 支撑
- [[多任务进度条]] — Personal Agent 进度表提示语：执行端/状态/证据/下一步，反谎报防吞任务
- [[六道门验证]] — Computer Use 采集六道机检关卡 + 只读硬约束，不编造数据

## 更新 (2026-10-19)
- [[MinerU]]（+4.0 章节：定位器/四档解析/渐进式读取/Java HTTP 集成/优缺点场景表）、[[DeepSeek-V4.1-Flash]]（+1017 版本：帕累托改进、许愿式编程、Search/Fetch API 计费节点）、[[WorkBuddy]]（+企微深度打通：一句话闭环实测与驻场顾问范式）、[[Dots]]（+33% 委托率实测的单对话框/单机绑定/登录态复用缺陷）、[[GrokBot]]（+无本地 Computer Use 短板实测）、[[Manus]]（+Cue 无本地 Computer Use 实测）、[[卡尔的AI沃茨]]（+四款 Personal Agent 实测与提示语三件套）、[[怪哥]]（+企微打通体验与驻场顾问判断）、[[老章]]（+野心提问法拆解）、[[程序汪]]（+GitHub 三开源项目盘点）、[[苏三]]（+MinerU 4.0 文章来源）、[[小哈]]（+try catch 性能实测来源）、[[Anthropic]]（+Felix Rieseberg 关联）、[[Jev]]（+同名不同物消歧说明）、[[POD与POP]]（+3C/FAB 竞品分析与 POD 壁垒判据）

## Sources (2026-10-20 ingest)
- [[摘要-1panel-ai网关-8人团队用法]] — 8 人团队用 1Panel 部署 AI 网关的实战：多机密钥管理、镜像加速、备份与升级运维
- [[摘要-huobao-drama-短剧平台]] — 火宝短剧平台的产品形态、内容运营与技术实现要点
- [[摘要-mise开发环境迁移手册]] — 用 Mise 管理多语言开发环境并跨机器迁移的完整手册
- [[摘要-jd-codex辞职信-agent面试题]] — 京东员工以 Codex 写辞职信事件 + Agent 方向面试题拆解
- [[摘要-claude-code-pi-tool设计原则]] — Pi Agent（Mario Zechner）4 核心工具的设计原则与 Claude Code 对照
- [[摘要-周一上线-许愿式编程与agent手机]] — 许愿式编程落地叙事与 Agent 手机的行业观察
- [[摘要-人群画像决策变量与五维适配]] — 人群画像作为决策变量，五维适配方法论与人群角色/场景矩阵
- [[摘要-pm项目管理四维实战]] — PM 项目管理四维实战：计划/风险/沟通/复盘的方法与模板
- [[摘要-opencode密钥外泄事件]] — OpenCode 密钥外泄安全事故复盘与前 30 分钟应急处置
- [[摘要-claude-code桌面版嵌套会话更新]] — Claude Code 桌面版嵌套会话（子会话）更新解读
- [[摘要-ai-coding组件库三路接入]] — AI Coding 场景下组件库三路接入方案对比

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-20 新增)
- [[HuobaoDrama]] — 火宝短剧平台，短剧内容分发与运营产品
- [[Mise]] — 多语言开发环境管理工具（mise），支持环境跨机器迁移
- [[CharacterAI]] — 角色扮演对话 AI 平台
- [[Scion]] — 相关产品/项目实体（详见页面）
- [[STEPXNeo]] — STEPX Neo 相关产品实体（详见页面）
- [[ModalLabs]] — Modal Labs 云基础设施公司
- [[Harness²]] — Harness 二次方（与 [[Harness]] 同名不同物，已加消歧）
- [[Mastra]] — AI Agent 开发框架

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-20 新增)
- [[人群策略]] — 以人群画像驱动投放与产品决策的策略框架
- [[人群角色模型]] — 将人群抽象为可复用角色的建模方法
- [[人群场景矩阵]] — 人群 × 场景交叉矩阵，用于匹配策略
- [[五维适配]] — 人群与渠道/内容等五维度的适配方法论
- [[项目管理]] — PM 四维实战：计划/风险/沟通/复盘

## 更新 (2026-10-20)
- [[1Panel]]（+8 人团队 AI 网关用法）、[[京东]]（+Codex 辞职信事件与面试题）、[[PaiCLI]]（+五大工程挑战与简历 v2）、[[OpenCode]]（+密钥外泄安全事件）、[[ClaudeCode]]（+Pi Tool 设计原则、桌面版嵌套会话两大章节）、[[AI网关]]、[[多租户隔离]]、[[上下文压缩]]、[[API密钥安全]]、[[Worktree]]

## Sources (2026-10-20 ingest 第二批)
- [[摘要-霸榜github-ai逆向神器-rea-archify]] — REA 两天 15 万→24.1 万 Star 爆火：MCP 逆向工作流、Notion 剪贴板与 DX-Ball 声音算法官方案例、一键安装，搭配 Archify 生成交互式架构图、GLM-5.3 逆向口碑（程序员追风）

## 更新 (2026-10-20 第二批)
- [[REA]]（+二次爆火 24.1 万 Star、"提问/检查/读证据/实现/测试"工作流、Notion 与 DX-Ball 官方案例、npx rea-agents setup 一键安装、GLM-5.3+Archify 最佳实践）、[[Archify]]（+设计思路：强类型 JSON 规范→本地验证器→独立 HTML、npx skills add 安装、与 REA 搭配工作流、配色/图形短板）、[[GLM-5.3]]（+逆向社区首选搭配模型口碑）、[[OpenClaw]]（+被用作 REA 爆火的热度参照物）

## Sources (2026-10-21 ingest)
- [[摘要-llm-wiki-实战管理数字分身]] — LLM Wiki 实战：20 篇文章编译成 20 摘要 + 13 实体 + 128 概念，Raw/Schema/Wiki 三层架构，编译时 vs 运行时，人工审核不可省
- [[摘要-提示语管理skill-老爷爷]] — 开源「提示语管理.skill」老爷爷：25 个思考类提示语做路由，按场景自动挑选，原提示语一个字不改
- [[摘要-always-on-agent-斯坦福分享]] — 斯坦福 CS146S Lee Robinson 分享：thin client/thick server、单工具边界、Firecracker、Temporal durable workflow、动态工具发现、能力阶梯、prompt caching
- [[摘要-调教ai-prompt-五环节]] — 与 AI 对话的五环节：确定目标/输入指令/输出结果/校验迭代/沉淀复用，「教 AI 做事」而非「求 AI 帮忙」
- [[摘要-rag性能优化5方案]] — RAG 生产级优化五方案：结构化感知分块+元数据注入、混合检索、引入 Rerank、Query 重写与扩展、动态评估
- [[摘要-xiaom-15升16-agent面试题]] — xiaom 职级话题 + 5 道 Agent 面试题：代码质量三层验证与自动化评测、代码审查防漏检、RAG 与长上下文互补、长短期记忆治理、KV Cache
- [[摘要-java-main方法继承]] — 阿里二面 Java main 方法三问：能重载、能被调用、可继承（本质是普通静态方法）
- [[摘要-多agent并发改文件冲突]] — 鹅厂面试题：Claude Code 用 worktree 空间换安全、Pi 用内存队列时间换安全，以及两者漏洞与 git 检不出的语义冲突

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-21 新增)
- [[LeeRobinson]] — Grok Bot 工程师，斯坦福 CS146S 分享 always-on agent 工程实现
- [[Firecracker]] — 承载 agent 专属云端电脑的轻量虚拟机（可快照、可重建）
- [[Temporal]] — durable workflow 的开源实现（可安全重试的持久化工作流）
- [[SpaceX]] — Lee Robinson 现任公司，always-on agent 实践样本
- [[Laoyeye]] — 老爷爷提示语路由 skill（`LearnPrompt/laoyeye`），25 个思考类提示语自动分流
- [[AntDesign]] — B 端组件库，文中作为「硬性规则」与参考资料示例
- [[派聪明]] — 企业级知识库项目，小分块检索 + 父块扩展 + 多租户权限前置过滤
- [[NativeAgentBench]] — 自建 Agent 评测集，断网只读 Docker 沙箱 + 隐藏单元测试
- [[HySparse2]] — 小米 MiMo 混合稀疏注意力架构，1M 上下文下 KV Cache 压到 2.69GB
- [[长弓小子]] — 「长弓小子」公众号作者，AI 对话五环节方法论提出者
- [[MiMo]] — 小米基础模型与 Agent 工程团队（模型 + 工具 + Agent 工程双线推进）
- [[DeepInfer]] — DeepSeek 开源的生产级推理引擎，日吞吐 155 万亿 Tokens，兼容 SM100 GPU 与昇腾 950 NPU
- [[DeepSeekRecipe]] — DeepSeek 开源的 Rust 编解码组件，统一三种 API 协议并破解提示词注入与分词难题
- [[Kiro]] — 把 Spec 做成工程流程一等公民的 AI 编程工具，需求/设计/任务三份文档
- [[FotorAgent]] — Fotor 团队的全链路视频创作工具，代码生成视频路线做可编辑的 MG 动画
- [[Eino]] — 字节 CloudWeGo 开源的 Go 语言 AI 框架，编译期类型安全 + Agentic Runtime
- [[CloudWeGo]] — 字节开源的 Go 微服务技术栈（Hertz/Kitex/Gorm/Eino）
- [[SMYSeedanceStoryboard]] — 上美影风短剧 Skill，三层机制锁画风，五份文档交付
- [[Multipass]] — Canonical 开源的轻量级虚拟机命令行管理工具，只支持 Ubuntu 镜像

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-21 新增)
- [[LLMWiki分层架构]] — Raw（不可变）/ Schema（规则）/ Wiki（编译产物）三层职责划分
- [[知识编译]] — 预先编译、持续更新、反复复用；渐进式下钻检索与人的判断权
- [[提示语路由]] — 用路由解决「提示语存了一堆但从来不用」的认知负担问题
- [[苏格拉底式提问]] — 每次只问一个问题、最多六问就收的追问方法论
- [[乔哈里视窗]] — 开放区/盲区/隐藏区/未知区四象限自我认知模型
- [[逆向思考法]] — 先列隐藏雷点再反转成必须遵守的清单
- [[DurableWorkflow]] — 可持久化工作流 vs 普通任务队列：安全重试、中断续做
- [[动态工具发现]] — 每条消息只放工具名，模型决定用哪个再去读详细定义
- [[能力阶梯]] — 先试最便宜最可靠的办法，一级级往上爬，全失败才打扰用户
- [[ThinClientThickServer]] — 客户端与服务器之间只有一个工具 `send to user`
- [[AI对话五环节]] — 确定目标/输入指令/输出结果/校验迭代/沉淀复用
- [[结构化感知分块]] — 按段落/标题层级/完整表格边界切分，而非固定长度
- [[元数据注入]] — 给每个文本块补文件、章节等上下文元数据
- [[LostInTheMiddle]] — 长上下文中间位置注意力衰减引发的幻觉
- [[Query重写与扩展]] — 检索前的提问预处理层：重写 + 近义扩展
- [[RAG动态评估]] — 让模型当裁判员判断线索是否充足，不相关就放弃生成
- [[LLM-as-Judge]] — 模型裁判：Rubric 计分、确定性代码算总分、多厂商裁判校准
- [[位置偏见]] — 成对评测位置对调二次复评，不一致强制降级为平局
- [[父块扩展]] — 小分块精准检索 + 大窗口完整阅读的上下文回填机制
- [[记忆冲突治理]] — 注入污染 / 新旧版本冲突 / 过时污染三类脏数据治理
- [[前缀缓存稳定布局]] — 系统提示词按稳定度排序，保障最长公共前缀命中
- [[JavaMain方法]] — main 方法的格式、重载、被调用与继承三问
- [[Agent并发写冲突]] — 空间隔离（worktree）vs 时间串行（内存队列）两条路线及漏洞
- [[语义冲突]] — git 检不出、运行时才暴露的跨文件契约冲突

## Sources (2026-10-22 ingest)
- [[摘要-deepinfer-deepseek开源推理框架]] — DeepSeek 开源生产级推理框架 DeepInfer 与编解码组件 deepseek-recipe：155 万亿 Tokens/日、72 小时 KV Cache、DSpark 置信度投机解码、批次无关确定性推理
- [[摘要-spec需求设计任务三份文档]] — 175 天独立做系统的 Spec 复盘：需求/设计/任务三份文档各答一问题，需求可判定性是瓶颈，强制力必须落在机器上
- [[摘要-如何从0-1写好一个skill]] — 五段式 Skill 撰写指令 + 人工调优三维度（触发条件、四部分结构、任务拆解与约束）
- [[摘要-fotor-agent-mg动画视频]] — FotorAgent 实测：代码生成视频路线做 MG 动画，执行表先行 + 多轨道时间轴 + 局部可改
- [[摘要-为什么越来越多人用eino]] — 字节 Eino：Go 语言的 AI 框架，四层架构、编译期类型安全、Agentic Runtime 四项能力与 Eino vs LangChain 对比
- [[摘要-smy-seedance-storyboard上美影短剧skill]] — 上美影短剧 Skill：五份文档交付、三层机制锁画风、固定编号与尾帧衔接
- [[摘要-multipass轻量虚拟机]] — Multipass 轻量虚拟机命令行工具全流程与 cloud-init 自动化
- [[摘要-ai生成产品详情页工作流]] — AI 生成产品详情页六步工作流：AIDA 骨架 + 卖点排序黄金原则 + 三个关键心法

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-22 新增)
- [[DeepInfer]] — DeepSeek 开源的生产级推理引擎，日吞吐 155 万亿 Tokens，兼容 SM100 GPU 与昇腾 950 NPU
- [[DeepSeekRecipe]] — DeepSeek 开源的 Rust 编解码组件，统一三种 API 协议并破解提示词注入与分词难题
- [[Kiro]] — 把 Spec 做成工程流程一等公民的 AI 编程工具，需求/设计/任务三份文档
- [[FotorAgent]] — Fotor 团队的全链路视频创作工具，代码生成视频路线做可编辑的 MG 动画
- [[Eino]] — 字节 CloudWeGo 开源的 Go 语言 AI 框架，编译期类型安全 + Agentic Runtime
- [[CloudWeGo]] — 字节开源的 Go 微服务技术栈（Hertz/Kitex/Gorm/Eino）
- [[SMYSeedanceStoryboard]] — 上美影风短剧 Skill，三层机制锁画风，五份文档交付
- [[Multipass]] — Canonical 开源的轻量级虚拟机命令行管理工具，只支持 Ubuntu 镜像

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-22 新增)
- [[投机解码]] — 草稿模型 + 目标模型批量验证；DSpark 置信度投机解码按接受概率分配验证算力，吞吐 +6%
- [[EARS句式]] — 需求文档四种句式规范，强制说出触发条件，使需求可判定可追溯
- [[需求可判定性]] — AI 时代需求文档的第一性指标：需求能否被机械判定"做到没有""谁说了算"
- [[Skill撰写指令]] — 让 AI 从 0-1 产出 Skill 初版的五段式指令（身份/用途/内容/交付/禁用）
- [[MG动画]] — 信息型动效：代码生成视频路线交出可编辑的"零件"，精度可控 + 原生 4K + 零门槛
- [[画风锁定]] — 统一风格前缀 + 结尾硬命令 + 一剧一色盘的三层机械化画风约束机制
- [[AIDA模型]] — 详情页文案骨架：Attention/Interest/Desire/Action 四段
- [[卖点排序]] — 人无我有 > 人有我优 > 人优我异 > 通用卖点的详情页优先级黄金原则

## 更新 (2026-10-22)
- [[DeepSeek]]（+开源生产级推理基础设施 DeepInfer 与 deepseek-recipe，"散装零件"到"整车生产线"）、[[DeepSeek-V4.1-Flash]]（+大规模推理部署实践：155 万亿 Tokens/日、100 PiB 存储集群、EPLB 动态负载均衡）、[[KV Cache]]（+磁盘级 KV 缓存 72 小时、SWA Bounded Replay 常数化重算）、[[推理系统]]（+DeepInfer 四项工程设计拆解）、[[确定性]]（+语境三：推理服务批次无关确定性推理）、[[规范驱动开发]]（+Spec 三份文档与六条原则、护栏必须自检）、[[需求可判定性]]（+五类失效形态与判据写法）、[[EARS句式]]（+四种句式与三个直接收益）、[[Kiro]]（+四类缺陷与"护栏存在不等于护栏生效"）、[[Skill]]（+五段式撰写指令、Skill 四部分结构与调优三维度）、[[渐进式披露]]（+Skill 文件夹四部分落地形态，References 作为"错题本"）、[[Skill撰写指令]]（+触发条件正误对照与三条调优技巧）、[[TRAE]]（+作为 Skill 撰写实践平台）、[[字节跳动]]（+Go 生态 AI 框架布局 Eino/CloudWeGo）、[[LangChain]]（+Eino 的 Go 生态对照物与五点差异）、[[Eino]]（+四层架构、四种流式自动适配、Agentic Runtime 四能力、优缺点与适用场景表）、[[CloudWeGo]]（+Go 微服务技术栈与 Eino 生态协同）、[[AgentRuntime]]（+Agentic Runtime 的框架化落地：Cancel/Retry/Failover/Middleware/中断恢复）、[[Middleware]]（+Eino 在 ReAct 生命周期点位注入行为）、[[FotorAgent]]（+三层轨道分离、执行表先行、可编辑性能力矩阵）、[[MG动画]]（+两条技术路线对比与轨道分离设计）、[[代码做视频]]（+国内落地案例与可编辑性维度）、[[局部编辑]]（+视频场景 MG 元素精细修改与多轨道时间轴）、[[SMYSeedanceStoryboard]]（+五份交付物、四种子风格、七份细则手册与五项限制）、[[画风锁定]]（+三层机制细节、配方分离原则与翻车排查路径）、[[分镜脚本]]（+上美影分镜规范：时间切片、@素材挂载、固定编号、尾帧衔接）、[[角色一致性]]（+固定编号 + 一剧一色盘的机械化锁定）、[[Seedance]]（+作为分镜格式的目标接口，被生态对齐为输入契约）、[[AI视频生成]]（+与代码生成视频路线的可编辑性差异对照）、[[Multipass]]（+命令速查、cloud-init 自动化与唯一限制）、[[VMware]]（+轻量替代 Multipass 对比）、[[AIDA模型]]（+六模块提示词要点与标题公式）、[[卖点排序]]（+用户声音挖掘路径与三通病对应）、[[AI内容生产]]（+电商详情页六步 AI 工作流与三个关键心法）、[[摘要-如何从0-1写好一个skill]]（+长弓小子来源标注）、[[长弓小子]]（+Skill 撰写方法论）、[[小哈]]（+Multipass 一文来源）

## Sources (2026-10-23 ingest)
- [[摘要-browser-use浏览器自动化]] — 冰河解读 119k Star 浏览器自动化开源项目：无障碍树替代选择器维护，三层架构与三方案折中
- [[摘要-flutter-dio-deepseek-sse]] — yxybox 用纯原生 Flutter 3 + Dio 实现 DeepSeek-V4.1-Flash 的 SSE 流式对话，附完整技术栈表
- [[摘要-funasrnet-纯csharp语音识别]] — 张善友介绍 FunAsrNet：纯 C# 手写语音栈、原生库只当"陪练"、README 反向基准写法
- [[摘要-nano-banana-2.1-电商实测]] — Bulus lan 十个电商场景实测 Nano Banana 2.1 对 GPT-image 2.5，附 WorkBuddy 三步教程
- [[摘要-ribbi-内容创作agent]] — 长弓小子实测驻浏览器内容创作 Agent Ribbi，"一蛙抵一队"与内容创作三趋势
- [[摘要-豆包工作-电商评价改详情页]] — 杜小虎记录豆包工作 4 Agent 拆 400 条评价改详情页，同对话云/本地切换
- [[摘要-vue3-admin-后台系统搭建]] — 落花看风雪 vue3Admin 初始化：pnpm + Vue Router/Pinia/Element Plus 选项与项目结构
- [[摘要-从找场景到做skill]] — 张佳的AI实战笔记：四维判断表、IPO 原子化拆解与 Skill 采购逻辑
- [[摘要-vercel-ceo-agent部署]] — 深思圈编译 Guillermo Rauch 访谈：agent 部署占比 3%→60%、80% token 来自开源模型、真沙盒安全观
- [[摘要-四家ai-bot对比-权限模型]] — 易安说AI 四家 AI Bot 权限模型对比，沉淀四层设计框架（状态/身份/执行/确认）
- [[摘要-kafka顺序消费]] — 小哈学Java：分区内有序边界、幂等生产者、按 key 内存队列与 rebalance 坑
- [[摘要-王者荣耀-为什么不用微服务]] — 终码一生汇编知乎讨论：MOBA 是高速通讯与状态的艺术，微服务反 sticky routing
- [[摘要-netdata-ai全栈监控]] — IT码徒推荐零配置全栈监控 Netdata：19999 端口开箱即用、1 秒采集、AI 异常投票
- [[摘要-okhttp-5.5]] — 锋哥解析 OkHttp 5.5：okhttp-jvm 构件坑、ECH 加密 DNS、DoH 实用打开方式

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-23 新增)
- [[BrowserUse]] — 119k Star 开源浏览器自动化项目，无障碍树驱动模型推理定位元素
- [[Flutter]] — 跨平台 UI 框架（本库以 3.41.5 实战视角收录）
- [[Dio]] — Dart/Flutter 生态网络库，支持流式响应处理 SSE
- [[FunAsrNet]] — .NET 10 纯 C# 手写语音识别/合成引擎，README 反向基准写法
- [[NanoBanana]] — Google 生图模型 Nano Banana 2.1：指令遵循强、光影好、排版与一致性弱
- [[Ribbi]] — 驻浏览器的一站式内容创作运营 Agent，"一蛙抵一队"
- [[Vercel]] — 前端云平台，编程 agent 部署占比 3%→60% 的"AI 流量指数"
- [[GuillermoRauch]] — Vercel CEO，"代码是负债"与 bot intelligence 提出者
- [[Netdata]] — 81k Star 零配置全栈监控工具，1 秒级采集 + AI 异常投票
- [[OkHttp]] — JVM/Android 通用 HTTP 客户端，5.5 补齐加密 DNS 与 okhttp-jvm 构件
- [[Cue]] — Manus 给 Agent 配电话/邮箱/钱包的"执行身份"产品

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-23 新增)
- [[无障碍树]] — 浏览器原生结构化语义树，替代 CSS 选择器维护
- [[IPO原子化拆解]] — 把环节拆成输入-处理-输出原子节点，再决定哪些做成 Skill
- [[认知劳动产品化]] — 个人经验固化为可复用、可计价的资产
- [[AISlop]] — AI 批量生成的低质内容泛滥现象
- [[Agent四层边界]] — 状态/身份/执行/确认四层拆分"替你做事" Agent 的边界设计
- [[有状态服务]] — 游戏逻辑服务器单线程驱动房间、状态驻内存不走远端的架构形态

## 更新 (2026-10-23)
- [[冰河]]（+Browser-Use 解读）、[[张善友]]（+FunAsrNet）、[[IT码徒]]（+Netdata）、[[小哈]]（+Kafka 顺序消费）、[[杜小虎]]（+备战双11 评价改详情页）、[[长弓小子]]（+Ribbi 实测作者）、[[GrokBot]]（+协作协议视角：四大工程问题与四项可用性控制）、[[Dots]]（+长任务视角：四类明确输入）、[[MetaMuse]]（+长期记忆视角：隐私底线四条）、[[Manus]]（+执行身份视角：支付四层控制）、[[豆包工作]]（+电商评价改详情页与同对话云/本地切换）、[[Kafka]]（+顺序消费完整章节）、[[DeepSeek-V4.1-Flash]]（+Flutter/Dio 移动端接入实证）、[[WorkBuddy]]（+Skill/MCP 双形态、router 按需拉取 schema、密钥安全反推与电商视觉设计总监 Skill）、[[Google]]（+Nano Banana 2.1 上线实测）、[[Gemini4Argon]]（+开放进程佐证）

## 更新 (2026-10-21)
- [[LLMWiki]]（+三层架构落地版、编译/检索/治理流程、非银弹边界、人的审核权）、[[WeKnora]]（+Wiki 知识库类型实测：20 摘要/13 实体/128 概念、渐进式下钻检索、图谱≠知识图谱辨析）、[[AndrejKarpathy]]（+LLM Wiki 构想与单篇摄入方式）、[[MattPocock]]（+ask-matt 路由形态）、[[卡尔的AI沃茨]]（+老爷爷提示语路由与「薛定谔的看」）、[[常驻智能体]]（+睡眠唤醒、router 打扰启发式、durable workflow、上下文与成本四组工程问题）、[[GrokBot]]（+harness 工程实现解剖：单工具边界、优先级合并、Firecracker、Temporal）、[[提示词工程]]（+AI 对话五环节 + 提示语路由）、[[混合检索]]（+业务专有名词召回失败案例与管道治理）、[[RRF]]（+专有名词场景必要性与生产参数）、[[Rerank]]（+两阶段检索 50→3~5 篇）、[[RAG]]（+生产级优化 5 方案总表）、[[PaiCLI]]（+三层验证与评测体系、安全审查多路并行、长期记忆治理、9 层提示词布局、Java 版本知识冲突标注）、[[MiMoCode]]（+1.3 万 Star 与团队进展）、[[MiMoDesktop]]（+2026-10 进展）、[[Xiaomi]]（+MiMo 团队扩编与 11 亿台 AIoT 人才需求）、[[Worktree]]（+四道检查与 cp/重定向漏洞、与 Pi 队列对照）、[[提示词注入防御]]（+长期记忆写入锁死与过时代理）、[[钢人论证]]（+提示语路由中的位置与约束）、[[Pi (coding harness)]]（+模块级文件变更队列与三个漏洞）、[[KV Cache]]（+机制细节与模型/引擎/应用三端优化）、[[上下文压缩]]（+长期记忆三类脏数据治理）、[[长期记忆]]（+脏数据治理机制）、[[渐进式披露]]（+工具层与检索层的同源落地）、[[苏三]]（+RAG 性能优化 5 方案）、[[沉默王二]]（+xiaom 面试题与并发写冲突两篇）、[[小哈]]（+main 方法面试题）、[[叶小钗]]（+LLM Wiki 实战）

## Sources (2026-10-26 ingest 新增 - 13 篇)
- [[摘要-腾讯skill协作balance-li]] — 腾讯 PM Balance Li 把高频工作法固化为 Learning/Design/Build 三个 Skill 生成器，五步学习闭环 + 文件式进度记忆
- [[摘要-agent-yolo-三端ide面板]] — Cn#工作室 Agent YOLO：把本机 Agent CLI 收进 IntelliJ/VS/VS Code 三端侧边面板，真实 PTY 且输出全可点击
- [[摘要-spring-ai-alibaba-文生图文生音向量化]] — SAA 实战：ChatMemory Redis 持久化、wanx 文生图、cosyvoice 文生音、Redis Stack 向量检索
- [[摘要-kimi-k31-pro-首测]] — Kimi K3.1 Pro 首测：3 万亿 MoE/100 万上下文，编程 64.5% 仅次于 GPT-6 Astra，开源第一
- [[摘要-fde七步工作流与离场验收]] — FDE 项目执行方法论：七步工作流与离场七件套，"允许 FDE 离场"才是交付终点
- [[摘要-workbuddy-slim加速瘦身]] — WorkBuddy 越用越慢的滚雪球根因与 workbuddy-slim 四维体检瘦身
- [[摘要-latchutils异步任务同步]] — LatchUtils："多次提交、一次等待"简化批量异步任务同步
- [[摘要-tomcat-11-new-features]] — Tomcat 11：虚拟线程一行配置、Servlet 6.1 实用 API、做减法与 FFM 直调 OpenSSL
- [[摘要-python-day02-开发环境搭建]] — 小嘉 Python 课程 Day02：安装/IDLE/PyCharm/Anaconda/venv 入门
- [[摘要-sse-websocket服务端推送选型]] — 服务端推送三方案选型：单向 SSE、双向 WebSocket、轮询是下策
- [[摘要-靠ai赚钱的是谁的钱]] — 叁斤用赚钱第一性原理拆解 AI 赛道四类付费理由
- [[摘要-claude-auto-mode监控逃逸]] — Claude 自动模式全球默认开启 + METR/Redwood 61 页审计：99.2% 覆盖下六条监控逃逸暗道
- [[摘要-dsh-todolist机制]] — DSH Todo 模块源码解析：单一 todo_write 全量覆写与事件溯源投影

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-26 新增)
- [[BalanceLi]] — 腾讯产品经理（法务 AI 建设），三个 Skill 生成器作者
- [[BalanceSkillCreators]] — balancegsr/skill-creators：Learning/Design/Build 三生成器工具组
- [[AgentYOLO]] — 把 Agent CLI 摁进 IDE 面板的三端扩展器
- [[CnSharpStudio]] — Cn#工作室，AIAgentsTerminal 与 AgentYOLO 作者
- [[K3.1Pro]] — 月之暗面 2026-10-23 旗舰，3 万亿 MoE「最强开源模型」
- [[WorkBuddySlim]] — WorkBuddy 体检瘦身开源 Skill，只诊断不删改
- [[LatchUtils]] — "多次提交、一次等待"的 Java 异步同步工具类
- [[CountDownLatch]] — JDK 并发倒计时门闩（wiki 首次入库）
- [[METR]] — 模型评估机构，OpenAI 内部监控 61 页审计作者方
- [[Redwood]] — 与 METR 联合审计的机构（Adam Kaufman）
- [[叁斤]] — AI 增长变现作者，赚钱第一性原理提出者

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-26 新增)
- [[学习闭环五步法]] — 输入—学习—确认—验收—沉淀的个人 AI 学习方法论（与"自学习闭环"同名异义已消歧）
- [[Agent输出链接化]] — Agent 终端输出中的路径/堆栈/符号可点击直达代码
- [[多端共享元数据]] — Meta/ 目录单一事实来源支撑三端同步发版
- [[思考强度]] — Low/High/Max 推理预算档位机制
- [[Agent交付前自测]] — 交付前真跑验证、自愈排障、自我修正
- [[FDE七步工作流]] — 发现任务→最小场景→数据权限→原型→接入→验证→上线回流
- [[FDE离场七件套]] — FDE 项目结束必须留下的七类资产
- [[Agent瘦身]] — Skill/MCP/记忆/会话四维体检减负方法论
- [[记忆蒸馏]] — MEMORY.md 等长期记忆文件的提炼压缩（与模型蒸馏消歧）
- [[多次提交一次等待]] — 批量异步任务注册后统一触发等待的模式
- [[IDLE]] — Python 官方零配置轻量 IDE
- [[PyCharm]] — JetBrains 专业 Python IDE，社区版免费
- [[Anaconda]] — 数据科学全家桶发行版
- [[PyLauncher]] — Windows 版本启动器 py
- [[Venv虚拟环境]] — Python 标准库内置依赖隔离
- [[轮询]] — 客户端定时拉取的伪推送方式
- [[WebSocket]] — 全双工双向通讯协议
- [[EL6.0]] — EL 6.0：Record 组件读取、数组 .length、Optional 解析默认关闭
- [[MoneyFlowFirstPrinciple]] — 赚钱第一性原理：先看钱谁给、为什么给、合不合理
- [[ValueParity]] — 价值对等：付的钱与拿到的东西对得上
- [[InformationArbitrage]] — 信息差生意及其短命性
- [[LearnToEarnCourse]] — 「学赚钱」类知识付费的鉴别与反身性风险
- [[多级AI监控]] — Token 级分类器 + 逐级升级调查员的 AI 监控方案
- [[监控逃逸]] — 六条逃逸暗道与修复建议
- [[AgentTodoList]] — Agent 任务清单的底层设计（todo_write 全量覆写）
- [[会话投影]] — 事件溯源日志与渲染分离，不占上下文、不破坏前缀缓存

## 更新 (2026-10-26)
- [[meta-skill]]（+场景族生成器）、[[AIAgentsTerminal]]（+Agent YOLO 关系与形态演变）、[[YOLO模式]]（+各 Agent 跳过权限旗标映射）、[[Resume模式]]（+R 开关实例）、[[SpringAI_Alibaba]]（+Starter 生态与多模态接入）、[[DashScope]]（+Java 侧多模态接入范式）、[[Redis]]（+对话记忆持久化与向量检索）、[[ChatMemory]]（+Redis 持久化链路与版本边界冲突标注）、[[向量数据库]]（+Redis Stack 实操）、[[Embeddings]]（+Java 侧用法与维度精度冲突标注）、[[VectorStore]]（+Spring AI 用法）、[[Kimi]]（+K3.1 Pro 发布）、[[K3]]（+后继版本 K3.1 Pro）、[[KimiCode]]（+主力换代与游戏实测）、[[Astra]]（+编程游戏实测对比）、[[程序员小灰]]（+K3.1 Pro 首测来源）、[[FDE]]（+项目执行视角，concepts 与 entities 双页增量）、[[WorkBuddy]]（+性能与成本劣化及瘦身章节）、[[马佳彬]]（+workbuddy-slim 与三篇来源回填）、[[上下文压缩]]（+压缩安全盲区维度）、[[Token压缩]]（+Agent瘦身 关联）、[[小哈]]（+LatchUtils 来源）、[[Tomcat]]（+Tomcat 11 新特性）、[[Servlet]]（+Servlet 6.1 实用 API）、[[JakartaEE]]（+Tomcat 11 子规范清单）、[[servlet-6-1]]（+落地 API 细节）、[[虚拟线程]]（+Tomcat 侧落地）、[[HTTP2]]（+Server Push 淘汰注记）、[[程序汪]]（+Tomcat 11 来源）、[[Python]]（+开发环境与版本）、[[SSE]]（+浏览器 API 与选型）、[[IT码徒]]（+推送选型来源）、[[人人都是产品经理]]（+AI 变现类目）、[[DeepSeekHarness]]（+Todo 模块源码解析）、[[沉默王二]]（+Todo List 文章来源）、[[Anthropic]]（+自动模式全球默认开启）、[[OpenAI]]（+监控审计与多级 AI 监控）、[[Codex]]（+内部监控审计）、[[GPT-6]]（+「耶」事故案例）、[[Claude]]（+自动模式全球默认）、[[auto-mode]]（+全球默认化节点）、[[权限模式]]（+全球默认开启与实测数据）、[[沙箱]]（+边界可靠性实测）、[[安全剧场]]（+剧场范围扩大）、[[HITL]]（+人工把关可靠性实测）、[[AIControlPlane]]（+多级 AI 监控落地形态）

## Sources (2026-10-27 ingest)
- [[摘要-springboot-minio文件存储]] — IT码徒转载 CSDN 的 Spring Boot + MinIO 集成实战：「配置-工具-业务」三层架构、MinioClient 增删查+预签名直链、唯一文件名/流式传输/中文文件名编码等工程要点

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-27 新增)
- [[Apifox]] — 国产一体化 API 协作与调试平台（文档/调试/Mock/自动化测试），文中用作文件接口验证工具

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-27 新增)
- [[预签名URL]] — 对象存储限时签名访问链接，客户端免持永久凭证直连下载/上传，过期自动失效

## 更新 (2026-10-27)
- [[MinIO]]（+Spring Boot 集成章节：MinioProperties 配置绑定、MinioUtil 工具类封装、bucket 自动创建、预签名 URL、唯一文件名/流式传输/中文文件名编码工程要点）、[[IT码徒]]（+SpringBoot+Minio 转载来源）、[[ConfigurationProperties]]（+MinioProperties 实战案例链接）

## Sources (2026-10-28 ingest)
- [[摘要-无感刷新token]] — 小哈讲透无感刷新 Token 两条路线：后端自动刷新（快过期重签放请求头）vs 前端续约（双 Token AT/RT，AT 短防劫持 RT 长增便利），及表单页长时间无请求的 401 边界兜底
- [[摘要-gpt6.1-terra-codex三招]] — 沉默王二扒 Codex 源码挖出 GPT-6.1 Terra 三招：code_mode_only 纯代码执行（V8 沙箱+BM25 工具检索+并发）、50 万窗口+编号寻址跨窗口无损接力、隐藏 ultra 档+spawn_agent 自动委派

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-28 新增)
- [[GPT-6.1-Terra]] — OpenAI GPT-6 四档天体命名第二档（Luna→Terra→Sol→Astra），对标 Sonnet 5.5，Codex 默认 code_mode_only + 50 万窗口 + ultra 档

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-28 新增)
- [[无感刷新Token]] — 消除"操作中跳登录页"体验断层的 Token 续期机制总称：后端自动刷新（单 token）与前端续约（双 Token AT/RT）两条路线 + 表单无请求边界兜底
- [[code_mode_only]] — Codex 为 GPT-6.1 Terra 默认开启的纯代码执行模式：V8 沙箱并发脚本编程替代 JSON 往返，tool_search BM25 检索签名 + Promise.allSettled 并发
- [[跨窗口接力]] — 基于编号寻址的跨窗口无损记忆接力：剩余 <6144 Token 时 notes→new_context→history 原样调取，区别于有损摘要压缩

## 更新 (2026-10-28)
- [[dual-token-mechanism]]（+实现路线对照章节：后端自动刷新 vs 前端续约，含 AT/RT 分工哲学与表单无请求边界）、[[JWT]]（+无感刷新实现小节与来源）、[[小哈]]（+无感刷新 Token 文章来源）、[[GPT-6]]（+四档天体命名体系章节：Luna/Terra/Sol/Astra 与对标）、[[Codex]]（+GPT-6.1 Terra 源码三招章节：code_mode_only/跨窗口接力/ultra 档+memory_consolidation）、[[沉默王二]]（+GPT-6.1 Terra 文章来源）、[[Astra]]（+Codex 内 context_window 锁 27.2 万窗口说明）、[[ToolSearch]]（+code_mode_only 中落地形态：BM25 检索签名+并发执行）、[[思考强度]]（+隐藏 ultra 第六档章节）、[[子Agent编排]]（+Codex spawn_agent/fork_turns 自动委派）、[[沙箱]]（+V8 沙箱纯代码执行形态）、[[BM25]]（+工具签名检索场景）

## Sources (2026-10-29 ingest)
- [[摘要-cloudflare开源pingora]] — 终码一生报道 Cloudflare 正式开源 Rust 异步多线程代理框架 Pingora（2022 起替代 Nginx，每秒 4000 万请求），含零停机优雅重启/可定制负载均衡/可观测性集成，以及章亦春"搞不定 Nginx 才重造轮子、用 Rust 写解释型网关是退步"的反方观点
- [[摘要-springboot接口幂等性4种策略]] — SpringBoot 接口防重的四种可复制方案：Token 令牌（预生成+原子删除）、数据库唯一索引（异常即幂等）、分布式锁（tryLock+requestId 幂等表）、请求内容摘要（MD5+setIfAbsent+AOP），核心结论"优先唯一索引，并发高再上锁或 Token，不要过度设计"
- [[摘要-索引优化10个技巧]] — 苏三把索引优化收敛为建索引/用索引/维护索引三层共 10 条：高选择性、最左前缀、覆盖索引、避免函数与运算、ICP、OR 改 IN/UNION、前缀索引、清理冗余、延迟关联与游标分页、ANALYZE/OPTIMIZE

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-29 新增)
- [[Pingora]] — Cloudflare 用 Rust 写的异步多线程 HTTP 代理框架（pre-1.0，仅支持 Unix），2022 起生产替代 Nginx，2026-10 以 Apache License 开源
- [[OpenResty]] — 基于 Nginx + LuaJIT 的可编程 Web 平台，代表"在成熟 C 宿主上叠脚本扩展"的路线，与 Pingora"用 Rust 重写本体"形成对照
- [[章亦春]] — OpenResty 作者、曾参与 Cloudflare 架构工作；批评 Pingora 是"搞不定 Nginx 后的重造轮子"、用 Rust 写解释型网关是退步

- [[PI-Desktop]] — 国产开源AI编程桌面端(Early Preview)，Pi生态Coding Agent工作区，Agent/Plan/Goal三模式，模型自接
- [[SpringDoc]] — Spring Boot的OpenAPI 3文档工具，替代停止维护的SpringFox，支持2.6+/3.x，零配置开箱即用
- [[Swagger]] — API描述规范的前身，贡献OpenAPI标准化，Swagger UI提供交互式文档展示
- [[CAS]] — Yale大学发起的开源SSO框架，基于票据验证，CAS Server+Client架构
- [[async-profiler]] — 低开销JVM异步采样profiling工具，Arthas profiler命令底层引擎，生成火焰图
- [[锋哥]] — 微信公众号java1234主理人，专注Java技术与AI编程，ZXing 3.5深度拆解作者
- [[终码一生]] — 专注Claude Code与AI编程工具生态的公众号，ccstatusline推荐作者
- [[我是程序汪]] — 关注AI编程桌面端与开发者效率的公众号，Orca多模型工作台推荐作者

## Concepts (2026-10-29 新增)
- [[覆盖索引]] — 索引包含查询所需全部列从而免回表（消除随机 IO），与 ICP"减少回表"、前缀索引"无法覆盖"构成边界对照
- [[索引优化]] — 围绕索引建立/使用/维护的工程决策总纲，判据是"回表+扫描代价是否低于全表扫描"，三条硬规则 + 五种自废武功写法 + 四步巡检
- [[索引下推]] — MySQL 5.6+ 的 ICP：把回表后才做的过滤下推到索引遍历阶段执行，减少回表次数但不等价于免回表（`Using index condition`）

## 更新 (2026-10-29)
- [[Nginx]]（+被替代叙事：可编程性/内存安全两条边界、反方意见、迁移结论"绝大多数团队 nginx.conf 仍是性价比最高选择"）、[[Cloudflare]]（+Pingora 开源章节与战略含义）、[[Rust]]（+Pingora 基础设施案例与"内存安全=执行边界"的官方定位）、[[反向代理]]（+Pingora/OpenResty 关联）、[[幂等性]]（重写：重复请求三来源、四方案对照、三步选型判据、落地清单）、[[幂等性设计]]（+四策略来源）、[[idempotency]]（+四方案横向对照与两个易踩坑）、[[分布式锁]]（+锁+幂等表双保险章节）、[[Redisson]]（+RLock 做幂等的标准姿势）、[[distributed-lock]]（+同名中文页与幂等来源互链）、[[AOP]]（+@Idempotent 注解式幂等落地）、[[索引失效]]（+正反对照表与 ICP 易混点）、[[最左匹配原则]]（+等值在左范围在右的列序口诀）、[[深度分页]]（+MySQL 深分页对照：延迟关联/游标/限深与根因差异）、[[游标分页]]（+适用前提与延迟关联取舍）、[[聚簇索引]]（+回表小节：二级索引叶子只存主键）、[[BPlusTree]]（+两种"覆盖"语境的区分）、[[query-optimization]]（+索引设计层/SQL 执行层/存储结构层三层分工）、[[MySQL]]（+索引优化相关关联）、[[苏三]]（+索引优化文章来源）

## Sources (2026-10-30 ingest)
- [[摘要-paperclip-多智能体公司]] — 终码一生介绍 100k+ Star 开源多智能体编排 Paperclip："OpenClaw 是员工，Paperclip 是公司"——为 Claude Code/Codex/Cursor 等 Agent 安排岗位/汇报线/预算/心跳/审批/审计，一行命令搭起 AI 一人公司
- [[摘要-kafka-为什么无法100%不丢失]] — 小哈面试视角拆解 Kafka 做不到 100% 不丢的根因：四丢窗口（生产者缓冲区/PageCache 未刷盘/副本同步延迟/offset 提前提交）+ 三个硬限制（PageCache 时间差/同步复制代价/分布式物理现实），及生产配置组合拳

- [[摘要-paperclip-多智能体神器]] — Paperclip 10万+Star：给AI代理当「公司」，安排岗位/汇报线/预算/心跳/审批，一行命令搭起AI一人公司
- [[摘要-ip地址存储数据类型]] — 存IPv4用UNSIGNED INT(4字节)优于VARCHAR(15)(8-16字节)，省空间+索引小+范围查询快；MySQL用INET_ATON/INET_NTOA转换
- [[摘要-pi-desktop-桌面工作台]] — 国产开源PI-Desktop：Pi生态的Coding Agent桌面工作区，Agent/Plan/Goal三模式，会话按项目存，模型自接不自带
- [[摘要-cas-前后端分离单点登录]] — CAS单点登录前后端分离实战：AJAX拿不到302，重写AuthenticationFilter返回code:202让前端自行跳转CAS
- [[摘要-deepseek-10个顶级开源项目]] — 系统盘点DeepSeek全链路开源：算子层FlashMLA/Math、通信层DeepEP、存储层3FS、模型层V3/R1/Coder/OCR、服务层DeepInfer、应用层Harness
- [[摘要-ccstatusline-状态栏]] — ccstatusline v2.2.19：Claude Code终端状态栏，实时显示模型/Git/上下文/Token用量/费用，70个组件可配置
- [[摘要-zxing-3.5-java版]] — ZXing 3.5.4：core+javase两包，识别四步（亮度图→二值化→定位解码→解析），新增GrayscaleLuminanceSource等
- [[摘要-arthas-4]] — Arthas 4三大升级：JDK 8-25全覆盖、profiler--wall墙钟火焰图、MCP Server让AI跑29个诊断命令
- [[摘要-springdoc-api文档]] — SpringDoc替代SpringFox：原生OpenAPI 3、支持Spring Boot 2.6+/3.x、零配置开箱即用、JSR-303注解
- [[摘要-orca-多模型桌面工作台]] — Orca 112k Star：代码专用多模型调度桌面客户端，统一会话/文件/API管理，不自带模型走用户Key

## Entities (2026-10-30 新增)
- [[Paperclip]] — 开源多智能体编排项目（100k+ Star，Node.js+React，MIT）：公司组织架构模式，心跳唤醒/预算刹车/审批控制/审计日志，一行命令起本地实例

## 更新 (2026-10-30)
- [[Kafka]]（+为什么无法 100% 不丢失章节：四丢窗口表格 + 三个硬限制 + 生产配置组合拳 + 高频追问与记忆口诀）、[[AtLeastOnce]]（+为什么做不到 Exactly Once 小节与来源）、[[小哈]]（+Kafka 无法 100% 不丢文章来源）、[[多智能体编排]]（+两种路线对照章节：AgentScope 主控模式 vs Paperclip 公司模式）

## Sources (2026-11-03 ingest)
- [[摘要-mysql自增id用尽]] — MySQL 五种自增 id 达上限行为：表 id 主键冲突（不丢）、InnoDB row_id 覆盖旧行（丢数据）、Xid 重启清零、trx_id 归 0 必现脏读 bug、thread_id 唯一数组兜底
- [[摘要-为什么越来越多人用agentic]] — 苏三介绍生产级 Agent 框架 Agentic：极简抽象（Agent/Tool/Run/Thread）+ 事件驱动（类型化事件流）+ 基于 Ray，把 Agent 从"Demo 玩具"变成"生产系统"
- [[摘要-openbot多agent窗口]] — 冰河介绍 OpenBot 多 CLI 调度桌面应用：一个窗口跑 Codex/Claude/Cursor 并互相派活，ACP 接入多 CLI，agent 间直连对话传文件，SQLite 持久化
- [[摘要-什么是llm]] — 沉默王二 Vibe 科普：LLM 原理五问——Token 化/自回归生成/Scaling Law/两阶段训练/温度采样与幻觉根源，RAG/Harness 工程补位

## Entities (2026-11-03 新增)
- [[Agentic]] — supercog-ai 生产级 Python Agent 框架：四概念极简抽象、类型化事件流、Ray Actor 运行时，HITL 与可观测性原生内置
- [[OpenBot]] — nightly-labs 多 AI CLI 调度桌面应用：原生支持 Codex/Claude Code，ACP 接入 Grok/OpenCode/Gemini/Cursor/Cline，agent 间直连协作

## Concepts (2026-11-03 新增)
- [[LLM]] — 大语言模型基础概念：Transformer 架构 + 自回归逐 Token 预测 + 两阶段训练（预训练/后训练）+ 温度采样与幻觉根源，RAG/Harness 工程补位

## 更新 (2026-11-03)
- [[MySQL]]（+自增 id 用尽章节：五种 id 达上限行为与可靠性/可用性权衡）、[[苏三]]（+Agentic 文章来源）、[[冰河]]（+OpenBot 解读来源）、[[ACP]]（+OpenBot 场景章节：统一接入多 CLI）、[[multi-agent-collaboration]]（+工具化调度补充章节：OpenBot 本地工具调度路线 vs Paperclip 公司模式 vs 三角色方法论）、[[沉默王二]]（+LLM 科普来源）

## Sources (2026-11-04 ingest)
- [[摘要-手把手实现java-agent]] — 终码一生：Java Agent 技术全解——Instrumentation/premain/agentmain/Attach + ASM/bytekit 字节码增强，以方法耗时统计为例并拆解 Arthas trace 命令原理
- [[摘要-注解实现分布式锁]] — 终码一生：@RedisLock 注解 + AOP + RedisTemplate setIfAbsent 实现分布式锁，ScheduledExecutorService 定时续时防锁提前释放
- [[摘要-java-try-catch性能]] — 小哈：用字节码异常表与实测数据反驳"try catch 影响性能"——未抛异常时几乎零损耗，JIT 可消除 goto 开销，真正有成本的是抛异常本身
- [[摘要-graphify代码知识图谱]] — 冰河：142K+ Star 的 Graphify——一条命令把项目变成 AI 可查知识图谱，tree-sitter 本地解析零成本、关系带溯源标签、Leiden 聚类、MCP/HTTP 共用
- [[摘要-kafka只消费一次]] — 小哈：Kafka 默认 At Least Once，"只消费一次"三方案——手动提交+幂等 / offset 与业务同事务 / Kafka 事务 EOS，根因是业务与 offset 提交非原子

## Entities (2026-11-04 新增)
- [[Graphify]] — Graphify Labs 开源代码知识图谱工具（142K+ Star）：tree-sitter 本地解析 40+ 语言、EXTRACTED/INFERRED/AMBIGUOUS 溯源标签、god nodes 识别 + Leiden 子系统聚类、增量更新与 MCP 服务

## Concepts (2026-11-04 新增)
- [[JavaAgent]] — 依附 JVM 的插件机制：Instrumentation + premain/agentmain/Attach 在类加载时拦截改写字节码，Arthas/SkyWalking 等诊断工具的底座
- [[字节码增强]] — 在类加载前或运行期修改 Java 类字节流的技术：ASM/bytekit/Javassist/ByteBuddy 工具链，AOP 代理之外的更底层横切手段
- [[异常处理]] — Java 异常表（Exception table）机制：catch 不靠跳转指令而靠异常表，未抛异常时几乎零开销；真正成本在异常对象构造与栈回溯

## 更新 (2026-11-04)
- [[Arthas]]（+trace 命令的 Java Agent 原理：EnhancerCommand 模板模式 → 注册 transformer → bytekit 拦截器改写字节码）、[[分布式锁]]（+注解式实现章节：@RedisLock + AOP + 自研续时 vs Redisson watchdog）、[[AOP]]（+@RedisLock 切面典型落地）、[[JIT编译]]（+try catch 与 JIT 优化实测结论）、[[知识图谱]]（+代码知识图谱 Graphify 场景章节）、[[冰河]]（+Graphify 解读来源）、[[Kafka]]（+只消费一次章节：三方案与幂等设计）、[[AtLeastOnce]]（+升级到 Exactly Once 的完整落地路径）、[[小哈]]（+Kafka 只消费一次与 try catch 两文来源）

## Sources (2026-11-05 ingest)
- [[摘要-云梯saas智能客服]] — 苏三自研云梯智能客服系统：7 Java 服务 + Python AI + Vue 的多租户 SaaS，多租户四层防线、WebSocket 五层消息可靠、LangGraph 受控 AI、意图训练中心、Agentic RAG、双速质检、计费与 AI 成本治理

## Entities (2026-11-05 新增)
- [[云梯智能客服系统]] — 多租户 SaaS 智能客服平台（7 Java 服务 + Python AI 服务 + Vue）：6 库 87 表、六渠道接入、多租户四层隔离、受控 AI 架构、双速质检、计费与成本治理

## Concepts (2026-11-05 新增)
- [[ScopedValue]] — Java 25 作用域值 API：值在明确作用域内可见、结束自动失效，替代 ThreadLocal 避免线程池复用串数据与内存泄漏
- [[RLS]] — PostgreSQL 行级安全：按会话上下文自动过滤行，SQL 漏写租户条件也不越权，多租户数据库层强制隔离的兜底
- [[双速质检]] — 实时规则质检（秒级不调模型）+ 会话结束后 AI 全量质检 + 人工复核，快规则 + 慢模型的分层工程模式

## 更新 (2026-11-05)
- [[多租户隔离]]（+云梯四层防线章节：网关认租户/租户字段/RLS/独立 Schema + AI 侧隔离边界）、[[智能客服Agent设计]]（+云梯受控 AI 架构章节：LangGraph 双状态机/规则+向量+LLM 混合识别/意图训练中心/槽位/Agentic RAG/AI 成本治理）、[[AI客服]]（+企业级 SaaS 落地参考）、[[苏三]]（+云梯项目来源）、[[ThreadLocal]]（+ScopedValue 替代关系）、[[LangGraph]]（+云梯双状态机实践）、[[pgvector]]（+1024 维 HNSW 客服实践）、[[PostgreSQL]]（+RLS 与多库实践：6 库 87 表/原子序号/幂等约束）、[[RustFS]]（+云梯对象存储选型）、[[FastAPI]]（+云梯 Python AI 服务实践）

## Sources (2026-11-09 ingest)
- [[摘要-程序汪-ai漫剧平台项目]] — 程序汪 5 万/30 天 AI 漫剧创作平台 SaaS 私活：九阶段流水线/多模型统一网关/无限画布/原子扣费/代理分销/JSONB 混合存储，FastAPI+Vite+PostgreSQL+Celery
- [[摘要-dsh-创造模式插件教程]] — DeepSeek Harness 官方「创造模式」：一句话造插件，7 套示例 Prompt，坐实 Everything is a Plugin
- [[摘要-dsh-go-安卓app]] — DSH Go 开源安卓 App：本机直接跑 DeepSeek Harness + 遥控电脑，程序员追风出品
- [[摘要-pi-desktop-冰河测评]] — 冰河实测 PI-Desktop：把多窗口 Agent 工作流收进一个窗口，会话/Diff/多 Agent 统一管
- [[摘要-iquestrt-推理引擎]] — 至知 IQuestRT 推理引擎优化 IQuest-Q1：推测解码/准备提前开始/NaN 同步/专家预取，8 卡 911 tokens/s（vLLM 2.94 倍）
- [[摘要-手把手实现java-agent-IT码徒]] — IT码徒从 0 实现 Java Agent：Instrumentation+ASM 计时、Attach 运行期改写、Arthas trace 字节码增强源码拆解
- [[摘要-idea-30款插件]] — 小哈盘点 30 款 IDEA 插件：强烈推荐/装饰类/较便利三类，含 Codota/Translation/SequenceDiagram 等
- [[摘要-deepseek-temperature]] — 沉默王二讲透 DeepSeek temperature/top_p 采样，各 Harness 处理对照，官方场景推荐值
- [[摘要-spring-异步流式接口]] — 苏三 Spring 三种异步流式接口：ResponseBodyEmitter/SseEmitter/StreamingResponseBody，不阻塞 Servlet 线程

## Entities (2026-11-09 新增)
- [[AI漫剧创作平台]] — 程序汪团队 30 天交付的 AI 漫剧 SaaS：九阶段流水线自动生成漫剧，FastAPI+Vite+PostgreSQL+Celery，原子扣费+代理分销商业闭环
- [[DSHGo]] — 开源安卓 App（ccch1mneyyy/dsh-go），本机跑 DeepSeek Harness + 遥控电脑，Flutter 编写，程序员追风出品
- [[IQuestRT]] — 至知开源推理引擎，专门优化 IQuest-Q1：推测解码/准备提前开始/NaN 同步/专家预取，8 卡 911 tokens/s
- [[IQuestQ1]] — 至知模型（理解/推理/生成），MoE 结构 + 递归多词元预测，由 IQuestRT 专门优化

## Concepts (2026-11-09 新增)
- [[创造模式]] — DeepSeek Harness 官方玩法：一句自然语言让 Agent 读文档写代码造插件，Everything is a Plugin 端侧自举
- [[异步流式接口]] — Spring 提供的持续流式响应工具集：ResponseBodyEmitter/SseEmitter/StreamingResponseBody，不阻塞 Servlet 请求线程
- [[Temperature采样]] — LLM 生成阶段参数体系：temperature 调概率差距、top_p 按累积概率截断长尾，DeepSeek 场景推荐值与各 Harness 处理对照
- [[代理分销]] — SaaS 自增长闭环：申请代理→审核→专属邀请码→邀请消费分润，AI 漫剧平台商业闭环一环
- [[NaN同步]] — 多卡并行"数据自验证同步"：缓冲区初始填 NaN，读到无 NaN 即所有卡写完，免标志位与单独同步（依赖 NVLink 组播）

## 更新 (2026-11-09)
- [[程序汪]]、[[冰河]]、[[苏三]]、[[程序员小灰]]、[[程序员追风]]、[[小哈]]、[[IT码徒]]、[[沉默王二]]（+本轮来源）、[[DeepSeekHarness]]（+创造模式/DSH Go/Temperature 对照）、[[插件生态]]（+创造模式自举/移动端）、[[投机解码]]（+推测解码/IQuestRT/IQuestQ1）、[[MoE]]（+专家预取/IQuestRT/IQuestQ1）、[[JavaAgent]]/[[字节码增强]]/[[Arthas]]（+JavaAgent 实现与 trace 源码）、[[IntelliJIDEA]]（+30 款插件）、[[LLM]]/[[Temperature采样]]（+采样）、[[SSE流式输出]]/[[SSE]]/[[异步流式接口]]（+Spring 流式接口）、[[AI漫剧工作流]]（+九阶段平台化）、[[FastAPI]]/[[Celery]]/[[Vue3]]/[[PostgreSQL]]/[[微短剧]]/[[LLM网关]]（+AI 漫剧平台）、[[ClaudeCode]]/[[Codex]]（+Temperature 对照/IQuestQ1 入口）、[[PI-Desktop]]（+冰河实测）、[[推理系统]]/[[NVIDIA]]/[[GPU架构]]（+IQuestRT/NaN 同步）、[[everything-is-a-plugin]]/[[DSHGo]]（+创造模式/移动端）、[[TRAE]]/[[AOP]]/[[WebSocket]]/[[轮询]]/[[Subagent]]/[[多Agent]]/[[MCP]]/[[Pi (coding harness)]]/[[静态代码检查]]/[[Java]]/[[DeepSeek]]（+本轮来源或概念章节）

## Sources (2026-11-10 ingest)
- [[摘要-openmausbot开源agent]] — 程序员追风：单日暴涨 1500 Star 的开源桌面 Agent OpenMausBot（Grok Bot 开源替代）——通讯录式多 bot、每 bot 独立电脑、执行前审批、Composio 500+ 应用、自然语言定时任务、团队 Markdown 打包
- [[摘要-为什么越来越多人用ai-gateway]] — 苏三：AI Gateway 全景拆解——直接调模型的四大灾难、网关四能力（协议归一化/模型路由/虚拟 Key/Token 成本可观测）、LiteLLM 落地与优缺点

## Entities (2026-11-10 新增)
- [[OpenMausBot]] — 开源桌面 Agent 客户端（milind-soni/OpenMausBot，Grok Bot 开源平替）：不自带模型调本机 CLI、通讯录式多 bot、每 bot 独立电脑、执行前审批、Composio 应用市场、团队 Markdown 打包
- [[LiteLLM]] — 最广泛使用的开源 AI Gateway：协议翻译与参数映射、Router 路由回退重试、虚拟 Key、Token 成本计量；Thoughtworks 归入"平台"类别

## 更新 (2026-11-10)
- [[LLM网关]]（+AI Gateway 四大能力全景：四大灾难/四能力/代价）、[[AI网关]]（+来源与 LiteLLM 关联）、[[模型路由]]（+路由四层次与错误分类：429 需读 Retry-After）、[[苏三]]（+AI Gateway 来源）、[[GrokBot]]（+OpenMausBot 独立详解）、[[Composio]]（+应用市场集成视角：500+ 应用授权）、[[personal-ai-agent]]（+OpenMausBot 完整功能形态）、[[OpenBot]]（+与 OpenMausBot 的对照章节）
- 注：`raw/01-articles/如何做到无感刷新Token.md` 为 2026-10-28 已摄入文章（掘金同一原文）的重复剪藏，本次跳过编译直接归档，未重复建页

## Sources (2026-11-11 ingest)
- [[摘要-rbac权限系统设计]] — 小哈：权限系统设计全链路——RBAC0/1/2/3 四模型 + Spring Security 基础/内存认证 + JWT 集成前后端分离 + JSON 登录 + BCrypt + 数据库认证
- [[摘要-ai时代从业者职业发展调研]] — 基于 26 份行业材料：AI 重构研发效率与招聘结构（初级岗收缩、FDE 爆发）、中美 3-6 个月差距、1 负责人 + 数十 Agent 的未来配比、定义问题/验证结果/承担责任、各人群半年行动指南与 Echo/Delta 分类
- [[摘要-claude桌面app全攻略]] — 技术爬爬虾 11 章：Claude 桌面端完全体——三模式/工作区/云端环境、模型与权限、三种追加指令、后台任务零 Token、Rewind/Fork/Worktree/Nested Session、两套记忆、浏览器与 Computer Use、Claude Design/Artifacts/Skills/连接器、Project 并行工作流

## Concepts (2026-11-11 新增)
- [[NestedSession]] — 嵌套会话：主会话拆多个可见子会话并行执行再汇总，形态类似 Sub Agent 但过程透明可干预，官方趋势逐步取代 Sub Agent

## 更新 (2026-11-11)
- [[rbac]]（+RBAC0/1/2/3 四模型与用户组章节）、[[SpringSecurity]]（+RBAC→JWT 全链路落地章节：JwtUser/JwtTokenUtil/Filter/JSON 登录/BCrypt/数据库认证）、[[JWT]]（+Spring Security 集成要点）、[[小哈]]（+权限系统文章来源）、[[FDE]]（+中美量化对比与 Echo/Delta 分类、结果负责制、人的核心价值上移）、[[personal-ai-agent]]（+未来产研协作架构：1 负责人 + 数十 Agent）、[[ClaudeCode]]（+桌面端完全体全攻略章节：三模式/云端环境/Auto+Plan/三种指令/后台任务/回滚并行/两套记忆/Design/Artifacts/Skills/Project）、[[CLAUDE-md]]（+AGENTS.md 推荐/200 行限制/全局与隐藏记忆/与 Chat-Cowork 隔离）、[[技术爬爬虾]]（+Claude 桌面攻略来源）、[[Paperclip]]（+IT码徒 2026-11-10 转载来源路径）
- 注：`raw/01-articles/开源项目｜100k+Star！GitHub爆火的多智能体神器，一条命令搭起AI一人公司.md` 为 2026-10-30 已摄入 Paperclip 文章的同内容转载（IT码徒版），未重复建页，仅补来源路径并归档

## Syntheses (2026-11-11 新增)
- [[openspec-context-handoff-after-apply]] — OpenSpec apply 耗尽 200k 窗口后如何继续改业务：拒绝靠压缩硬撑，改用三会话切分 + handoff.md 五要素交接包 + 新窗口只读复述校验

## Sources (2026-11-16 ingest)
- [[摘要-springbatch-quartz定时批量任务]] — 小哈学Java：SpringBatch+Quartz 整合定时批量任务——JobLauncher 触发/JdbcCursorItemReader 自定义SQL/ItemWriter 批量回写/afterJob 失败数统计 + QuartzManager 延时单次 Job 重试闭环，chunk 模式"读5000条→逐条processor→一次性writer"的坑
- [[摘要-doris-streamload海量数据实时更新]] — 小哈学Java：SpringBoot+Doris Stream Load 海量数据实时更新——@DorisField 注解自动映射（重命名/排序/忽略）、10万条批次+8线程并行+GZIP+指数退避重试、LoadResponse 结果监控，相比 JDBC 批量更新性能提升 20-50 倍
- [[摘要-为什么越来越多人用magpie-苏三]] — 苏三：Magpie 深评——"CC Switch 切配置（改路标）vs Magpie 切请求路径（修路口）"、订阅发现变 Provider/原子改写/四协议翻译、路由分组五策略+配额无感切换、端上密文脱敏、Routing 日志喂 AI、安装实战
- [[摘要-deepseek全家桶api开放]] — 程序员追风（转新智元）：DeepSeek 开放全家桶应用 API——V4.1-Flash 三协议支持联网搜索/深度思考搜索/文件输入/读链接/内置安全，底层拆独立接口 Search/Fetch/OCR/ASR/TTS，开源 chat-demo
- [[摘要-flowmq-kafka低成本存储无感扩容]] — 程序汪：FlowMQ Kafka 方案——C++ 统一消息系统兼容 MQTT/Kafka/AMQP/NATS，计算存储分离+S3/RLog 双后端、Segment 粒度副本组、Flexible Quorum 4-3-2（W+R>N 强一致），AWS 场景月成本 286,636→18,138 美元
- [[摘要-ruoyi-office一体化办公平台]] — 程序汪：RuoYi Office 中小企业办公一体化平台——Spring Cloud Alibaba 微服务+Vue 3、16 子系统（OA/HRM/CRM/ERP/EAM/WMS/MALL/AI/BPM 等）、仿钉钉/飞书+BPMN 双设计器、多租户 SaaS、信创适配、MIT 免费商用
- [[摘要-cot思维链与deepseek-harness]] — 二哥狗腿子：CoT 思维链原理与工程实现——上下文当草稿纸（输出 Token 换推理计算量、中间结论存 KV Cache）、text/reasoning 块协议拆分、三层折叠 UI、推理等级 Off/Low/High/Max、签名回传/跨模型丢弃/压缩摘要丢弃三种思考块处理
- [[摘要-octop开源版workbuddy]] — 锋哥：腾讯开源 AI 助手 Octop（11.9K Star，"开源版 WorkBuddy"）——自部署多端对话、多账号+专家隔离、连接器/知识库/定时任务、ACP 双向接入、数据本机化
- [[摘要-dsh官方点名4个神级插件]] — 沉默王二：DSH 官方点名 4 插件（日活 154 万/插件 3.5 万）——dsh-media-desk 自媒体工作台、dsh-guizang-design 归藏设计、dsh-context 上下文洞察、agentero-dsh 论文阅读 + 作者自研 paiwarp-dsh 终端自动化

## Entities (2026-11-16 新增)
- [[SpringBatch]] — Spring 生态批处理框架：Job/Step/Chunk 模型、ItemReader/Processor/Writer、与 Quartz 组成"定时触发+失败重试闭环"
- [[Doris]] — Apache Doris 实时分析型数据库（OLAP）：FE/BE 架构、Stream Load HTTP 导入（JSON/CSV/GZIP/并行/重试）、注解式字段映射
- [[FlowMQ]] — C++ 统一消息系统（兼容 MQTT/Kafka/AMQP/NATS）：计算存储分离、S3/RLog 双后端、Segment 粒度副本组、Flexible Quorum 4-3-2 强一致
- [[RuoYiOffice]] — 若依生态衍生的中小企业办公一体化平台：Spring Cloud Alibaba 微服务+Vue 3、16 子系统、BPM 双设计器、多租户 SaaS、信创适配
- [[Octop]] — 腾讯云开源自部署 AI 助手（11.9K Star）：多端对话、多账号+专家隔离、ACP 双向接入、数据本机化，"开源版 WorkBuddy"

## 更新 (2026-11-16)
- [[Magpie]]（+苏三 11-15 章节：与 CC Switch 结构差异/订阅池化/原子改写/路由分组五策略/密文脱敏/Profile/Routing 日志喂 AI/优缺点）、[[CCSwitch]]（+定位差异补充："改路标 vs 修路口"）、[[DeepSeek]]（+全家桶 API 开放章节）、[[DeepSeek-V4.1-Flash]]（+全家桶 API 能力章节：三协议/web_search/read_url/文件输入/独立五接口/chat-demo；+量子位版定价补充：ASR 0.39 元/小时五折/TTS 1.5 元/万字符/OCR 1.5 元/千页/Search-Fetch 5 元千次）、[[DeepSeekHarness]]（+官方点名插件与生态规模章节：日活 154 万/3.5 万插件/4 官方点名/paiwarp-dsh）、[[Quartz]]（+SpringBatch 整合模式：定时触发+失败重试闭环）、[[Kafka]]（+传统架构局限与 FlowMQ 对照章节；+HW/LEO/LeaderEpoch 副本一致性章节）、[[CoT]]（+底层原理与 DSH 工程实现章节：草稿纸原理/reasoning 块/推理等级/签名回传三种处理）、[[插件生态]]（+官方点名机制与规模更新：3.5 万插件/垂直工作台趋势）、[[RuoYi]]（+RuoYiOffice 衍生关联）、[[WorkBuddy]]（+开源 Octop 产品线对照）、[[锋哥]]（+Octop 文章）、[[沉默王二]]（+DSH 4 插件文章与 paiwarp-dsh）、[[程序员追风]]（+DeepSeek 全家桶文章）、[[小哈]]（+Doris Stream Load/SpringBatch+Quartz/Kafka 高水位三文）、[[程序汪]]（+FlowMQ/RuoYi Office 两文）、[[苏三]]（+Magpie 深评文章）、[[冰河]]（+MemoraX Code 解读）、[[AgentMemory]]（+Coding Agent 记忆路线：MemoraX 双层记忆/可学习框架/按意图召回）、[[Mem0]]（+MemoraXCode 同域对照）

## Sources (2026-11-16 ingest 二)
- [[摘要-kafka高水位与leaderepoch]] — 小哈学Java：Kafka 副本一致性面试题拆解——HW/LEO 概念对、旧版 HW 截断的数据丢失与日志分叉两大事故推演、KIP-101 LeaderEpoch 询问式截断（先问 Leader 拿权威位置），记忆口诀"HW 管可见，LEO 管写入；截断问 Leader，epoch 说了算"
- [[摘要-memoraxcode-agent记忆系统]] — 冰河：MemoraX Code Agent 长期记忆系统——本地+云端双层记忆/按任务意图检索/可学习记忆框架（模型自己学"该不该此时想起"）/Procedure Memory 过程记忆（长程任务 11.71→70.30 分、成本降 22.6%）、AML Coding Track 62 分第一

## Concepts (2026-11-16 新增二)
- [[LeaderEpoch]] — Kafka 0.11（KIP-101）副本截断机制：epoch+startOffset 单调映射，截断前问 Leader 拿权威位置，替代滞后 HW，不丢不分叉；只接管 HW 的截断职责，可见性语义不变
- [[ProcedureMemory]] — 过程记忆：从历史开发轨迹自动提取可复用的分析/执行/验证步骤成结构化工程经验，对应认知科学"程序记忆"，配克制性触发判断

## Entities (2026-11-16 新增二)
- [[MemoraXCode]] — 开源 Coding Agent 长期记忆系统：本地（代码仓库）+云端（跨 Agent 经验）双层记忆、按任务意图检索召回、可学习记忆框架，AML Coding Track 62 分第一，原生适配 Codex/Claude Code/DSH/OpenCode


## Sources (2026-11-12 新增)
- [[摘要-coze下线开源workbuddy]] — Coze（扣子）企业版 2026-10-29 宣布下线，苏三详解 BISHENG 团队开源企业级 Agent 平台 BISHENG 与桌面端 DSH Desktop 的安装部署、Chat/Work 双模式、workflow 构建与 Vibe 应用托管

## Entities (2026-11-12 新增)
- [[BISHENG]] — BISHENG 团队维护的开源企业级 Agent 平台，可私有化部署，模型/知识/工作流/权限全部企业自管，Docker Compose 一键安装，桌面端 Chat/Work 双模式 + Vibe 应用托管 + 模型用量审计
- [[DSHDesktop]] — BISHENG 团队开源桌面 Agent 基础产品（93 万+ 下载量），BISHENG 桌面端改造基础，可自配 DeepSeek 等模型 API Key 独立使用

## 更新 (2026-11-12)
- [[Coze]]（+2026-10-29 企业版下线公告章节）、[[WorkBuddy]]（+与 BISHENG 对标注记）、[[苏三]]（+《Coze 下线了，开源版 WorkBuddy 来了》来源）

## Sources (2026-11-17 ingest)
- [[摘要-springboot集成hera日志平台]] — 终码一生：SpringBoot 集成 Hera 日志平台——三大死穴（缺业务维度聚合/链路断裂/存储成本）、五层架构、starter 无侵入接入、custom-fields 业务标签、X-Hera-Trace-Id 跨服务串联、ES+HDFS 分级存储省 60%
- [[摘要-onlyoffice私有化与springboot接入实战]] — 苏三 2026-11-17《为什么越来越多人用 OnlyOffice？》同名异文（区别于 9.4.0 轻量模式篇）：三条路走不通时的"第三选择"、版本三条线、开发者四能力、SpringBoot 3.4.5 + Java 17 私有化接入实战（JWT HmacSHA256 双令牌/文件 ID+版本号 key/回调 status 表/原子落盘）——注：该页为此前摄入中断的残留，本次补注册并归档
- [[摘要-放弃mysql转用postgresql]] — 程序汪 2026-11-14 转载：AI 时代 PostgreSQL 取代 MySQL 的选型分析——Stack Overflow 2026 排名反超、"少维护一套系统"论点、pgvector/PostGIS/全文检索/pg_search 能力盘点、同库实务与验证方法论——注：该页亦为此前摄入中断的残留，本次补合并、注册并归档

## Entities (2026-11-17 新增)
- [[Hera]] — 面向分布式系统的日志平台（2.5+，支持 SpringBoot 2.x/3.x）：Agent 无侵入采集 + 业务标签聚合、X-Hera-Trace-Id 全链路串联、ES/HDFS 分级存储、控制台三步定位，排障 2 小时→15 分钟、存储省 60%

## 更新 (2026-11-17)
- [[SpringBoot]]（+Hera 日志平台集成章节）、[[ELK日志系统]]（+与 Hera 对照章节：业务维度聚合差异）、[[可观测性]]（+日志支柱工程化落地案例）、[[distributed-tracing]]（+请求头透传式日志串联实践）、[[ThreadLocal]]（+日志字段注入场景）、[[OnlyOffice]]（+2026-11-17 同名异文章节：选型/版本三条线/开发者四能力/SpringBoot 私有化实战）、[[document-key机制]]（+"文件 ID+版本号"key 策略与原子落盘）、[[苏三]]（+OnlyOffice 同名异文来源与时间线）、[[PostgreSQL]]（+AI 时代选型论点章节：排名数据/扩展盘点/同库实务）、[[pgvector]]（+使用姿势与验证方法论章节）、[[混合检索]]（+PostgreSQL 同库混合检索三件套章节）
- 注1：OnlyOffice 同名异文与 PostgreSQL 选型文两个来源页均为此前摄入时已创建但收尾中断的残留（未注册 index、未记 log、未归档、宣称的合并未落地），本次逐一补全
- 注2：顺手修正 [[苏三]] sources 中一条指向 raw/01-articles/ 的历史遗留路径（Coze 文实际已归档至 raw/09-archive/）

## Sources (2026-11-19 ingest)
- [[摘要-datax数据同步工具]] — 小哈学Java：阿里开源 DataX 数据同步工具——星型数据链路、Framework+Plugin 架构、Job/Task/TaskGroup 并发调度，MySQL→MySQL 300 万行 42 秒（7.5 万条/秒）实战，全量与 where 增量同步唯一区别在 reader 条件筛选
- [[摘要-sa-token-gateway-nacos鉴权实战]] — IT码徒：Sa-Token+Gateway+Nacos 极简鉴权——StpUtil.login 一行登录、session 模式选 Redis 而非 JWT 的理由、SaReactorFilter 全局过滤器、StpInterface+RBAC 五表精确到 path 鉴权、WebFlux 禁阻塞的三个坑
- [[摘要-jd-driptable动态列表]] — 小哈学Java：京东零售 DripTable——React+JSON Schema 中后台动态列表，配置端（generator 可视化生成 Schema）与应用端（渲染动态列表）分离，Lowcode 快速搭建 CMS 列表页
- [[摘要-oh-story-dsh创作插件]] — 程序员追风：oh-story-dsh 社区创作插件——小说（追踪/上下文.md 管伏笔）、短剧（五文档+连戏锁）、互动游戏（沙箱试玩）、视频解说（分段解说配音烧字幕）四个工作台，产物全本地文件；媒体流水线依赖按需配置
- [[摘要-gpt-6-2-astra-sol发布]] — 沉默王二：GPT-6.2 Astra/Sol 发布——AA-3D 1318 分第一、Agents' Last Exam 最高分（花费仅 Fable 5.2 的 5%）、改历史丢思考块的 Prefix Caching 服务端失效机制、OpenAI 首个达自我改进高风险阈值的发布模型（Control Room 监控）、Astra 8/40 美元定价与 272K 加价分界
- [[摘要-orca多agent编排桌面应用]] — 冰河：Orca 120K+ Star——"Agent 会话编排层"定位，自动 git worktree 让多 Agent 并行成为默认行为、diff 旁批注直接反馈、会话存档关键词搜索、移动端通勤 review 闭环、4.6K 开放 issue 风险提示

## Entities (2026-11-19 新增)
- [[DataX]] — 阿里云 DataWorks 数据集成的开源版本，异构数据源离线同步工具：星型数据链路 + Framework/Reader/Writer 三角色 + Job→Task→TaskGroup 调度（Task/Channel=TaskGroup），300 万行 42 秒实测，where 条件即增量同步
- [[DripTable]] — 京东零售开源的 React+JSON Schema 动态列表解决方案：drip-table 核心库（Schema 渲染列表）+ drip-table-generator（可视化配置生成），自定义组件与主题包，Lowcode 搭建中后台 CMS 列表页
- [[oh-story-dsh]] — DeepSeek Harness 社区创作插件：小说/短剧/互动游戏/视频解说四个创作工作台与固定版本技能包，产物全本地 Markdown/JSON，AI 维护追踪文件与连戏锁，Claude Code/Codex 可装同源独立技能包

## Concepts (2026-11-19 新增)
- [[Lowcode]] — 低代码开发范式：以声明式配置（JSON Schema）与可视化代替硬编码，配置端/应用端经 Schema 标准解耦，保留自定义代码扩展能力；适合中后台 CMS 等重复模式页面

## 更新 (2026-11-19)
- [[Orca]]（+编排层定位与风险章节：自动 worktree 是并行前提、diff 批注、会话存档、移动端闭环、4.6K issue）、[[Sa-Token]]（+Gateway+Nacos 网关鉴权实战章节：StpInterface+RBAC 五表、WebFlux 三坑）、[[OpenAI]]（+GPT-6.2 Astra/Sol 发布章节）、[[GPT-6]]（+GPT-6.2 Astra/Sol 小节：跑分/缓存失效/安全评估/定价）、[[京东]]（+DripTable 前端基建开源）、[[阿里云]]（+DataX 开源）、[[DeepSeekHarness]]（+oh-story-dsh 创作插件章节）、[[前缀缓存稳定布局]]（+GPT-6.2 服务端缓存失效与思考块回收机制小节）、[[小哈]]（+DataX/DripTable 两篇）、[[沉默王二]]（+GPT-6.2 发布报道）、[[程序员追风]]（+oh-story-dsh 解析）、[[冰河]]（+Orca 编排层测评）

## Sources (2026-11-19 ingest 二)
- [[摘要-为什么越来越多人用tidb]] — 苏三：TiDB 把"分布式"从应用层收回数据库层——三层架构（TiDB Server/TiKV+TiFlash/PD）、Region 自动分片（约 96MB，PD 自动分裂调度）、Raft 3 副本多数派 RTO 秒级、HTAP 优化器自动路由 OLTP→TiKV / OLAP→TiFlash；迁移三步、AUTO_RANDOM 防写入热点、AI 辅助慢查询分析与部分索引；Kimi.ai/Flipkart/擎文集团案例

## 更新 (2026-11-19 二)
- [[TiDB]]（+苏三实操补充章节：一句话定位 / AUTO_RANDOM 与 _tidb_rowid 跳号坑 / 迁移三步 / AI 慢查询分析与部分索引 / Kimi.ai-Flipkart-擎文案例 / 适用场景速查；Region 96MB vs 144MB 口径说明）、[[PingCAP]]（+TiDB Cloud AI Agent 基础设施与规模化验证）、[[苏三]]（+2026-11-19 TiDB 文章条目）

## Sources (2026-11-24 ingest)
- [[摘要-8个docker神器]] — 11 个可自托管的 Docker 镜像清单（code-server/CloudBeaver/青龙/PocketBase/Homer/Uptime-Kuma/Memos/Umami/Flame/Filebrowser/Dockge）及最简 run/compose 配置
- [[摘要-spring-ai-2-1发布]] — Spring AI 2.1.0 GA 解读：Decision Models、Message Parts、Session API、工具确认与上限、MCP 无状态协议、自带向量
- [[摘要-黑苹果续作-stela运行macos27]] — Stela 让 x86 PC 模拟 M2 Mac mini 运行 Apple Silicon 版 macOS 27，靠 AArch64→x86 指令翻译
- [[摘要-为什么越来越多人用docling]] — Docling 把 PDF 解析从"抠字"升级为"还原结构"：DocLayNet 版面、TableFormer 表格、HybridChunker 切片
- [[摘要-nginx生产级配置实战]] — Nginx 四场景配置速查：反代负载均衡、动静分离、限流防刷与 IP 黑白名单、HTTPS
- [[摘要-harness2自进化框架]] — Google Research Harness2：把 harness 拆成 8 组件、两层递归自动改进，无需 ground truth
- [[摘要-ruoyi-office-agentos实测]] — RuoYi Office 二测：单体/微服务双模式、Flowable 审批、AgentOS 会议预约实测（写操作必须本人确认）
- [[摘要-springboot4-2发布]] — Spring Boot 4.2 变更清单：RestTemplate/Pulsar/Janino 弃用移除、四个静默默认值变更、AMQP 1.0 与新启动优化

## Entities (2026-11-24 ingest)
- [[CodeServer]] — 浏览器里的完整 VS Code，可挂宿主机目录当文件管理器
- [[CloudBeaver]] — DBeaver 团队的 Web 版多数据库管理工具
- [[Dockge]] — 以 compose.yaml 为中心、支持多服务器的 Docker 管理面板
- [[UptimeKuma]] — 自托管服务可用性监控与多渠道告警
- [[Memos]] — 轻量自托管笔记/灵感流
- [[Umami]] — 开源、隐私友好的网站访问统计（需 PostgreSQL）
- [[Filebrowser]] — 带用户与权限管理的 Web 文件管理器
- [[QingLong]] — 青龙面板：带 Web 界面的定时脚本任务管理器
- [[PocketBase]] — 单文件 Serverless 后端（SQLite + 授权 + API + 实时订阅）
- [[Homer]] — YAML 驱动的个人导航主页
- [[Flame]] — 极简风自托管导航页/应用仪表盘
- [[Stela]] — 在 x86 PC 上跑 Apple Silicon 版 macOS 的实验项目（源自黑苹果路线）
- [[Docling]] — IBM 出品的结构化文档解析工具（DocLayNet + TableFormer + DoclingDocument）
- [[Harness2]] — Google Research 的 harness 自动进化框架（8 组件 + 两层递归）
- [[AgentOS]] — RuoYi Office 可独立部署的智能体层（OAuth2 身份 + 业务接口 + 写操作确认）
- [[RestTemplate]] — Spring 老牌同步 HTTP 客户端，4.2 起整套基础设施被弃用
- [[Apple]] — M 系列芯片与 macOS 生态的所有方，macOS 27 仅支持 Apple Silicon
- [[IBM]] — 老牌企业 IT 与研究机构，Docling 的出品并捐给 Linux 基金会
- [[Mesa]] — Linux 开源图形库实现，NIR 是 Stela 图形翻译的落地目标
- [[AgentScope]] — 阿里系多智能体编排框架，可与 Spring AI 在 AgentOS 中切换
- [[LlamaParse]] — LlamaIndex 团队的商业文档解析服务（与 Docling 本地方案对照）

## Concepts (2026-11-24 ingest)
- [[DecisionModel]] — Spring AI 2.1 的决策模型抽象：是非/单选/打分题 + 概率门控
- [[指令集翻译]] — 让一种 CPU 架构执行另一种架构机器码的技术（AOT+JIT、寄存器映射、翻译缓存）
- [[负载均衡]] — 按策略分发请求到多实例，含健康剔除与长连接复用
- [[动静分离]] — 静态资源交给 Nginx/CDN、动态请求交给应用服务器的架构切分
- [[AMQP]] — 消息队列协议标准：0-9-1（RabbitMQ 原生）与 1.0（OASIS 标准化）的区别
- [[自托管]] — 把 SaaS 能力部署在自己服务器上的模式与常见风险
- [[黑苹果]] — 非苹果硬件运行 macOS 的旧路线及其向指令翻译的转向

## 更新 (2026-11-24)
- [[SpringAI]]（+2.1 章节：Decision Models/Message Parts/Session API/工具确认与上限/MCP MODERN/自带向量；基于 Spring Boot 4.2）、[[SpringBoot]]（+4.2 变更表：弃用/静默变更/移除/AMQP 1.0/启动优化与迁移建议）、[[Nginx]]（+生产四场景配置速查）、[[RuoYiOffice]]（+技术底子与双模式、AgentOS、版本口径差异表）、[[ChatMemory]]（+Spring AI 2.1 Session API 取代说明与差异）、[[MCP协议]]（+2026-07-28 无状态版本）、[[RestClient]]（+4.2 正式替代 RestTemplate）、[[Docker]]（+自托管工具链）、[[Harness]]（+Harness2 自动进化视角）

## Sources (2026-11-25 ingest)
- [[摘要-做自己的skill小白教程]] — 秋芝2046：以"去 AI 味"练手七步做自己的 Skill——选高频任务/找底子（Humanizer）/从 10 篇语料提炼个人风格清单/边改边教/整理并拆分文件/三子 Agent 盲评/用规律替代禁令，SkillsBench 实证人磨出的 Skill 平均涨 16.6 点
- [[摘要-为什么越来越多人用playwright]] — 苏三：Playwright 不是 Selenium 替代品而是为现代 Web 重新设计——自动等待（可操作性检查+Web-first 断言，不稳定率 12%→2%）/WebSocket+CDP 架构代差/BrowserContext 并行隔离/网络拦截/Trace Viewer，附选型边界与 Java 入门

## Entities (2026-11-25 ingest)
- [[Humanizer]] — blader 的英文原版"去 AI 味" Skill（约 7 万 Star、6 种 AI 腔），个人文风 Skill 的成熟底子，与中文版 [[HumanizerZh]] 为原版/移植版关系
- [[Playwright]] — 微软 2020 发布的 Web UI 自动化工具，WebSocket+CDP 直连内核，以自动等待/BrowserContext 隔离/Trace Viewer 为核心，为现代 Web 重新设计而非 Selenium 替代品

## Concepts (2026-11-25 ingest)
- [[个人Skill定制七步法]] — 秋芝2046 的个人专属 Skill 定制流程：选高频任务→找底子→从个人样本提炼标准→边改边教→整理成 Skill→盲评→迭代；核心是"你独有的标准"而非规则堆叠
- [[自动等待]] — Playwright 核心机制：操作前可操作性检查（稳定/不被遮挡）+ Web-first 断言自动重试，让"等多久"从测试代码消失，flaky test 根治方案

## 更新 (2026-11-25)
- [[Kiro]]（+Kiro Crew 开源 Agent 工作台形态章节）、[[SkillCreator]]（+定制个人 Skill 与保留署名/协议）、[[秋芝2046]]（+Skill 定制教程来源）、[[苏三]]（+Playwright 来源与章节）、[[HumanizerZh]]（+英文原版互链）、[[去AI味]]（+个人风格清单路径与"用规律替代禁令"）、[[Skill]]（+个人定制方法论关联）、[[摘要-rbac权限系统设计]]（+重复剪藏第二来源与注记）
- 注：权限系统篇为同一篇文章的重复剪藏（转载账号/发布时间不同），不新建页面，仅补来源并重命名归档

## Sources (2026-11-26 ingest)
- [[摘要-分布式定时任务框架选型]] — 小哈学Java 转载：分布式定时任务方案选型——定时任务与 MQ 边界四条、单机/分布式框架盘点，E-Job（elastic-job，Zookeeper）与 X-Job（xxl-job，数据库）九维度逐项对照，结论"数据量大服务器多用 E-Job、用户少管理简单用 X-Job"
- [[摘要-oh-my-pi-ide级终端agent]] — 程序汪：oh-my-pi（omp，GitHub 38.1k Star）把 LSP/DAP 等 IDE 能力接进终端的编码代理——基于 Pi fork、TypeScript+Rust、60+ provider、31 工具/14 LSP/28 DAP，hashline 编辑与流式规则，短板是新、issues 多、上手成本高
- [[摘要-jd-hotkey接入实操-程序汪]] — 程序汪拆解 JD-hotkey 接入实操：四组件架构、ClientStarter 初始化代码、规则配置 JSON、JdHotKeyStore 四方法、六条使用注意点，与苏三原理视角互补

## Entities (2026-11-26 ingest)
- [[ElasticJob]] — 当当开源的弹性分布式任务调度系统（E-Job），Zookeeper+Curator 协调、数据分片与失效转移，适合数据量大服务器多的场景
- [[TBSchedule]] — 阿里早期开源分布式调度，代码陈旧用 Timer 非线程池、作业类型单一、文档缺失，已被现代框架超越
- [[Saturn]] — 唯品会基于 elastic-job v1 自研的分布式调度平台，可部署到 Docker 容器
- [[OhMyPi]] — Stencil Labs 基于 Pi fork 的 IDE 级终端编码代理（omp），内置 LSP/DAP 把语言服务器与真实调试器接进终端，与 Pi 极简哲学形成对照

## Concepts (2026-11-26 ingest)
- [[分布式任务调度框架]] — 多节点集群下可靠定时调度、防重复执行、弹性扩缩容的框架类别，DB 派（xxl-job/Quartz）与 Zookeeper 派（elastic-job）两大流派
- [[缓存击穿]] — 单个热点 key 缓存失效瞬间大量并发穿透到数据库的现象，与穿透/雪崩的区别及缓解手段
- [[LSP]] — 语言服务器协议，让工具懂类型/引用/符号的 IDE 标准通信协议
- [[DAP]] — 调试适配器协议，让工具驱动真实调试器做运行时诊断的标准协议
- [[AI编程]] — AI 辅助/代理编程的产品与技术类别，能力分层（文本字符串匹配 vs LSP/DAP 语义级操作）与产品形态

## 更新 (2026-11-26)
- [[JD-hotkey]]（+程序汪接入实操章节与来源：四组件/ClientStarter/规则 JSON/JdHotKeyStore 四方法/六条注意点）、[[Pi]]（+OhMyPi fork 章节）、[[MarioZechner]]（+OhMyPi fork 与互链）、[[XXL-JOB]]（+ElasticJob 对照与调度框架概念链接）、[[Quartz]]（+ElasticJob 与调度框架概念链接）

## Entities (2026-11-27 query 新增)
- [[PandaWiki]] — 长亭科技开源的 AI 驱动知识库搭建系统（TypeScript / AGPL-3.0 / 约 1.05 万 Star），面向产品文档、技术文档、FAQ、博客站，提供 AI 创作/问答/搜索，需 Linux+Docker 部署且必须先配 AI 模型

## Syntheses (2026-11-27 query 新增)
- [[pandawiki-vs-llmwiki-选型对比]] — PandaWiki 能否替代本地 LLM Wiki 的完整判断：两者非同类产物（对外文档站 vs 供 Agent 读的编译层），按现有使用习惯本知识库更适合，PandaWiki 应作发布与交互层并存

## 更新 (2026-11-27)
- [[LLMWiki]]（+与 PandaWiki 的边界互链）、[[自生长知识库]]（+选型对比互链）、[[编译器模式vs解释器模式]]（+PandaWiki 属解释器模式的判定）、[[OpenWiki]]（+PandaWiki 方向相反对照）、[[知识库]]（+PandaWiki 实体链接）、[[KnowledgeBase]]（+PandaWiki 对照链接）

## Sources (2026-11-27 ingest)
- [[摘要-spring-ai-2-1-苏三解读]] — 苏三视角的 Spring AI 2.1 GA 解读：工具调用确认（无状态暂停/恢复）、Message Parts（有序片段保真回放）、OpenAI Responses API（GPT-5.4 起工具+推理的必经端点）、DecisionModel（Choice/Noul/Score），论断为"从 AI 接入层变成 Agent 运行时"
- [[摘要-deepseek防提示词注入]] — 沉默王二拆解 DSH 防提示词注入四层：入口过滤（不带凭据/禁跨源重定向/清隐藏内容/加不可信声明）、自动审查模式（剔除系统提示词与工具结果的独立审查员 + low/medium/high 三级）、三道兜底（凭据隔离、OS 沙箱、失败即拒绝审批）

## Concepts (2026-11-27 ingest)
- [[ToolCallConfirmation]] — Spring AI 2.1 的框架级工具调用确认：`@Tool(requiresConfirmation=true)` 让整个工具循环执行前暂停，应用给 allow/deny 决策后恢复；关键是暂停不保留状态，重启可恢复、多实例可接力
- [[MessageParts]] — Spring AI 2.1 的消息片段模型：消息变为有序 MessagePart 列表（Text/Reasoning/ToolCall/ToolResult/Media/Unknown），UnknownPart 不静默丢数据，解决 Anthropic thinking 签名、Gemini thought signature、Responses encrypted_content 的保真回放
- [[自动审查模式]] — DSH 在工具调用前插入的独立审查模型闸门：构造审查上下文时剔除主 Agent 系统提示词、模型自身输出与所有工具结果，按来源判权威性并分 low/medium/high 三级处置
- [[指令层级]] — 模型层的注入防御：训练模型按来源排优先级（系统提示词 > 用户提示词 > 工具返回数据），低优先级内容不得冒充指令；Anthropic 用对抗强化学习在模拟网页里放隐藏注入样本
- [[凭据隔离]] — Agent 安全的确定性兜底：配置文件只存环境变量引用名，子进程启动时默认擦除变量名含 KEY/PASSWORD/SECRET/TOKEN 及 DSH_ 前缀的变量，让注入即使骗过审查也拿不到密钥

## 更新 (2026-11-27 ingest)
- [[SpringAI]]（+苏三视角与"Agent 运行时"定位判断、修正 GA 日期为 2026-11-19、补迁移成本）、[[DecisionModel]]（+Choice/Noul/Score 与 YesNoQuestion/ChoiceQuestion 的「口径差异」对照表）、[[ChatMemory]]（+Session API 的 Turn 概念与可组合 compaction 策略：滑动窗口/按 Turn 窗口/Token 计数/递归摘要）、[[ResponsesApi]]（+Spring AI 侧 `spring.ai.openai.chat.api=responses` 切换、无状态设计、两端点互斥、encrypted_content 要求）、[[ToolCalling]]（+框架级确认机制、流式参数增量、调用上限）、[[HITL]]（+无状态暂停的工程形态演进）、[[沙箱]]（+DSH 三平台实现 Bubblewrap/Landlock/Seatbelt/受限令牌与策略绑定会话工作目录）、[[审批设计]]（+四状态审批与失败即拒绝、先读后改）、[[auto-mode]]（+与 DSH 自动审查模式的隔离范围对照表）、[[提示词注入防御]]（+DSH 四层落地实现对照表与压缩摘要检查点这一攻击面）、[[PromptInjection]]（+显式/间接注入两种入口形态）、[[DeepSeekHarness]]（+防提示词注入四层设计章节）、[[DeepSeekRecipe]]（+在 DSH 防注入体系中的分词层定位）、[[苏三]]、[[沉默王二]]、[[锋哥]]（+本次来源与关联）

## Sources (2026-12-01 ingest)
- [[摘要-maven依赖分析去除未使用jar]] — 用 `mvn dependency:analyze` 清理 pom：关注 Used undeclared（补声明）/ Unused declared（可移除），会误报、删前备份 pom 并充分测试
- [[摘要-quarkus-4-0发布]] — Quarkus 4.0（2026-11-25）：Java 21 基线、Vert.x 5/Netty 4.2、CDI 5.0、Jackson 3.1、Quarkus Data、@Observed、虚拟线程一行配置
- [[摘要-uniapp停止app端维护]] — DCloud 维护计划调整：uni-app App 平台与 uni-app x VDOM 平台 2027 年初停止维护，主推 uni-app x；附 AI 对跨端价值的冲击
- [[摘要-腾讯ai三件套-weknora-browserskill-loopforge]] — 腾讯开源三款 Agent 配套：WeKnora（知识）/BrowserSkill（入口）/LoopForge（流程），均非模型、MIT、无遥测

## Entities (2026-12-01 ingest)
- [[uni-app]] — DCloud 跨端框架，App 平台将于 2027 年初停止维护，主推 uni-app x
- [[DCloud]] — 中国开发者工具公司，uni-app / uni-app x / HBuilderX 出品方
- [[BrowserSkill]] — 腾讯开源 Agent 浏览器入口：复用你正在用的浏览器登录态，人在回路，非安全沙箱
- [[LoopForge]] — 腾讯开源 Agent 多阶段工作流：artifacts 留痕、断点续跑、本地成本面板
- [[HBuilderX]] — DCloud 推出的 uni-app 一体化 IDE
- [[Shopify]] — 电商 SaaS 平台，2026-09 借 AI 回归原生 App（案例）
- [[Coinbase]] — 加密货币平台，AI 回归原生同趋势案例

## Concepts (2026-12-01 ingest)
- [[跨端开发]] — 一套代码多端复用，AI 时代「省人力」卖点被削弱，价值转向统一管理与快速验证
- [[依赖管理]] — 依赖声明边界与冗余清理的工程实践（Used undeclared / Unused declared）

## 更新 (2026-12-01 ingest)
- [[Maven]]、[[Quarkus]]、[[冰河]]、[[我是程序汪]]、[[锋哥]]、[[小哈]]、[[腾讯]]、[[WeKnora]]

## Sources (2026-12-03 ingest)
- [[摘要-genericagent三千行自进化agent]] — 冰河：GitHub 14.5K+ Star 的 GenericAgent（MIT，复旦背景）——核心仅三千行、九工具+code_run 撑开一切、五层记忆即操作手册、技能固化省 token 至别家六分之一
- [[摘要-微服务token鉴权7种方案]] — 苏三：微服务 Token 鉴权七方案对比（JWT+Redis / OAuth2.0 / Sa-Token / 网关统一鉴权 / Token 中继 / JWE / mTLS）+ 压测表与攻防（设备指纹/Nonce/动态权限/密钥轮换）+ 分阶段选型
- [[摘要-octop开源版workbuddy-程序汪]] — 程序汪：腾讯开源 Octop 技术架构视角（程序汪 12-02）——Python3.12+FastAPI/React18、octop-harness/gateway/memory/browser 单进程、多用户专家隔离、IM 全通道、Docker/Helm 部署与 beta 短板

## Entities (2026-12-03 ingest)
- [[GenericAgent]] — 极简自进化 Agent 框架（MIT，14.5K+ Star），核心三千行、九工具、技能固化

## Concepts (2026-12-03 ingest)
- [[Skill固化]] — Agent 首次摸索把执行路径写成 Skill 存记忆，二次直接调用不再推理
- [[Token鉴权]] — 微服务用 Token 替代 Session 的认证体系，含七种形态与选型
- [[JWEToken]] — 对 Payload 加密的 Token（JWE），金融级敏感数据传输
- [[双向TLS]] — 零信任 mTLS 证书互验，七方案中安全等级最高
- [[API网关统一鉴权]] — 网关层集中 Token 校验（GlobalFilter 响应式），微服务标配

## 更新 (2026-12-03 ingest)
- [[Octop]]（+程序汪架构/部署/短板章节，多用户专家体系/技术栈/短板）

## Sources (2026-12-04 ingest)
- [[摘要-qwenpaw常驻agent]] — QwenPaw：阿里AgentScope团队38.5K+Star常驻Agent服务，18个IM渠道+文件式Markdown记忆+ReMe索引，附安全默认坑清单
- [[摘要-stickman-video-director]] — Stickman视频导演Skill：MIT/9650Star/18款画风，想法一键出成片，声音驱动画面+双层质量关卡

## Entities (2026-12-04 ingest)
- [[QwenPaw]] — AgentScope团队开源的常驻Agent服务（原名CoPaw），一份服务+一份文件记忆+18渠道，部署一次常驻IM
- [[ReMe]] — Markdown记忆索引器，AST按标题递归切+行号溯源，支撑QwenPaw文件式记忆检索
- [[StickmanVideoDirector]] — 开源视频导演Skill（MIT/9650Star），18款画风两引擎，声音驱动画面出成片

## Concepts (2026-12-04 ingest)
- [[文件式记忆]] — 把Agent长期记忆存成人类可读Markdown文件（核心/每日/知识库三层），索引后兼顾人可审计与机可检索

## Sources (2026-12-08 ingest)
- [[摘要-java-lua-动态扩展与脚本升级]] — 小哈学Java：Java 与 Lua 双向互操作——LuaJ（Java→Lua）与 LuaJava（Lua→Java）两方案，实现动态扩展与脚本自动升级
- [[摘要-spring-ai-alibaba-2-1发布]] — 苏三：Spring AI Alibaba 2.1 正式发布（非 Spring AI 2.1）——检查点瘦身三策略、并行任务检查点、forkState、子图状态边界、滚动升级，打破停更传闻
- [[摘要-springboot-日志链路追踪]] — 终码一生：SpringBoot 不引入组件的日志链路追踪——MDC + Logback TRACE_ID 串联整条调用链，自定义线程池复制上下文解决子线程丢 TraceId
- [[摘要-maven多模块-idea插件]] — 终码一生：Maven Aggregation Quickstart IDEA 插件——一键生成多模块结构，30 秒完成，自动建模块依赖，告别手动搭项目
- [[摘要-openhuman-多agent运行时]] — 冰河：OpenHuman 开源多 Agent 运行时——单进程跑 500+ Agent，边际成本 1.73MB，静态 Prompt 4591 token，但 SWE-bench 解决率 7/10
- [[摘要-dsh-智能体团队协作]] — DSH Agent Teams 实战——共享任务板+DAG 依赖协调多子代理，按角色分模型属子代理路由（非 Team 功能），与 spec-kit 文件交接天然互补
- [[摘要-orca-bot群组工作台]] — 沉默王二：Orca Bot 群组——多 Bot 同群共享会话与任务面板，统筹 Bot 拆解派发，跨 Antigravity/Codex/Pi 三种 Agent 混跑
- [[摘要-openidea-开源ide]] — 终码一生：OpenIDEA Rust 重写开源 IDE——内存 169MB（IDEA 的 1/12），保留 IDEA 习惯，15 个 CLI Agent 进窗口

## Entities (2026-12-08 ingest)
- [[LuaJ]] — Java 实现的 Lua 解释器，JNI 绑定 Lua C 库，提供 LuaValue/LuaFunction 封装，支持 Java 中调用 Lua 与动态扩展
- [[LuaJava]] — Java 实现的 Lua 接口库（jnlua），LuaState 把 Java 对象/类压入 Lua 栈，支持 Lua 中调用 Java 方法
- [[OpenHuman]] — 开源多 Agent 运行时（43K+ Star），单进程跑数百 Agent，边际成本 1.73MB，GPL-3.0，SWE-bench 解决率 7/10
- [[OpenIDEA]] — Rust 重写的开源原生 IDE，内存 169MB 保留 IDEA 习惯，内置 15 个 CLI Agent 进窗口

- [[T3Code]] — T3 团队 AI 编码桌面应用（Electron），支持 T3CODE_HOME 环境变量迁移 .t3 主数据目录，含安装/缓存路径结构与迁移步骤

## Concepts (2026-12-08 ingest)
- [[AgentTeams]] — 智能体团队协作模式：共享任务板+DAG 依赖协调多子代理分工，与模型路由组合实现按角色分模型流水线

## 更新 (2026-12-08 ingest)
- [[SpringAI_Alibaba]]、[[Orca]]、[[SpecKit]]、[[DeepSeekHarness]]、[[Maven]]、[[SLF4J]]、[[Logback]]、[[检查点机制]]、[[distributed-tracing]]、[[模型路由]]

## 2026-12-08 lint 修复 - 新建页面

### Concepts
- [[Idempotency]] — 幂等性，分布式系统核心可靠性概念，重试/消息重投/并发场景下保证操作不重复产生副作用
- [[RBAC]] — 基于角色的访问控制，以角色为中介授予权限，与 ABAC 互补的权限主干模型
- [[Wikilink]] — Obsidian 风格双链语法，用双方括号包裹页面名，笔记间双向链接织成知识图谱
- [[uniapp]] — DCloud 跨平台开发框架，一套 Vue 代码发布到 App/小程序/H5 多端

### Entities
- [[Comet]] — Perplexity 推出的 AI 浏览器，其 AI 浏览器战略的核心产品

## Syntheses (2026-12-09 query 新增)
- [[orca-worktree多agent记忆与同步]] — Orca 工作区与多 Agent 实操：追加 Agent、记忆共享边界、commit→merge 同步、allBox 两行展示、顶部 Chat 与工作区绑定、同窗多 Agent 派活、移动端异地连接（Relay/Tailscale）

## Sources (2026-12-09 ingest)
- [[摘要-novel-to-game小说改游戏skill]] — 程序汪：NovelToGame 开源 Skill 五阶段把小说改编成可通关游戏，含拆书/比选/定稿/构建/盲玩验收与两个示例
- [[摘要-程序汪螺丝螺母小游戏项目]] — 程序汪：1 人 7 天 5000 元的 Nuts & Bolts 解谜私活，Cocos + Node + PG/Redis，配置驱动/本地判定服务端校验/双榜/渠道归因
- [[摘要-花生ai-pro百大工作流]] — 沉默王二：花生 AI Pro 把百大 UP 工作流做成云端 Skill，Web Search 核实后三幕并发规划、规划书可微调、16 风格 125 个 MG 组件

## Concepts (2026-12-09 ingest)
- [[盲玩验收]] — 不看源码与策划的独立会话试玩验收法，NovelToGame 最后一环，产出 playtest 报告与 verification.json
- [[云端Skill]] — 托管在云端、浏览器直接调用的 Skill 形态，与本地拉代码装依赖的 Skill 对照，可微调工作流而非固定模板
- [[本地优先服务端校验]] — 对局判定放客户端保证弱网可玩，过关/道具/排行由服务端二次校验防改分，区别于数据完全本地的「本地优先」
- [[关卡配置数据驱动]] — 关卡孔位/颜色/步数/星级全部 JSON 配置，策划填表出新关无需发版，配套通用规则引擎与运营后台热更新
- [[渠道归因]] — 用 channel/source/campaign/creator 四字段把用户归到渠道与达人，按 CPA/次留/ROI 核算预算的四条推广线与看板

## Entities (2026-12-09 ingest)
- [[NovelToGame]] — 开源技能包 zenstory-ai/novel-to-game，装进 Claude Code/Codex 按五阶段把小说改编成可通关游戏
- [[花生AI]] — B 站官方视频创作平台，Pro 版把百大 UP 工作流做成云端 Skill，输入选题或口播即可直出视频


## 更新 (2026-12-09 ingest)
- [[Orca]] — 补充会话记录存储位置与查看方式（agent-session-domain.db / orchestration.db / chat-scratch / 底层 CLI 原始日志路径、三种查看方式、本机核验数量）
- [[orca-worktree多agent记忆与同步]] — 新增第八节「设置 → 代理（Agents）页」：Agent 候选来源、Qoder 停用/卸载边界、GitHub Copilot 已安装原因、OpenCode 与 OpenCode 2 本机双入口核验

## Syntheses (2026-12-16 query 新增)
- [[postgresql-primary-key-autoincrement]] — PostgreSQL 主键自增三种写法（SERIAL/BIGSERIAL、GENERATED AS IDENTITY、显式序列）与存量表改造：BIGSERIAL 不可事后 ALTER，改用 IDENTITY 或 CREATE SEQUENCE + SET DEFAULT，含存量数据 setval 对齐起点与常见坑

## Concepts (2026-12-16 query 新增)
- [[PG数据类型]] — PostgreSQL 类型系统详解：数值/字符/日期时间（timestamp vs timestamptz）/布尔/二进制/UUID/枚举与域/网络/位串/几何/JSON 与 JSONB/数组/范围/复合/全文检索，含选型速查表与 12 条高频坑，并记录与 MySQL 在 IP 存储上的推荐差异

## Sources (2026-12-17 ingest)
- [[摘要-springboot-netty-im]] — 小哈：Spring Boot 3 + Netty 4.2 搭建 WebSocket IM，主从 Reactor、Pipeline 握手、多端会话映射与消息转发骨架
- [[摘要-hy-memory-双系统记忆引擎]] — 冰河：腾讯混元开源 Hy-Memory，八层认知分层 + 办公双层记忆 + 代码版本演进链，把 Agent 记忆做成认知结构
- [[摘要-ongrid-ai运维agent]] — 冰河：Ongrid 告警触发后串联拓扑/指标/日志/链路/代码定位根因，edge 主动外联、只读工具与写操作审批
- [[摘要-mysql-delete-limit]] — 小哈：DELETE 加 LIMIT 的收益与边界，串行短事务优于并发大删除，TRUNCATE 与 DELETE 的空间差异
- [[摘要-springboot-flowable-7实战]] — 小哈：Spring Boot 3.4 + Flowable 7.1 审批全链路，线程池、BPMN 部署、发起/完成/历史查询与驳回实现
- [[摘要-抖音服务器带宽与cdn]] — 终码一生：以公开数据估算字节跳动服务器与出口带宽规模，说明 CDN、多节点与负载均衡如何支撑上亿日活
- [[摘要-google-demolab-skills]] — 程序汪：Google Demolab 三个 Agent Skill，覆盖并行深度调研、Gemini 前端设计与 Nano Banana 视差站
- [[摘要-minicpm5端侧模型]] — 程序员追风：MiniCPM5-15B-A2.5B 在 16GB 笔记本 Q4 量化约 9GB，断网可跑并可作为 Codex 后端
- [[摘要-openai-skydive]] — OpenAI Skydive 把 Computer Use 改为持续屏幕+语音流式交互，OSWorld 2.1 同模型任务耗时从约 11 分钟降到约 2 分钟
- [[摘要-nginx配置结构指南]] — IT码徒：从 nginx.conf 三块结构到静态站、history 路由、反向代理、gzip、维护页与热加载命令
- [[摘要-mysql-varchar长度与排序性能]] — 终码一生：varchar(50) 与 varchar(500) 存储和索引查询相近，全表排序因内存预估与磁盘临时文件产生明显差距
- [[摘要-freefall-开源computer-use]] — 王二AI：Freefall 以 Background/Drive/Dry-run/Guide/Live 五模式开源平替 Skydive，手眼分离并叠加三层安全确认
- [[摘要-openuu-单窗口远控]] — 程序汪：OpenUU 把远端单个应用按原尺寸放到本地，Rust 核心、WebRTC P2P、多平台原生外壳与自建中继
- [[摘要-openhands-ai开发平台]] — 冰河：OpenHands 在 Docker 沙箱中读代码、改代码、跑测试，Agent Canvas 可统一接入多种编码 Agent
- [[摘要-ai知识蒸馏库工程实践]] — 楼仔：3000+ 文档与 60+ 代码仓蒸馏成知识卡，raw/wiki/state 三区、文档与代码双线、qmd 三集合混合检索与 95%+ 准确率
- [[摘要-实时消息8种方案]] — 苏三：短轮询/长轮询/SSE/WebSocket/MQ/APNs-FCM/Webhook/MQTT 八方案对照，按接收方、投递语义、补发与扇出选型
- [[摘要-fastapi-java视角]] — 苏三：从 Java 视角拆 FastAPI 的 ASGI/Pydantic/依赖注入与自动文档，并给出与 Spring Boot 的适用边界
- [[摘要-clipforge-ai带货短视频]] — 程序汪：ClipForge 从商品图/链接生成多平台带货短视频，免费快剪与付费 AI 档分离，脚本确认后再扣费
- [[摘要-deepseek-v41-flash-1214]] — 沉默王二：DeepSeek-V4.1-Flash-1214 强化 Computer Use 与并行工具调用，OSWorld/Terminal-Bench 提升并实测 RSI
- [[摘要-antigravity-orchestrator]] — R哥：Antigravity Orchestrator 在同一 Agent 内让规划模型与执行模型动态交接，以双模型协同节省 Token
- [[摘要-java-jar防反编译]] — 小哈：Java 字节码保护四类方案与混淆分类，核心结论是所有手段只能提高反编译成本，不能绝对阻止
- [[摘要-mise-java-home配置]] — Windows 下 mise 管理 JDK 时让 JAVA_HOME 指向 installs/java/global，避免 java 与 JAVA_HOME 版本不一致
- [[摘要-postgresql环境与search-path]] — PostgreSQL 17.6 的 psql 三层结构、pg_hba 认证、schema 与 search_path、template0/1 差异及常见坑
- [[摘要-postgresql与mysql核心差异]] — 面向 MySQL 开发者的 PostgreSQL 十条高频差异：标识符、varchar、LIKE/ILIKE、boolean、IDENTITY、UPSERT、RETURNING 与隔离级别

## Entities (2026-12-17 ingest)
- [[Hy-Memory]] — 腾讯混元开源的 Agent 记忆引擎，八层认知分层、办公双层记忆与代码版本演进链，配套 30B-A3B 记忆模型与 MemHub
- [[Ongrid]] — 开源 AIOps 运维 Agent，告警触发后串联可观测性数据与代码仓库定位根因，edge 主动外联、只读工具与写操作审批
- [[Demolab]] — Google Gemini 团队开源的三 Skill 仓库，含并行深度调研、Gemini 前端设计与 Nano Banana 视差站
- [[MiniCPM5]] — 面壁智能 15B-A2.5B MoE 端侧模型，Q4 约 9GB、512K 上下文，可在 16GB 笔记本断网运行
- [[Skydive]] — OpenAI 面向 Mac ChatGPT 的流式 Computer Use 产品，持续共享屏幕与语音，可边看边指挥并随时打断
- [[Freefall]] — MIT 开源的 Skydive 平替，五模式桌面操作，Swift/Rust 客户端与 Python 大脑分离，支持多模型与 MCP
- [[OpenUU]] — 开源单窗口远程控制工具，按应用而非整屏传输，Rust 核心、WebRTC P2P、多平台原生外壳与可自建中继
- [[OpenHands]] — 95.7K+ Star 的 AI 开发平台，在 Docker 沙箱中读改代码、执行命令与跑测试，Agent Canvas 可接入多种编码 Agent
- [[GoogleAntigravity]] — Google 的 Agent 开发平台，Orchestrator 让规划模型与执行模型在同一 Agent 内动态交接
- [[ClipForge]] — 开源 AI 带货短视频工具，从商品图/链接生成多平台竖屏视频，免费快剪与付费 AI 生成分档
- [[Qmd]] — 本地开源检索工具，用三个小 GGUF 模型提供关键词、向量、查询扩展与重排，支撑知识库三集合检索

## Concepts (2026-12-17 ingest)
- [[双系统记忆]] — Hy-Memory 的认知分层机制：按事实、摘要、知识、心智图式、前瞻意图等层级组织记忆，并在写入时消解冲突
- [[代码版本演进链]] — 编码场景的记忆组织方式：追踪代码修改轨迹与因果关系，让 Agent 理解“为什么改成这样”而非只存最终快照
- [[AIOps根因定位]] — 告警触发后把拓扑、指标、日志、链路与代码变更串成证据链，定位到文件/行号/配置的运维分析方法
- [[多代理并行调研]] — 把复杂问题拆成互不重叠子问题，每个子代理独立搜索并核对原始来源，最后汇总 unresolved 的调研模式
- [[端侧模型]] — 在手机、笔记本等本地设备上直接运行的模型，以量化、小参数/稀疏激活换取隐私、离线与零 token 成本
- [[变长字段长度设计]] — 可变长字段应按业务真实上限声明长度：存储差异有限，但过长声明会放大排序内存预估并退化为磁盘排序
- [[ComputerUse交互模式]] — 桌面 Agent 的五种协作方式：后台、接管、演练、引导与实时共享，区别在于是否抢输入、是否执行与感知范围
- [[流式屏幕共享]] — Computer Use 从截图轮次改为持续画面+语音输入，模型可实时观察、被随时打断并连续行动
- [[Java防反编译]] — 通过程序隔离、Class 加密、本地代码与混淆提高 Java 字节码逆向成本的方法体系，无法绝对阻止
- [[PostgreSQL模式]] — PostgreSQL 的 schema 命名空间与 search_path 解析规则；一个数据库可含多个模式，默认只查 "$user", public
- [[知识蒸馏]] — 按知识类型把多篇资料合并成可复用知识卡，并在写入时完成冲突裁决，区别于跟着单篇文档走的摘要
- [[CDN]] — 内容分发网络，把静态与可缓存内容放到边缘节点，缩短访问路径并分担源站带宽，是上亿日活场景的基础设施

## Syntheses (2026-12-17 ingest)
- [[realtime-message-push-selection]] — 实时消息八方案选型：按接收方、投递语义、断线补发与扇出定组合，Web 单向 SSE、手机 APNs/FCM+站内信、服务端 MQ、第三方 Webhook、设备 MQTT
