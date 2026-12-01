---
title: "摘要-quarkus-4-0发布"
type: source
tags: [来源, 原始文件, Quarkus, Java, 云原生, 框架]
sources: [raw/09-archive/2026-11-29 - 夯爆了，Quarkus 4.0 正式发布 ！.md]
last_updated: 2026-11-29
---

## 核心摘要
[[锋哥]]（公众号 java1234）解读 2026-11-25 发布的 **[[Quarkus]] 4.0**——被作者称为 Quarkus 诞生以来最大规模的版本跃升。硬性基线升到 **Java 21**（推荐 25）。主要变化：网络层迁到 **Eclipse Vert.x 5 + Netty 4.2**，异步模型**只保留 Future 去掉回调**，gRPC 改为基于 Vert.x（不再是 gRPC-Java）；CDI 升 **5.0**，新增 `@Reserve`/`@Eager`/`@AutoClose`；REST 对齐 **Jakarta REST 4**；持久化走 **Jakarta Persistence 4.0 + Jakarta Data 1.1**、Hibernate ORM 8；JSON 默认换 **Jackson 3.1**（作者点名这是升级最易踩坑之处）。新增 **Quarkus Data**（Panache + Jakarta Data 仓库接口，ManagedEntity/RecordEntity 两种会话模型，实验状态，与经典 Panache 不能共存）。其他：可选 **HTTP/3**（`quarkus-http3` 与 HTTPS 共用端口 + Alt-Svc）；虚拟线程只需一条构建期配置 `quarkus.rest.blocking.signatures.execution.mode=virtual-thread`（不再需要逐接口 `@RunOnVirtualThread`）；可观测性新增 `quarkus-observation` + `@Observed`；OpenTelemetry 默认采样 100%→10%、OTLP 默认 http/protobuf 端口 4318；TLS 注册表支持后量子密钥交换、实验性 SPIFFE Client、Quarkus Agent MCP。初始化脚本拆成 `schema.sql`/`data.sql`，`import.sql` 弃用。文中给出三个示例：虚拟线程配置、RecordEntity 仓库（`@Find`/`@Query` 编译期生成实现）、`@Observed` 埋点。

## 关联连接
- [[Quarkus]] — 本文主角（4.0 发布）
- [[虚拟线程]] — 4.0 的一等公民
- [[Jackson]] — 升级到 Jackson 3.1
- [[gRPC]] — 改基于 Vert.x
- [[构建期处理]] — Quarkus 的核心架构哲学
- [[锋哥]] — 作者（公众号 java1234）
