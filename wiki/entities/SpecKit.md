---
title: "SpecKit"
type: entity
tags: [AI编程, 规范驱动, GitHub官方, 七阶段]
sources: [raw/09-archive/Superpowers、OpenSpec、Spec-Kit 傻傻分不清楚.md, raw/01-articles/DSH 智能体团队协作实战：按角色分模型与 spec-kit 接入分析.md]
last_updated: 2026-12-08
---

## 定义

**Spec-Kit** 是 **GitHub 官方出品** 的规范驱动开发（Spec-Driven Development）工具包，于 2025 年 8 月发布。它的核心主张是：**规范不只是"指导文档"，而是可执行的——能直接生成工作代码**（Specifications become executable）。

## 关键信息

- **GitHub**：<https://github.com/github/spec-kit>
- **官方背书**：GitHub 官方维护
- **数据**（截至 2026-06）：115K+ Star、10.2K Fork，2026 年增长最快 AI 工具项目之一
- **支持 AI 代理**：25+ 种（Claude Code、GitHub Copilot、Cursor、Gemini CLI 等）
- **技术栈**：Python（基于 `uv`）
- **适用项目**：偏 **绿地项目（greenfield）**，对已有代码库适配不如 OpenSpec 自然

### 七阶段流水线

| 阶段 | 命令 | 作用 |
| --- | --- | --- |
| 宪法 | `/speckit.constitution` | 定义项目级治理原则（代码质量、测试、UX、性能） |
| 规范 | `/speckit.specify` | 描述功能需求（关注 What/Why，不涉及技术栈） |
| 计划 | `/speckit.plan` | 制定技术方案（技术栈、架构、API 契约） |
| 任务 | `/speckit.tasks` | 拆解可执行任务清单 |
| 分析 | `/speckit.analyze` | 一致性检查 |
| 实现 | `/speckit.implement` | 执行实现 |
| —— | —— | 每阶段输入输出明确，像工厂流水线 |

### 安装

```bash
# 安装 uv（[[uv]]，Astral 出品的 Python 包管理器）
curl -LsSf https://astral.sh/uv/install.sh | sh
# 安装 Specify CLI
uv tool install specify-cli --from
```

### 优缺点

- ✅ GitHub 官方背书，长期维护有保障
- ✅ 规范可执行，直接生成工作代码
- ✅ 项目宪法机制从顶层约束 AI 行为
- ❌ 学习曲线陡峭
- ❌ Python/uv 技术栈对 Java 开发者有门槛
- ❌ 对棕地项目适配不如 OpenSpec

### 接入 Agent Teams 的协作增益（2026-12-07，详见 [[摘要-dsh-智能体团队协作]]）
spec-kit 的交接方式本就是**文件交接**（`spec.md`/`plan.md`/`tasks.md`），与 [[AgentTeams]] 的队友不共享对话历史、只能读文件和工作区天然互补——Team 的「上下文隔离」在此流程里是纯收益，因为交接面已由文件承担。
- **`tasks.md` → 可认领任务板**：文档变成带 `blocked_by`、owner、`writeScopes` 的共享任务，谁在做、卡在哪个依赖、改哪些文件都可见；`[P]` 并行标记可直接映射成无依赖并行任务
- **implement 阶段真正并行**：按任务分组并行实现，Lead 只做集成验收（跑测试、看 diff）；专设 reviewer 队友做实现与审查分离，避免写的人自己验收自己
- **主会话不被污染**：plan/implement 阶段读大量代码放到队友独立上下文，主会话只保留 spec、任务板和结论，长项目不会因上下文爆满被迫提前切段
- **开关姿势**：constitution/specify/clarify 保持单会话（一致性要求最高、token 不划算）；plan 可派队友深读出 `plan.md`；implement 是主战场（按 [P] 分组派 2–4 个实现队友 + 1 个 reviewer）
- **两条硬规矩**：队友之间靠**文件交接**而非对话记忆；spec 变更必须**显式广播**（`send_message` 通知所有在线实现者）

## 关联连接

- [[Superpowers]] — 兄弟方案，管"怎么干"
- [[OpenSpec]] — 兄弟方案，管"改了什么"
- [[规范驱动开发]] — 方法论
- [[GitHub]] — 出品方
- [[VibeCoding]] — 共同要解决的现象
- [[ClaudeCode]] — 主要承载平台
- [[摘要-superpowers-openspec-speckit对比]] — 来源
- [[摘要-dsh-智能体团队协作]] — 来源（接入 Agent Teams 的协作增益）
- [[AgentTeams]] — 接入的协作编排模式
- [[uv]] — 安装依赖的 Python 包管理器

### 对比视角：mattpocock/skills 的批评
[[MattPocock]] 的 `mattpocock/skills` 仓库将 Spec-Kit 归类为"接管流程"的重量级框架，与 GSD、BMAD 一同批评。其核心论点是：Spec-Kit 尝试通过"拥有流程"来帮助用户，但代价是用户失去控制权，且流程本身出现 bug 时难以排查。Matt 主张的替代方案是"小、可改、可组合、跨模型"的 skill 集合，用户保留控制权，skill 作为纪律而非框架。
