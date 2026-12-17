---
title: "PostgreSQL模式"
type: concept
tags: [PostgreSQL, schema, search_path, 数据库结构]
sources: ["raw/09-archive/PGSQL-001-环境与psql基础.md", "raw/09-archive/PGSQL-002-PostgreSQL与MySQL核心差异.md"]
last_updated: 2026-12-17
---

## 定义
PostgreSQL 的“模式”（schema）是数据库内部的命名空间，相当于数据库里的文件夹：一个数据库可以包含多个模式，一个模式可以包含表、视图、函数等对象。完整表名是 `库.模式.表`，而 MySQL 是 `库.表` 两层结构。

## 关键信息
- **三层结构**：连接 → 数据库 → 模式 → 表；不指定模式建表时默认放到 `public`。
- **search_path**：表名不写模式时，PostgreSQL 按 `search_path` 从左到右查找，默认是 `"$user", public`；`device` 在 `netops` 模式里时，只敲 `\dt` 或 `SELECT * FROM device` 会找不到。
- **三种访问写法**：全限定名 `netops.device`；`SET search_path TO netops` 后查短名；`SET search_path TO netops, public` 同时保留 public。
- **标识符规则**：不加双引号的标识符会被压成小写；需要保留大小写或含空格时用双引号；单引号只能做字符串，不能做标识符。
- **模板库**：`template1` 是可改的默认模板，`CREATE DATABASE` 复制它；`template0` 是只读干净模板，改编码/排序规则时才用。
- **工程价值**：模式可用于多租户、按业务域隔离、把扩展对象与业务表分开；但跨模式查询要显式写模式名，权限与备份策略也要按模式规划。

## 关联连接
- [[PostgreSQL]] — 所属数据库
- [[MySQL]] — 两层结构对照
- [[摘要-postgresql环境与search-path]] — 来源
- [[摘要-postgresql与mysql核心差异]] — 来源
