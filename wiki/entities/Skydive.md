---
title: "Skydive"
type: entity
tags: [OpenAI, ComputerUse, Mac, 实时交互]
sources: ["raw/09-archive/2026-12-15 - 刚刚，OpenAI 发布 Skydive，Computer Use 要变天了！.md"]
last_updated: 2026-12-17
---

## 定义
Skydive 是 OpenAI 面向 Mac 版 ChatGPT 推出的实时 Computer Use 功能：它持续接收屏幕画面与用户语音，让 GPT 在用户说话、操作的同时看屏幕并动手，支持随时打断与边看边指挥。

## 关键信息
- **交互变化**：传统 Computer Use 是“截图 → 模型决策 → 执行 → 再截图”的轮次式；Skydive 改为持续屏幕共享 + 实时语音，模型能看到鼠标移动与界面变化，用户可在操作中途改主意。
- **能力**：可一边看 GPT 操作一边口头指导；能让 GPT 在屏幕上圈出“下一步点这里”；用户看完可以自己点，也可以让 GPT 接手。
- **性能**：OpenAI 公布的 OSWorld 2.1 桌面操作测试中，Skydive 与旧 Computer Use 使用同一 GPT-6.1 Terra，任务成功率接近，但单任务耗时从约 11 分钟降到约 2 分钟。
- **权限与可用性**：需要“设备控制和数据访问”“屏幕录制”两项权限，语音需麦克风权限；目前仅支持 Mac，分批开放给 Pro 与 Business Premium，欧洲经济区、英国、瑞士的 Pro 用户与 Plus 暂不可用；与 ChatGPT Work、Codex 共用额度。
- **边界**：后台持续监听会消耗额度；长任务仍可能做出“像人但没必要”的动作；屏幕内容进入模型带来隐私与提示词注入风险，敏感操作仍需人工把关。

## 关联连接
- [[摘要-openai-skydive]] — 来源
- [[ComputerUse]] — 上位能力
- [[流式屏幕共享]] — 关键机制
- [[OpenAI]] — 开发方
- [[ChatGPT]] — 承载应用
