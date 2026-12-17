---
title: "摘要-postgresql与mysql核心差异"
type: source
tags: [来源, 原始文件, PostgreSQL, MySQL, SQL方言, 数据库选型]
sources: ["raw/09-archive/PGSQL-002-PostgreSQL与MySQL核心差异.md"]
last_updated: 2026-12-17
---

## 核心摘要
这篇面向 MySQL 开发者的 PostgreSQL 差异清单给出十条高频结论：标识符不加双引号会被压成小写，单引号只能做字符串；`varchar(n)` 显式 CAST 会截断，而 INSERT/UPDATE 进列会报错；`LIKE` 大小写敏感，不敏感要用 `ILIKE`；`boolean` 接受 `true/false/'t'/'f'` 等字符串形式，但不接受整数 0/1；自增主键默认用 `BIGINT GENERATED ALWAYS AS IDENTITY`，需要手动给 id 时用 `BY DEFAULT`，新项目别用 `serial`；`ON CONFLICT (列)` 的前提是该列有主键或 UNIQUE 约束，`EXCLUDED` 指本次想插入但冲突的行；INSERT/UPDATE/DELETE 都支持 `RETURNING`；PostgreSQL 的 DDL 可回滚；默认隔离级别是 `READ COMMITTED`，MySQL 默认 `REPEATABLE READ`。文章还比较 JSONB、UUID、分页与代理主键/业务主键，并给出常见坑与速查表。

## 关联连接
- [[PostgreSQL]] — 核心数据库
- [[MySQL]] — 对照数据库
- [[PostgreSQL模式]] — schema 与标识符
- [[PG数据类型]] — 类型差异
- [[postgresql-primary-key-autoincrement]] — 主键自增专题
