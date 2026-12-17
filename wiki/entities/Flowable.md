---
title: "Flowable"
type: entity
tags: [工作流引擎, BPMN, Java, 开源]
sources: [raw/09-archive/为什么越来越多人使用 Flowable  ？.md, "raw/09-archive/2026-12-12 - SpringBoot 3.x 集成 Flowable 7.x：流程设计、部署、启动及完成实战.md"]
last_updated: 2026-12-17
---

## 定义
Flowable 是一个开源的 Java 工作流引擎，基于 BPMN 2.0 标准，用于管理业务流程、审批流程和任务流转。

## 关键信息
- **起源**：从 Activiti 分叉而来，由 Activiti 核心开发团队创建
- **标准支持**：BPMN 2.0（流程建模）、CMMN（案例管理）、DMN（决策表）
- **核心优势**：
  - 与 Java/Spring 生态深度集成（flowable-spring-boot-starter）
  - 性能优于 Activiti（异步执行器优化、锁粒度、批处理）
  - 支持嵌入式部署和独立部署
  - 中文资料逐渐丰富
- **典型架构**：流程文件（.bpmn20.xml）放在 resources/processes/ 目录，应用启动时自动部署
- **核心 API**：RuntimeService（流程驱动）、TaskService（任务管理）
- **适用场景**：OA 审批、订单流转、工单系统、银行/政务/制造行业内网部署

### Spring Boot 3 + Flowable 7.1 实战（2026-12-12，详见 [[摘要-springboot-flowable-7实战]]）

- **环境**：JDK 21、Spring Boot 3.4.1、Flowable 7.1.0；引入 `flowable-spring-boot-starter`，配置 MySQL/Druid、`async-executor-activate: true` 与 `database-schema-update: true`。
- **线程池**：必须提供名为 `applicationTaskExecutor` 的 `ThreadPoolTaskExecutor`，否则 Flowable 异步任务可能找不到执行器；核心线程数取 CPU 核数，最大线程数约 `core*2+1`。
- **设计部署**：用 `flowable/flowable-ui:6.8.0` 容器画 BPMN，导出 `.bpmn20.xml` 放 `resources/bpmn/`，由 `RepositoryService.createDeployment().addInputStream(...).deploy()` 部署。
- **运行**：`RuntimeService.startProcessInstanceByKey(key, businessKey, variables)` 发起；`TaskService` 查待办、加备注、`complete(taskId)` 完成；`HistoryService` 查历史实例与变量。
- **驳回**：Flowable 不原生记录“被拒绝结束”，实战用运行时变量 `refuseFlag=true` 配合 `deleteProcessInstance(processInstanceId, reason)`，查询时再根据变量显示“审批驳回”。
- **前端坑**：BPMN-JS 连线渲染、Flowable 引擎生成流程图不显示经过节点，是文章记录的两个展示层问题。

## 关联连接
- [[摘要-为什么越来越多人使用Flowable]] — 来源
- [[Activiti]] — 前身项目
- [[Camunda]] — 竞品工作流引擎
- [[BPMN 2.0]] — 流程建模标准
- [[CMMN]] — 案例管理标准
- [[DMN]] — 决策表标准
- [[SpringBoot]] — Java 框架
- [[工作流引擎]] — 核心概念
- [[流程实例]] — 工作流执行单元
- [[任务服务]] — 任务管理服务
- [[运行时服务]] — 流程驱动服务
- [[嵌入式设计]] — 部署模式
- [[摘要-springboot-flowable-7实战]] — 来源（Spring Boot 3 + Flowable 7.1 全链路）
