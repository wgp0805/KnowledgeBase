---
title: "摘要-orca-bot群组工作台"
type: source
tags: [来源, Orca, 多Agent, Bot群组, 工作台, 沉默王二]
sources: [raw/01-articles/又一个 Agent 工作台火了：统一管理 Antigravity、Codex，DeepSeek Harness 也能接入。.md]
last_updated: 2026-12-08
---

## 核心摘要

沉默王二 2026-12-07 文章，实测开源 Agent 工作台 [[Orca]]（GitHub 标星 16 万），以 **Bot 群组** 方式统一调度多种 Agent 协作。Orca 不自带模型，直接复用本地已登录的 30+ 种命令行 Agent（Antigravity、Codex、DeepSeek Harness、Claude Code、Pi 等），用统一会话适配层（dialect 适配器 + node-pty 伪终端兜底）把它们接入同一窗口。文章以"一分钟视频创作"为例，在"视频创作"群组里拉入统筹、生图、写稿、生成视频、出片五个 Bot（分别跑在 Antigravity、Codex、Pi 上），通过一句提示词让统筹 Bot 自行拆解任务、派发、回收，全程看板实时展示进度。底层用 SQLite 存群组聊天与派发记录，Bot 人设存 SOUL.md、记忆存 MEMORY.md；并行任务各分配独立 Git worktree 避免互相覆盖；支持 GUI/终端互切、Steer 插话、Rewind 重发、内置浏览器 Design Mode。

## 关键要点
- **定位**：不自带模型、复用已有 Agent 订阅，只做调度这一件事，把多 Agent 协作放进一个工作台
- **Bot 群组**：多 Bot 共享会话与任务面板，统筹 Bot 拆解派发、各 Bot 各司其职，看板分"需要你/等待中/已关闭"三区
- **统一接入**：主流 Agent 用 dialect 适配器拿结构化信息（消息/工具调用/子代理进度/审批），小众/SSH/WSL 工具用 node-pty 伪终端
- **隔离**：并行任务各分配独立 Git worktree，互不覆盖
- **交互**：GUI 与终端互切、Diff 卡片、Steer 插话、Rewind 重发、`/fork` `/btw` 支线、内置浏览器 Design Mode（点选页面元素填 HTML/CSS 发 Agent）
- **用量监控**：底部状态栏显示各 Agent 订阅剩余额度与重置倒计时
- **与既有 Orca 页关系**：补充 Bot 群组协作与多 Agent 同群调度这一新能力维度，更新 Star 数口径

## 关联连接
- [[Orca]] — 本篇主角
- [[AgentTeams]] — Bot 群组协作与任务板机制相关概念
- [[沉默王二]] — 作者
- [[multi-agent-collaboration]] — 多 Agent 协作模式
- [[Worktree]] — 并行任务隔离机制
- [[摘要-orca多agent编排桌面应用]] — 既有来源（编排层定位与自动 worktree）
- [[摘要-orca-ade多agent协作]] — 既有来源
