---
title: "LoopForge"
type: entity
tags: [工具, Agent, 工作流, 腾讯, 开源, MIT]
sources: [raw/09-archive/2026-12-01 - 腾讯在GitHub开源了AI三件套，没一个是模型，但每一个都强的离谱！！.md]
last_updated: 2026-12-01
---

## 定义
LoopForge 是 [[腾讯]] 开源的 Agent 多阶段工作流项目（MIT License，github.com/Tencent/LoopForge），给 CodeBuddy/Codex/Cursor/Claude Code 等 CLI 装上同一套结构化开发流程，让不同工具遵循一致的工程步骤。

## 关键信息
- **多阶段工作流**：理解需求 → 确认边界 → 设计 → 实现 → 独立评审 → 测试交付。
- **交付留痕**：过程与产物归档到 `artifacts` 目录，可追溯。
- **断点续跑**：状态持久化，中断后能接着跑。
- **本地可观测面板**：展示 token 消耗、成本曲线、工具失败率。
- **使用方式**：`npx -y loopforge-cli@latest install codebuddy` 安装；`/start-devflow "任务描述"` 启动流程；`/resume-devflow {task_slug}` 续跑。
- **定位**：腾讯 Agent「三件套」中的**流程层**（知识层 [[WeKnora]]、入口层 [[BrowserSkill]]）。

## 关联连接
- [[腾讯]] — 开源方
- [[CodeBuddy]] — 支持接入的 CLI 之一
- [[WeKnora]] — 同批开源的知识层项目
- [[BrowserSkill]] — 同批开源的入口层项目
- [[摘要-腾讯ai三件套-weknora-browserskill-loopforge]] — 来源
