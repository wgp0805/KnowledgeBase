---
title: "MySQL"
type: entity
tags: [数据库, 关系型]
sources:
  - raw/09-archive/mysql查询时间段数据.md
  - raw/09-archive/mysql查询cpu占用过高的方法.md
  - raw/09-archive/mysql关键字explain解析.md
  - raw/09-archive/springboot整合mybatisPlus.md
  - raw/09-archive/使用Docker在Windows上部署独立MySQL.md
  - raw/09-archive/第00章_写在前面.pdf
  - raw/09-archive/第00章_写在最后.pdf
  - raw/09-archive/第01章_数据库概述.pdf
  - raw/09-archive/第02章_MySQL环境搭建.pdf
  - raw/09-archive/第02章_MySQL的数据目录.pdf
  - raw/09-archive/第03章_基本的SELECT语句.pdf
  - raw/09-archive/第03章_用户与权限管理.pdf
  - raw/09-archive/第04章_逻辑架构.pdf
  - raw/09-archive/第04章_运算符.pdf
  - raw/09-archive/第05章_存储引擎.pdf
  - raw/09-archive/第05章_排序与分页.pdf
  - raw/09-archive/第06章_多表查询.pdf
  - raw/09-archive/第06章_索引的数据结构.pdf
  - raw/09-archive/第07章_单行函数.pdf
  - raw/09-archive/第08章_聚合函数.pdf
  - raw/09-archive/第08章_索引的创建与设计原则.pdf
  - raw/09-archive/第09章_性能分析工具的使用.pdf
  - raw/09-archive/第09章_子查询.pdf
  - raw/09-archive/第10章_创建和管理表.pdf
  - raw/09-archive/第10章_索引优化与查询优化.pdf
  - raw/09-archive/第11章_数据处理之增删改.pdf
  - raw/09-archive/第11章_数据库的设计规范.pdf
  - raw/09-archive/第12章_数据库其它调优策略.pdf
  - raw/09-archive/第12章_MySQL数据类型精讲.pdf
  - raw/09-archive/第13章_事务基础知识.pdf
  - raw/09-archive/第13章_约束.pdf
  - raw/09-archive/第14章_视图.pdf
  - raw/09-archive/第14章_MySQL事务日志.pdf
  - raw/09-archive/第15章_存储过程与函数.pdf
  - raw/09-archive/第15章_锁.pdf
  - raw/09-archive/第16章_变量、流程控制与游标.pdf
  - raw/09-archive/第16章_多版本并发控制.pdf
  - raw/09-archive/第17章_触发器.pdf
  - raw/09-archive/第17章_其它数据库日志.pdf
  - raw/09-archive/第18章_主从复制.pdf
  - raw/09-archive/第18章_MySQL8其它新特性.pdf
  - raw/09-archive/第19章_数据库备份与恢复.pdf
  - raw/09-archive/拼多多二面：为什么要使用 ElasticSearch？和传统关系数据库 MySQL 有什么不同？.md
  - raw/09-archive/Mysql 9.7 到底有多强大？.md
  - raw/09-archive/2026-12-12 - delete后加 limit是个好习惯么 ！.md
  - raw/09-archive/2026-12-15 - MySQL中Varchar（50）和varchar（500）区别是什么.md
last_updated: 2026-12-17
---

## 定义
MySQL 是最流行的开源关系型数据库管理系统之一，以高性能、高可靠性和易用性著称，广泛应用于 Web 应用开发。

