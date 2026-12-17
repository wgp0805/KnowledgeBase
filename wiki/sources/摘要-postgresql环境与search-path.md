---
title: "摘要-postgresql环境与search-path"
type: source
tags: [来源, 原始文件, PostgreSQL, psql, schema, search_path]
sources: ["raw/09-archive/PGSQL-001-环境与psql基础.md"]
last_updated: 2026-12-17
---

## 核心摘要
这篇 PostgreSQL 17.6 实验笔记从 Docker 容器里的 psql 出发，讲清 PostgreSQL 的“连接 → 数据库 → 模式（schema） → 表”三层结构，对比 MySQL 的“连接 → 数据库 → 表”两层结构。容器内 Unix socket 匹配 `pg_hba.conf` 的 `local all all trust` 免密；宿主机经端口映射进来匹配 `host all all all scram-sha-256` 要密码，因为规则从上往下第一条命中即生效。文章给出 `\l`、`\dn`、`\dt`、`\d`、`\c`、`\q` 等元命令，以及建库、建模式、建表、`GENERATED ALWAYS AS IDENTITY`、`DEFAULT`、`RETURNING` 的完整示例。重点解释 `search_path` 默认是 `"$user", public`，所以只敲 `\dt` 看不到 `netops.device`；可用全限定名、`SET search_path TO netops` 或 `netops, public` 三种写法。文末区分 `template1`（可改默认模板）与 `template0`（只读干净模板）并列出常见坑。

## 关联连接
- [[PostgreSQL]] — 核心数据库
- [[PostgreSQL模式]] — schema 与 search_path
- [[Docker]] — 实验环境
- [[MySQL]] — 两层结构对照
