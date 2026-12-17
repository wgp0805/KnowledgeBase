---
title: "SSE"
type: concept
tags: [SSE, 服务端推送, HTTP, 实时通信]
sources: ["raw/09-archive/实时消息的8种方案.md", "raw/09-archive/2026-10-25 - 还用WebSocket？这才是实时消息推送的正确姿势！轻量好用.md"]
last_updated: 2026-12-17
---

## 定义
SSE（Server-Sent Events）是基于普通 HTTP 的服务端到客户端单向推送协议：服务端返回 `text/event-stream`，之后持续写入文本事件；浏览器原生 `EventSource` 会自动重连，并在重连时带上最后收到的事件 ID。

## 关键信息
- **事件格式**：`id: 1026`、`event: notification`、`data: {...}`，最后必须有一个空行表示事件结束；没有空行很多客户端不会认为事件完成。
- **断点续传**：客户端重连时带 `Last-Event-ID`，服务端只补发该 ID 之后的事件；这是 SSE 最重要的工程价值，但它不是“自带可靠消息”，可靠性来自服务端保留事件。
- **保留窗口**：事件只保留 30 秒时，客户端第二天重连再正确的 `Last-Event-ID` 也补不出来；生产环境通常短断线走 SSE 补发，超过保留窗口触发全量同步或 REST 增量查询。
- **代理缓冲**：Nginx、网关或压缩层可能把事件攒在缓冲区，客户端只看到心跳；需设置 `X-Accel-Buffering: no`，并确认网关不对 `text/event-stream` 做强缓存或统一压缩。
- **连接数**：HTTP/1.1 下同域并发连接有限，开很多标签页会互相挤占；HTTP/2 好一些，但每个标签页仍是一条流，能合并的通知尽量走同一个事件流。
- **鉴权**：浏览器原生 `EventSource` 不能随意加 `Authorization` 头，常见做法是同站 Cookie，或先换短期一次性票据再建连接；不要把长期令牌拼在 URL 上。
- **适用场景**：Web 端订单状态、站内通知、任务进度、日志尾随、AI 流式输出；不适合双向交互与二进制大文件。

## 关联连接
- [[SSE流式输出]] — LLM 流式输出形态
- [[WebSocket]] — 双向通信对照
- [[长轮询]] — 另一种服务端挂起方案
- [[realtime-message-push-selection]] — 八方案选型
- [[摘要-实时消息8种方案]] — 来源