## 关键信息
- EXPLAIN 执行计划分析：type（访问类型）、key（使用索引）、rows（扫描行数）、Extra（额外信息）
- SQL 优化：索引优化、覆盖索引、避免 SELECT *、避免隐式类型转换
- 时间段查询：CURDATE()、DATE_FORMAT()、YEAR()/MONTH() 等日期函数
- CPU 过高排查：通过 performance_schema 关联 SQL 语句
- Docker 容器化部署支持数据持久化
- **千万级大表 DDL**：6 种方案应对锁表风险——原生 Online DDL（<1亿行）、停机维护（<100GB）、PT-OSC（触发器）、双写迁移（金融级10亿+）、gh-ost（无触发器TB级）、分区滑动窗口（日志表）。加字段前优先用 JSON 字段预扩展，万亿级表应分库分表
- **B+Tree 索引的模糊搜索短板**：`LIKE '%xx%'` 前置通配符导致 B+Tree 有序性失效，优化器放弃索引走全表扫描；`LIKE 'xx%'` 前缀固定可走索引。覆盖索引可扫更小的二级索引树但本质仍全扫，数据量大照样慢。这是引入 ES 倒排索引解决全文检索的根本原因
- **与 ES 的分工**：MySQL 是"存"的专家（事务、关联、ACID），ES 是"搜"的专家（全文检索、分词、相关度排序）。生产标准架构为 MySQL 主存储 + ES 搜索引擎，通过 Canal 监听 Binlog + MQ 异步同步
- **MySQL 9.7.0 LTS**（2026-04-21 发布，9.x 首个 LTS，5 年 Premier + 3 年 Extended Support）：企业版功能批量下放社区版——复制可观测性（Replication Applier Metrics 线程级延迟指标，可直连 [[Prometheus]]）、Group Replication 流控统计/主选举/资源管理器、OpenTelemetry 遥测、[[HypergraphOptimizer]]（多表 JOIN 执行计划改善，写密集场景可能退化）、[[ProfileGuidedOptimization]]（32GB Buffer Pool 平均提速 12.2%，零配置升级）、[[JSONDualityViews]] DML（社区版从只读变可增删改）。**仍缺失**：向量相似度函数 `DISTANCE()` 仅在 [[HeatWave]]，本地做 RAG 需 [[Percona]] 补丁版或外接 [[向量数据库]]；`innodb_log_file_size`、`innodb_undo_tablespaces` 等旧变量已移除，升级需调配置
- **自增 id 用尽**（2026-11-02 来源：[[摘要-mysql自增id用尽]]）：五种自增 id 达上限行为各异——① **表自增 id**（unsigned int 4 字节）：达 2^32-1 后 AUTO_INCREMENT 不再增长，再插入拿相同 id 报主键冲突（影响可用性不丢数据），频繁插入删除的表可能用完，建表前评估应直接上 `bigint unsigned`；② **InnoDB row_id**（6 字节，仅无主键表）：全局 dict_sys->row_id 到 2^48 归 0 循环，同 row_id 新行**覆盖旧行**（数据丢失影响可靠性）→ 应主动建自增主键，宁可冲突不丢数据（可靠性优于可用性）；③ **Xid**（8 字节，server 层）：global_query_id 纯内存变量重启清零，靠"重启生成新 binlog"保证同 binlog 内唯一，理论上 2^64 次后可能重复但概率极小；④ **InnoDB trx_id**（max_trx_id 8 字节持久化）：只读事务不分配（显示值=指针地址+2^48 临时计算），达 2^48-1 归 0 后出现**必现脏读 bug**（新版本 trx_id=0 < 低水位被判定可见），重启不清零，TPS 50w 约 17.8 年触发，目前无实例达到但理论上必现；⑤ **thread_id**（4 字节）：达 2^32-1 归 0，但唯一数组保证 processlist 不出现重复

### DELETE 加 LIMIT 的工程习惯（2026-12-12，详见 [[摘要-mysql-delete-limit]]）

- 单条删除/更新加 `LIMIT 1` 可在命中后尽早返回；批量删除加 `LIMIT` 可降低写错 SQL 的代价、缩短事务与锁持有时间、避免大删除打满 CPU。
- MySQL 删除加锁基于索引；条件列没索引时，即使只命中一行也可能锁全表。
- 删除大量数据优先“单连接循环、每次 500 行”的串行短事务，而不是一次删 1 万行或 20 个连接并发删；后者会制造锁竞争与死锁风险。
- 清空全表优先 `TRUNCATE`：不逐行删、释放空间、重置自增；`DELETE` 不释放磁盘空间。

