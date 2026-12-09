---
title: "摘要-openhuman-多agent运行时"
type: source
tags: [来源, OpenHuman, 多Agent, Rust, 多租户, SaaS]
sources: [raw/01-articles/2026-12-07 - 这款GitHub标星43K+的开源项目，能同时跑500多个Agent，每一个性能都能发挥到极致！.md]
last_updated: 2026-12-08
---

## 核心摘要

冰河 2026-12-07 文章，拆解开源项目 [[OpenHuman]]（GitHub `tinyhumansai/openhuman`，标星 43K+）。它瞄准 SaaS"一客户一 Agent"的成本痛点，摒弃"一个 Agent 一个进程"的传统假设，改为**单进程共享 runtime 跑数百个 Agent**，每个 Agent 独立配模型/工具/记忆/沙箱但共享同一进程。官方实测：50 个 Agent 占 223MB、500 个占 1.39GB，单 Agent 边际成本约 1.73MB，一台 10 美元 VPS 跑数百 Agent 在成本上可行。速度上靠静态 Prompt 仅 4,591 token（对手约 1.2 万–1.3 万）、缓存命中率 90.6%、内置 RLM token 压缩与 Jev 工具检索。但双刃剑：SWE-bench 解决率仅 7/10（与 Codex 垫底），"省是因为做得少"，多步推理与深度排查任务上易提前收手。协议为 GPL-3.0，SECURITY.md 为空，选型需权衡跑量 vs 正确率。

## 关键要点
- **核心设计**：单进程多 Agent，无 daemon/sidecar，每 Agent 独立配置但共享运行时
- **资源效率**：50 Agent 223MB / 500 Agent 1.39GB / 边际 1.73MB，线程数与 CPU 不随 Agent 数暴涨
- **提速手段**：静态 Prompt 4,591 token、缓存命中率 90.6%、RLM 压缩、Jev 在 1,215 工具中命中 86.8%
- **SWE-bench**：解决率 7/10，与 Codex 垫底（Claude Code/OpenCode/Hermes/DeepSeek Harness 均 10/10）；官方文档对比表只放耗时/token/内存/成本，漏掉解决率行
- **协议风险**：GPL-3.0 嵌入闭源产品需整体开源；SECURITY.md 空文件，安全披露缺失
- **安装**：多平台桌面端 + 终端脚本，支持 26 家 provider BYOK 与 Ollama/LM Studio/MLX 本地推理；Rust 库须 `git clone --recursive`（21 个 submodule）
- **选型**：跑量/批处理/一客户一 Agent SaaS 适合；追求单题正确率（复杂修复/多步推理）不适合

## 关联连接
- [[OpenHuman]] — 本篇主角
- [[冰河]] — 作者
- [[Jev]] — 内置工具检索判断模型
- [[多Agent]] — 所属品类
- [[AgentRuntime]] — 运行时定位
- [[KV缓存压缩]] — RLM 的 token 压缩上位概念
