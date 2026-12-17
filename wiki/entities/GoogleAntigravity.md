---
title: "GoogleAntigravity"
type: entity
tags: [Google, AI编程, IDE, Orchestrator, Gemini]
sources: ["raw/09-archive/Google Antigravity 学会用 Orchestrator 模型编排器，大大节省 Token！！.md"]
last_updated: 2026-12-17
---

## 定义
Google Antigravity 是 Google 的 AI 编程环境/IDE，核心特色之一是 Orchestrator 模型编排器：在同一个 Agent 内让规划模型与执行模型动态交接控制权，以较低 Token 成本兼顾复杂任务的规划质量与执行速度。

## 关键信息
- **Orchestrator 角色分工**：规划模型负责理解需求、探索代码库、消除歧义、编写计划与审查进度；执行模型负责搜索、编辑文件、运行构建与测试、验证结果。
- **可选模型**：规划模型可选 Gemini 4 Neon（默认）、Gemini 4 Carbon、Claude Opus 5.5；执行模型可选 Gemini 4 Hydrogen（默认）、Gemini 4 Neon、Claude Sonnet 5.5。
- **动态交接**：执行遇到阻碍或计划外问题，控制权交回规划模型重规划；长任务或用户中途插话时，规划模型审查进度并决定结束、继续或重规划；整个闭环在单次响应内完成，不需要用户手动切模型。
- **不是 Router**：Orchestrator 不会按提示词只选一个模型处理整个任务，也不是启动多个独立 Agent；同一模型若规划/执行思考级别不同仍会交接，思考级别相同则整任务交给该模型。
- **配置入口**：App 的 Settings → Model → Orchestrator Settings、会话模型选择器的 Orchestrator 悬停菜单、CLI 的 `/model` 命令；仅对订阅会员开放，免费用户不可用。
- **价值**：让高成本推理模型只做规划与审查，把搜索、编辑、构建、测试交给更快的模型，从而在保证任务质量的同时降低 Token 消耗。

## 关联连接
- [[摘要-antigravity-orchestrator]] — 来源
- [[Orchestrator]] — 编排机制
- [[Gemini]] — 规划/执行模型
- [[模型路由]] — 对照概念
- [[TokenEfficiency]] — 核心收益
