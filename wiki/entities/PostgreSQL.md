---
title: "PostgreSQL"
type: entity
tags: [数据库, 开源, 关系型数据库]
sources: [raw/09-archive/PostgreSQL这么多优势，为什么还要使用MySQL？？.md, raw/09-archive/2026-08-20-LangGraph+PostgreSQL 会话记忆持久化存储 - lyshark.md, raw/09-archive/2026-08-20-装闭 RenoPit 源码解析（14）：Demo模式、健康检查与Docker部署 - fthux.md, raw/09-archive/为什么越来越多人放弃 MySQL 转而用 PostgreSQL？.md, "raw/09-archive/PGSQL-001-环境与psql基础.md", "raw/09-archive/PGSQL-002-PostgreSQL与MySQL核心差异.md"]
last_updated: 2026-12-17
---

## 定义

PostgreSQL 是一个功能强大的开源对象-关系型数据库系统，以其可靠性、功能完整性和性能著称。它是国产数据库创新的首选技术底座，国内多家头部科技企业基于 PostgreSQL 构建分布式、云原生或 HTAP 数据库系统。

## 关键信息

**技术优势：**
- **数据类型丰富**：支持 ARRAY、范围类型、复合类型、JSONB 等高级数据类型
- **独立序列对象**：支持真正的 Sequence，可跨表共享，分布式环境下保证唯一性
- **扩展生态强大**：可编程数据库，支持 TimescaleDB、pg_trgm、Citus 等扩展
- **性能监控完善**：内置 pg_stat_activity、pg_stat_statements、pg_locks 等统计视图
- **复制机制成熟**：支持流复制（同步/异步）、逻辑复制、WAL 机制
- **MVCC 实现优秀**：每行存储多个版本，读写完全隔离，支持可串行化快照隔离
- **开源彻底**：BSD-like 许可证，完全自由，由基金会主导

**国产数据库基于 PostgreSQL 的产品：**
- 腾讯云 TDSQL PG 版（TBase）
- 阿里云 PolarDB for PostgreSQL
- 华为云 GaussDB（openGauss）
- 杭州易景数通 openHalo

**作为 AI Agent 记忆持久化载体：**
- LangGraph 官方推荐的会话记忆数据库，配合 [[PostgresSaver]]（Checkpointer）与 [[PostgresStore]]（Store）实现企业级记忆体系
- `checkpointer.setup()` 自动创建 checkpoints/checkpoint_blobs/checkpoint_writes/checkpoint_migrations 四张表
- 长期记忆存储在 langgraph_store 表，支持语义检索（依赖 [[pgvector]] 扩展）
- 在 [[RenoPit]] 项目中作为核心依赖，健康检查执行 `SELECT 1` + 连接池状态

### 云梯 SaaS 的 RLS 与多库实践（2026-11-05，详见 [[摘要-云梯saas智能客服]]）
[[云梯智能客服系统]]用 PostgreSQL 17 承载 6 个独立数据库（user_db/tenant_db/customer_db/billing_db/ops_db/ai_db）共 87 张表：
- **RLS 作为多租户第三道防线**：customer_db 对带 `tenant_code` 的表 `ENABLE/FORCE ROW LEVEL SECURITY`，连接借出时 `set_config('app.tenant_code', ...)`，SQL 忘写租户条件也不会越权（详见 [[RLS]]）
- **禁止跨库外键**，跨服务关联通过业务键与内部接口完成
- **原子序号**：`UPDATE session SET last_msg_seq = last_msg_seq + 1 ... RETURNING last_msg_seq` 保证并发下会话内消息序号唯一
- **幂等与并发控制**：大量使用唯一约束、条件更新（`export_time IS NULL`）、UPSERT 解决真实并发
- **类型选择**：金额用 NUMERIC 避免浮点误差、状态/类型用 SMALLINT + CHECK、业务 ID 用雪花算法、审计时间用服务端时间

