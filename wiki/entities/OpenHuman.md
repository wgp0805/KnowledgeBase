---
title: "OpenHuman"
type: entity
tags: [开源项目, Agent, 多Agent, Rust, 多租户, SaaS]
sources: [raw/01-articles/2026-12-07 - 这款GitHub标星43K+的开源项目，能同时跑500多个Agent，每一个性能都能发挥到极致！.md]
last_updated: 2026-12-08
---

## 定义

OpenHuman 是一个开源的多 Agent 运行时（GitHub `tinyhumansai/openhuman`，标星 43K+），核心主张是**在一个进程内同时运行数百个 Agent**，以极低的内存与算力成本支撑"一客户一 Agent"的 SaaS 形态。

## 关键信息

- **核心设计**：摒弃"一个 Agent 一个进程"的传统假设，改为**单 runtime 共享进程**跑数百个 Agent；每个 Agent 独立配置模型、工具、记忆和沙箱，但共享同一进程，无 daemon、无 sidecar
- **资源效率（官方实测）**：50 个 Agent 占 223MB，500 个占 1.39GB，**单个 Agent 边际成本约 1.73MB**；线程数不随 Agent 数量暴涨，空闲时 CPU 几乎不涨——一台 10 美元 VPS 跑数百 Agent 在成本上可行
- **静态 Prompt 极小**：仅 4,591 token（对比 Claude Code 约 12,000、Hermes 约 13,200），每次对话重发的固定内容压到对手的三分之一，响应快、内存低
- **缓存命中率**：90.6%（Claude Code 为 56.1%），模型不用每次从头处理重复上下文，省 token 省时间
- **RLM**：内置的 token 压缩方案，把上下文里反复出现的部分压掉
- **Jev 检索**：用小模型在工具库中做检索，1,215 个工具里命中率 86.8%，高于关键词检索的 70.5%
- **SWE-bench 表现（双刃剑）**：同模型同容器跑 10 实例，解决率 7/10，与 Codex 一起垫底（Claude Code / OpenCode / Hermes / DeepSeek Harness 均 10/10）。官方解释"靠每步少干活赢"——省是因为做得少，代价是多步推理、深度排查任务上更容易提前收手
- **协议与安全风险**：协议为 **GPL-3.0**，想嵌入闭源产品对外分销需注意整个客户端须开源；`SECURITY.md` 为空文件，安全披露流程缺失
- **安装**：桌面端提供 macOS `.dmg`、Windows `.msi`/`.exe`、Linux `.deb`/`.AppImage`；终端脚本一键安装；支持 26 家 provider 的 BYOK 及 Ollama / LM Studio / MLX 本地推理
- **Rust 库使用注意**：仓库 455MB、含 21 个 submodule，克隆须加 `--recursive`，否则子模块为空、编译失败
- **选型判断**：适合**跑量**场景（几十上百 Agent 并行、批处理、一客户一 Agent 的 SaaS）；不适合追求**单题正确率**（复杂代码修复、多步推理、深度排查）

## 关联连接
- [[摘要-openhuman-多agent运行时]] — 来源
- [[冰河]] — 来源作者
- [[Jev]] — 内置的工具检索判断模型
- RLM — 内置 token 压缩方案（无独立页面，以纯文本提及）
- [[多Agent]] — 所属品类
- [[AgentRuntime]] — 运行时定位
- GPL-3.0 — 采用的开源协议（无独立页面，以纯文本提及）
