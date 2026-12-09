---
title: "摘要-dsh-智能体团队协作"
type: source
tags: [来源, DSH, DeepSeekHarness, AgentTeams, spec-kit, 模型路由]
sources: [raw/01-articles/DSH 智能体团队协作实战：按角色分模型与 spec-kit 接入分析.md]
last_updated: 2026-12-08
---

## 核心摘要

整理自一次 DeepSeek Harness（DSH）实际会话的三轮追问，系统解析 DSH 内置的 **Agent Teams（智能体团队协作）** 能力及其与按角色分模型、spec-kit 接入的结合。Agent Teams 给会话加一层"共享任务板 + 协作分工"机制：队友即普通子代理（`subagent`/`subagent_fork` 创建），通过 `team_task_create/get/list/update` 管理持久化任务、`blocked_by` 声明 DAG 依赖、`send_message`/`wait_agent` 通信、CAS 修订防覆盖。文章澄清 **Team ≠ 模型路由**——Team 管协调层，按角色换模型（需求分析用 GLM、UI 用 kimi、编码用 flash）属于子代理模型路由，需满足授权路由、必须 spawn、后端支持 `agentOptions` 三门槛。与 spec-kit 文件交接天然契合：spec-kit 把需求变文件，Team 把文件变并行的人和可追溯进度，收益集中在 implement 阶段（并行实现 + reviewer 审查分离）。成本上总 token 升 1.5–3 倍、主会话峰值降 30–50%。

## 关键要点
- **Agent Teams 机制**：共享任务板（持久化、按会话保存、根会话独改）、DAG 依赖、CAS 并发控制、成员通信与发现、writeScopes 仅警告
- **边界**：共享工作目录无 worktree 隔离、无跨进程/远程/自动合并/文件锁、任务变化不自动唤醒队友
- **模型路由三门槛**：provider+model 精确授权、必须用 `subagent`（spawn，fork 关闭了路由字段）、后端支持 `agentOptions`；路由按会话创建时记录，改设置通常要新开会话
- **spec-kit 契合点**：文件交接（spec.md/plan.md/tasks.md）与 Team 上下文隔离互补；implement 是主战场（按 [P] 分组并行 + reviewer），constitution/specify/clarify 保持单会话
- **成本结构**：总消耗升 1.5–3 倍、主会话峰值降 30–50%、跨模型混用损失缓存复用、Team 自身开销小幅持续
- **两条硬规矩**：队友靠文件交接不靠对话记忆；spec 变更必须显式广播

## 关联连接
- [[DeepSeekHarness]] — 实现载体（DSH 内置 Agent Teams）
- [[AgentTeams]] — 本篇提炼的核心概念
- [[SpecKit]] — 文件交接天然契合的流程
- [[模型路由]] — 按角色分模型的子代理路由
- [[多智能体编排]] — 上位编排概念
- [[Subagent]] — 团队成员即子代理
- [[任务调度]] — 任务板与依赖管理
- [[多Agent]] — 所属多智能体范畴
