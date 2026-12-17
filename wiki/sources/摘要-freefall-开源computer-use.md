---
title: "摘要-freefall-开源computer-use"
type: source
tags: [来源, 原始文件, Freefall, ComputerUse, 开源]
sources: ["raw/09-archive/2026-12-16 - 平替 Skydive，动动嘴就能让 AI 操控你的电脑。.md"]
last_updated: 2026-12-17
---

## 核心摘要
王二AI 介绍 Skydive 的开源平替 [[Freefall]]（MIT，开源两天 1.1 万 Star）。它提供五种交互模式：Background 在后台操作、不抢鼠标；Drive 接管鼠标键盘；Dry-run 只标出点击位置不执行；Guide 在屏幕上圈按钮、画箭头并给步骤；Live 预览版把声音与屏幕实时发给模型。技术上把“手眼”和“大脑”拆成两个进程：Mac 客户端用 Swift、Windows/Linux 预览版用 Rust，负责录屏、收音、读辅助功能树与点击；Python 大脑负责模型调用、规划与安全检查，二者用本机 WebSocket 传 JSON 指令和二进制画面。Mac 用 ScreenCaptureKit 持续录屏，画面变化才发帧；控件优先报编号（默认最多 150 个）并在点击前复核名称、类型、位置。安全上叠加本地规则、决策模型风险分与本地确认规则，发送/删除/提交/付款和带换行输入必须人工点头；还处理重复帧、乱序偏移量、重连风暴与提示词注入。模型可接 DeepSeek、Ollama，也能借用 Codex 额度，并可双向 MCP 调用。

## 关联连接
- [[Freefall]] — 核心项目
- [[ComputerUse]] — 上位能力
- [[ComputerUse交互模式]] — 五种模式
- [[流式屏幕共享]] — 持续画面输入
- [[审批设计]] — 本地确认规则
- [[提示词注入防御]] — 屏幕内容攻击面
