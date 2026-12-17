---
title: "Freefall"
type: entity
tags: [ComputerUse, 开源, Mac, 桌面Agent, MIT]
sources: ["raw/09-archive/2026-12-16 - 平替 Skydive，动动嘴就能让 AI 操控你的电脑。.md"]
last_updated: 2026-12-17
---

## 定义
Freefall 是 MIT 协议开源的桌面 Computer Use 工具，被视为 Skydive 的开源平替：它把“手眼”（录屏、收音、读界面、点击）与“大脑”（模型调用、规划、安全检查）拆成两个进程，支持后台操作、接管、演示与试运行。

## 关键信息
- **五种模式**：Background 在后台操作、不抢鼠标；Drive 接管鼠标键盘；Dry-run 只标出要点的位置、不真正点击；Guide 在屏幕上圈按钮、画箭头并标注步骤；Live 预览版把声音与屏幕实时发给 Gemini Live 等模型。
- **两进程架构**：Mac 客户端用 Swift，Windows/Linux 预览版用 Rust，负责 ScreenCaptureKit 录屏、收音、读 macOS 辅助功能树与点击；Python 大脑负责模型调用、步骤规划与安全检查；两者用本机 WebSocket 传 JSON 指令和二进制画面，每帧前加 13 字节帧头。
- **画面与控件**：只在画面变化时发新帧，Mac 最早用 32×20 采样点，后来加密到 256×160；模型可只报控件编号（默认最多 150 个），客户端点击前复核名称、类型、所属进程、位置与大小，控件消失或偏移就不点。
- **安全设计**：本地规则先过一遍，部分操作再交决策模型打分；发送、删除、提交、付款等按钮无论风险分多低都要人工确认；输入含换行符也要确认；提示词注入触发的 `rm -rf`、`sudo` 等命令由本地规则拦截；连按两次 Esc 可紧急停止。
- **可靠性与模型**：用偏移量去重、乱序等待、重试后重新看屏幕再规划；模型可接 DeepSeek API、Ollama 本地视觉模型，也能借用已登录 Codex CLI 的套餐额度；Codex 可通过 MCP 调用 Freefall，Freefall 也可调用 Codex。
- **本地语音**：可下载 Whisper 在本地把语音转文字；本地语音识别与 Live 模式二选一；云端规划时文字与屏幕画面仍会发出去。
- **边界**：macOS 版未做开发者签名与公证，首次打开需在隐私与安全性里允许；Windows/Linux 预览版功能不完善；项目年轻，仍需观察。

## 关联连接
- [[摘要-freefall-开源computer-use]] — 来源
- [[ComputerUse]] — 上位能力
- [[ComputerUse交互模式]] — 五种模式
- [[流式屏幕共享]] — 持续画面输入
- [[审批设计]] — 本地确认规则
- [[提示词注入防御]] — 屏幕内容攻击面