### AI 时代的选型论点：少维护一套系统（2026-11-17，详见 [[摘要-放弃mysql转用postgresql]]）
- **排名数据**：Stack Overflow 2026 开发者调查（12,061 人）PostgreSQL 使用率 57.9% vs MySQL 35.1%，且 2023 年调查就已反超
- **核心论点**：做 AI 应用除业务数据外还要存文档、做搜索、做向量检索——PostgreSQL 加扩展即可满足，**少部署一套搜索/向量数据库、少做一份数据同步**
- **扩展盘点**：[[pgvector]] 向量检索、PostGIS 地理信息、内置全文检索（中文分词方案要按实际试，词项拆解影响召回）、pg_search（ParadeDB）BM25 扩展、混合检索（见 [[混合检索]]）
- **与业务数据同库的实务要点**：检索 SQL 直接带租户/状态条件（团队编号必须后端从登录态取，不能信任客户端传参）；原文与向量同库用**数据库事务**避免"原文已更新向量只更新一半"；多版本并发用带版本条件更新/行锁或先存待处理版本事务切换；JSONB 放结构不固定字段、常查字段单独建列
- **平台辅助**：Supabase（认证/对象存储/实时订阅组合，元数据入库）、Neon 数据库分支（改表结构先在分支试迁移，但分支数据不自动脱敏）
- **结论口径**：从零做需要检索的 AI 应用可先考虑 PostgreSQL；已跑得好好的 MySQL 项目按需求来

### 模式、search_path 与 MySQL 差异（2026-12-17，详见 [[摘要-postgresql环境与search-path]]、[[摘要-postgresql与mysql核心差异]]）

- **三层结构**：PostgreSQL 是“连接 → 数据库 → 模式（schema） → 表”，MySQL 是“连接 → 数据库 → 表”；一个 PostgreSQL 数据库可装多个模式，表名默认由 `search_path` 决定解析顺序。
- **search_path**：默认 `"$user", public`；自建模式不在路径里时，`\dt` 看不到表，需用全限定名 `netops.device`、`SET search_path TO netops` 或 `SET search_path TO netops, public`。
- **认证分层**：容器内 Unix socket 与宿主机端口映射可能命中不同 `pg_hba.conf` 规则（`local ... trust` vs `host ... scram-sha-256`），按“从上往下第一条命中”生效。
- **高频差异**：标识符不加双引号会转小写；`LIKE` 区分大小写，需不敏感用 `ILIKE`；`boolean` 不接受 0/1；自增主键优先 `GENERATED ALWAYS AS IDENTITY`；`ON CONFLICT` 依赖唯一约束；DML 支持 `RETURNING`，DDL 可回滚；默认隔离级别 `READ COMMITTED`。
- **模板库**：`template1` 可改并作为新建库默认模板，`template0` 是只读干净模板；需要不同编码/区域设置时从 `template0` 建库。

## 关联连接
- [[摘要-云梯saas智能客服]] — 来源（RLS 与多库实践）
- [[云梯智能客服系统]] — 实践项目
- [[RLS]] — 行级安全

- [[摘要-PostgreSQL-vs-MySQL]] — 来源
- [[摘要-放弃mysql转用postgresql]] — 来源（AI 时代选型论点与同库实务）
- [[摘要-langgraph-postgresql-会话记忆持久化]] — 来源（LangGraph 记忆持久化）
- [[摘要-renopit-demo-healthcheck-docker]] — 来源（RenoPit 核心依赖）
- [[PostgresSaver]] — LangGraph Checkpointer 实现
- [[PostgresStore]] — LangGraph Store 实现
- [[pgvector]] — 向量检索扩展
- [[MySQL]] — 对比数据库
- [[TDSQL]] — 腾讯云 PostgreSQL 分支
- [[PolarDB]] — 阿里云 PostgreSQL 分支
- [[GaussDB]] — 华为云 PostgreSQL 分支
- [[MVCC]] — 多版本并发控制
- [[WAL]] — 预写日志机制
- [[JSONB]] — 二进制 JSON 类型
- [[Sequence]] — 数据库序列对象
- [[postgresql-primary-key-autoincrement]] — 主键自增实践：SERIAL/BIGSERIAL、GENERATED AS IDENTITY、存量表改造与 setval 对齐
- [[PG数据类型]] — 类型系统详解：数值/字符/时间/JSONB/数组/范围/网络/枚举，含选型速查与 12 条高频坑
- [[摘要-程序汪-ai漫剧平台项目]] — JSONB 存储
- [[AI漫剧创作平台]] — JSONB 混合存储
- [[摘要-postgresql环境与search-path]] — 来源（psql 三层结构、schema 与 search_path）
- [[摘要-postgresql与mysql核心差异]] — 来源（MySQL 开发者高频差异清单）
- [[PostgreSQL模式]] — schema 与 search_path 专题
