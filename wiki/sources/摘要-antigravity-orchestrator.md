---
title: "摘要-antigravity-orchestrator"
type: source
tags: [来源, 原始文件, Antigravity, Orchestrator, 双模型, Token优化]
sources: ["raw/09-archive/Google Antigravity 学会用 Orchestrator 模型编排器，大大节省 Token！！.md"]
last_updated: 2026-12-17
---

## 核心摘要
R哥介绍 [[GoogleAntigravity]] 的 Orchestrator（模型编排器）：它不是按提示词选一个模型的 Router，也不是启动多个独立 Agent，而是在同一个 Agent 内让规划模型与执行模型动态交接控制权。规划模型负责理解需求、探索代码库、消除歧义、写计划与审查进度，可选 Gemini 4 Neon（默认）、Gemini 4 Carbon、Claude Opus 5.5；执行模型负责搜索、编辑文件、跑构建与测试，可选 Gemini 4 Hydrogen（默认）、Gemini 4 Neon、Claude Sonnet 5.5。执行遇到阻碍时控制权交回规划模型重规划，长任务或用户中途插话时规划模型审查进度，整个“规划—执行—反馈—审查”闭环在单次响应内完成。若规划与执行选同一模型但思考级别不同，仍会交接；思考级别相同则整任务交给该模型。Orchestrator 仅对订阅会员开放，可在 App 的 Settings → Model → Orchestrator Settings、会话模型选择器与 CLI `/model` 中配置。

## 关联连接
- [[GoogleAntigravity]] — 承载产品
- [[Orchestrator]] — 编排机制
- [[Gemini]] — 规划/执行模型
- [[模型路由]] — 对照概念
- [[TokenEfficiency]] — 核心收益
