---
title: "Orchestrator（编排器）"
type: concept
tags: ["Orchestrator", "Multi-Agent", "双模型", "Antigravity"]
sources: ["raw/09-archive/Google Antigravity 学会用 Orchestrator 模型编排器，大大节省 Token！！.md"]
last_updated: 2026-12-17
---

# Orchestrator（编排器）

编排器有两条常见路线：

- **多 Agent 调度**：主 Agent 负责拆任务、派活、收结果，子 Agent 只管干自己那份；四步流程是任务拆解 → 并行派发 → 结果收集 → 综合输出。
- **单 Agent 双模型协同**：[[GoogleAntigravity]] 的 Orchestrator 不启动多个独立 Agent，而是在同一个 Agent 内让规划模型与执行模型动态交接控制权——规划模型理解需求、探索代码库、写计划与审查进度，执行模型负责搜索、编辑文件、跑构建与测试；执行遇阻交回规划模型重规划，长任务或用户插话时规划模型审查进度。整个“规划—执行—反馈—审查”闭环在单次响应内完成。

它与 [[模型路由]] 的区别是：Router 按提示词选一个模型处理整个任务；Orchestrator 让两个模型在同一任务中协同，并按执行情况动态换手。

## 关联连接
- [[Multi-Agent]] — 多 Agent 调度路线
- [[AI-Agent]] — 上位概念
- [[沉默王二]] — 相关作者
- [[GoogleAntigravity]] — 单 Agent 双模型协同实现
- [[摘要-antigravity-orchestrator]] — 来源
- [[Gemini]] — 可选的规划/执行模型
- [[模型路由]] — 对照机制
