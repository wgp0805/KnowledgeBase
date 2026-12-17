---
title: "摘要-springboot-flowable-7实战"
type: source
tags: [来源, 原始文件, Flowable, BPMN, SpringBoot, 工作流]
sources: ["raw/09-archive/2026-12-12 - SpringBoot 3.x 集成 Flowable 7.x：流程设计、部署、启动及完成实战.md"]
last_updated: 2026-12-17
---

## 核心摘要
文章以 JDK 21、Spring Boot 3.4.1、Flowable 7.1.0 演示完整审批链路：引入 `flowable-spring-boot-starter`，配置 MySQL/Druid 与 `async-executor-activate`、`database-schema-update`，并提供名为 `applicationTaskExecutor` 的线程池，避免 Flowable 异步任务缺少执行器。流程设计用 Flowable UI 6.8 容器画 BPMN，导出 `.bpmn20.xml` 后由 `RepositoryService` 部署；随后演示查询流程定义、`RuntimeService.startProcessInstanceByKey` 发起、`TaskService` 查询与完成任务、`HistoryService` 查询历史与变量。驳回没有原生“拒绝结束”标记，作者用运行时变量 `refuseFlag=true` 配合 `deleteProcessInstance` 记录。文末记录 BPMN-JS 连线渲染与引擎生成流程图不显示经过节点两个前端问题。

## 关联连接
- [[Flowable]] — 核心引擎
- [[BPMN 2.0]] — 流程标准
- [[SpringBoot]] — 集成宿主
- [[工作流引擎]] — 上位概念
- [[流程实例]] — 运行单元
- [[小哈]] — 来源作者
