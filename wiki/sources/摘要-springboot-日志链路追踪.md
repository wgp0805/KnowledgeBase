---
title: "摘要-springboot-日志链路追踪"
type: source
tags: [来源, SpringBoot, 日志, MDC, Logback, 链路追踪]
sources: [raw/01-articles/2026-12-06 - SpringBoot实现日志链路追踪，无需引入组件，让日志定位更方便！.md]
last_updated: 2026-12-08
---

## 核心摘要

终码一生 2026-12-06 文章，演示在 SpringBoot 中**不引入额外组件**，仅靠 SLF4J 的 MDC（Mapped Diagnostic Context）+ [[Logback]] 实现日志链路追踪。核心思路：用自定义拦截器 `LogInterceptor` 在请求进入时生成 `TRACE_ID`（UUID 或客户端传入）写入 MDC，Logback 配置在日志格式中输出 `[%X{TRACE_ID}]`，从而把同一次业务调用链上的日志串成一条线，配合 `grep TRACE_ID` 即可完整检索整条链路。针对子线程丢失 TraceId 的问题，通过自定义 `ThreadPoolTaskExecutor`（重写 `execute`/`submit`）在提交任务时把父线程的 MDC 上下文复制给子线程（`ThreadMdcUtil.wrap`），解决异步场景下链路断裂。

## 关键要点
- **核心机制**：`LogInterceptor` 的 `preHandle` 生成 TRACE_ID 并 `MDC.put`，`afterCompletion` 清理；Logback `PatternLayoutEncoder` 格式加 `[%X{TRACE_ID}]`
- **日志检索**：`grep TRACE_ID info.log` 或 `grep -10 TRACE_ID info.log`（上下 10 行）串联整条链路
- **子线程问题**：默认线程池子线程丢失 TRACE_ID；需自定义 `MyThreadPoolTaskExecutor` 重写 `execute`/`submit`，用 `ThreadMdcUtil.wrap(task, MDC.getCopyOfContextMap())` 复制父线程上下文
- **无需组件**：仅依赖 spring-boot-starter-web / logging + lombok，不引入 SkyWalking 等 APM 平台
- **与 APM 的关系**：属于轻量级日志侧链路串联方案，与 [[distributed-tracing]] 中 SkyWalking/Hera 等 APM 互为补充；不接 APM 时这是最轻量的链路串联方式

## 关联连接
- [[Logback]] — 日志输出框架（配置 TRACE_ID 格式）
- [[SLF4J]] — MDC 提供方
- MDC — 诊断上下文映射（核心机制，无独立页面，以纯文本提及）
- [[SpringBoot]] — 宿主框架
- [[distributed-tracing]] — 上位链路追踪概念
- [[终码一生]] — 作者
