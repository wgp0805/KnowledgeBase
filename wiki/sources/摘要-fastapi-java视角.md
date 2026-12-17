---
title: "摘要-fastapi-java视角"
type: source
tags: [来源, 原始文件, FastAPI, Python, ASGI, SpringBoot]
sources: ["raw/09-archive/为什么越来越多人用FastAPI？.md"]
last_updated: 2026-12-17
---

## 核心摘要
苏三从 Java 开发者视角拆解 FastAPI：GitHub 80K+ Star，定位高性能 API 框架，核心是 Starlette（ASGI 异步）+ Pydantic（类型校验）驱动的“路由、依赖注入、数据验证”三引擎。WSGI 每请求独占线程，ASGI 在事件循环中调度，因此 I/O 密集场景能用少量线程撑起大量并发。文章给出路径/查询参数、Pydantic 请求响应模型、`Depends` 依赖注入、`async/await`、异步 SQLAlchemy、统一响应、全局异常、中间件与自动 Swagger/ReDoc 文档的完整示例，并列出 TechEmpower 与真实压测数据。结论是 FastAPI 在 AI 模型部署、数据 API、微服务与快速原型上优势明显，但大型全栈、CPU 密集与已有 Java 运维体系仍更适合 Spring Boot；同业务六个月对比中，FastAPI 开发与首轮性能领先，最终因监控告警、日志聚合、错误追踪等非功能能力输给 Spring Boot。

## 关联连接
- [[FastAPI]] — 核心框架
- [[ASGI]] — 异步网关规范
- [[Pydantic]] — 数据校验引擎
- [[SpringBoot]] — 对比框架
- [[Uvicorn]] — ASGI 服务器
- [[苏三]] — 来源作者