### VARCHAR 声明长度与排序性能（2026-12-15，详见 [[摘要-mysql-varchar长度与排序性能]]）

- 100 万行实验里，`varchar(50)` 与 `varchar(500)` 的存储空间、索引覆盖查询、等值/IN 查询耗时基本一致。
- 全表 `ORDER BY name` 差异明显：`varchar(50)` 约 1.498 秒，`varchar(500)` 约 4.875 秒。
- 原因是 MySQL 按字段声明长度预估排序内存；声明过长更容易超出 `sort_buffer_size`，退化为磁盘临时文件排序（`sort_merge_passes` 95 → 645）。
- 结论：可变长字段按业务真实上限收窄长度，重点不在存储，而在排序等内存预估场景；详见 [[变长字段长度设计]]。

## 关联连接
- [[MyBatisPlus]] — ORM 框架
- [[Docker]] — 容器化部署
- [[Oracle]] — 竞品数据库
- [[Mycat]] — 数据库中间件
- [[query-optimization]] — 查询优化
- [[索引优化]] — 索引设计层方法论（10 技巧总纲）
- [[覆盖索引]] — 免回表
- [[索引下推]] — 减少回表
- [[摘要-索引优化10个技巧]] — 来源（索引优化速查）
- [[transaction-management]] — 事务管理
- [[摘要-mysql-course]] — MySQL 完整课程
- [[sharding]] — 分库分表架构
- [[mysql-storage-engine-comparison]] — 存储引擎对比与底层架构
- [[MVCC]] — 多版本并发控制
- [[摘要-mysql查询时间段数据]] — 汇总 MySQL 中按不同时间段（今天、昨天、近7天、本月、…
- [[摘要-Orcale表锁解决方法]] — 介绍 Oracle 数据库中查询表锁和强制解锁的方法，通过 …
- [[摘要-Orcale创建用户和表空间授权过程]] — 记录 Oracle 数据库中创建表空间、创建用户及授权（CO…
- [[摘要-trunc函数用法]] — 介绍 Oracle 数据库中 TRUNC 函数的两种用法：截…
- [[摘要-mysql查询cpu占用过高的方法]] — 介绍定位 MySQL CPU 占用过高问题的排查方法，通过操…
- [[摘要-千万级大表新增字段方案]] — 千万级大表新增字段 6 种方案对比（Online DDL/停机/PT-OSC/双写/gh-ost/分区）
- [[OnlineDDL]] — MySQL 在线表结构变更机制
- [[PT-OSC]] — Percona 在线表结构变更工具
- [[GhOst]] — GitHub 无触发器在线表结构变更工具
- [[双写迁移]] — 金融级零停机数据迁移方案
- [[BPlusTree]] — MySQL 索引底层数据结构
- [[InvertedIndex]] — 对比数据结构（ES 倒排索引）
- [[Elasticsearch]] — 搜索场景搭档
- [[Canal]] — MySQL → ES 同步工具
- [[摘要-拼多多二面-es-vs-mysql]] — 来源（面试视角 ES vs MySQL）
- [[摘要-mysql-9-7-lts]] — 来源（MySQL 9.7 LTS 企业版功能下放社区版）
- [[摘要-mysql自增id用尽]] — 来源（自增 id 用尽：表 id/row_id/Xid/trx_id/thread_id 五类上限行为）
- [[HypergraphOptimizer]] — 9.7 超图优化器（本页提炼概念）
- [[ProfileGuidedOptimization]] — 9.7 PGO 性能优化（本页提炼概念）
- [[JSONDualityViews]] — 9.7 JSON 对偶视图 DML（本页提炼概念）
- [[Percona]] — 基准测试与向量函数补位方
- [[HeatWave]] — 向量相似度函数独占承载
- [[Prometheus]] — 复制指标对接目标
- [[摘要-mysql-delete-limit]] — 来源（DELETE LIMIT 与短事务）
- [[摘要-mysql-varchar长度与排序性能]] — 来源（VARCHAR 声明长度与排序）
- [[变长字段长度设计]] — 长度设计结论
