---
title: "摘要-springboot-netty-im"
type: source
tags: [来源, 原始文件, Netty, WebSocket, 即时通讯]
sources: ["raw/09-archive/2026-12-09 - Spring Boot + Netty 构建高并发即时通讯服务.md"]
last_updated: 2026-12-17
---

## 核心摘要
小哈学Java 以 Spring Boot 3 + Netty 4.2 搭建高并发即时通讯服务，先厘清 BIO/NIO/AIO 与同步异步的边界，再说明 Netty 的单线程、多线程、主从线程模型及 ChannelPipeline 责任链。实时方案对比 Ajax 轮询、长轮询与 WebSocket 后选择 WebSocket。代码层给出 `ChatServer`（bossGroup/workerGroup）、`WSServerInitializer`（HTTP 编解码、聚合、WebSocket 握手、ChatHandler）、`UserChannelSession`（userId 与多 Channel 映射，支持多端在线）和 `ChatHandler`（连接初始化、消息转发、断线清理）。示例聚焦文字消息，明确缺少离线消息、持久化、群聊与多媒体支持，需用 MQ、数据库和消息类型扩展补齐。

## 关联连接
- [[Netty]] — 核心网络框架
- [[SpringBoot]] — 集成宿主
- [[WebSocket]] — 实时双向协议
- [[小哈]] — 来源作者
