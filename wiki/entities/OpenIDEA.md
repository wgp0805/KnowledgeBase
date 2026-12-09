---
title: "OpenIDEA"
type: entity
tags: [开源项目, IDE, Rust, AI编程, 编辑器]
sources: [raw/01-articles/开源版 IDEA 来了：169MB 内存，Codex 直接进窗口。。.md]
last_updated: 2026-12-08
---

## 定义

OpenIDEA 是一款用 Rust 重写的原生开源 IDE（GitHub `l0ng-ai/openidea`），完整保留 IntelliJ IDEA 的操作习惯（快捷键、工具窗口、Search Everywhere），同时以极轻量姿态拥抱 AI 编程，将命令行 Agent 直接搬进 IDE 窗口。

## 关键信息

- **核心卖点**：Rust 内核 + 原生界面，性能对标 IntelliJ IDEA 2026.2.3
- **基准测试**（打开约 770 文件的 Python 项目 freqtrade）：
  - 打开项目窗口 0.9 秒 vs IDEA 3.1 秒
  - 达到就绪状态 1.1 秒 vs IDEA 13.2 秒
  - 内存占用 169MB vs IDEA 2011MB（约 1/12）
  - 退出耗时 0.3 秒 vs IDEA 5.9 秒
- **IDE 体验**：左侧项目树、底部工具窗口（Terminal/Run/Database）、Search Everywhere（连按两次 Shift）全部照搬 IDEA 习惯，IDEA 用户零成本迁移
- **60+ 语言开箱即用**：每种语言以独立 TOML 文件（`languages/` 目录）配置高亮、注释、缩进、语言服务器与调试器，拖入文件即有高亮无需配置
- **LSP 智能补全**：每种语言配对应语言服务器，提供补全、跳转定义、悬停提示、诊断；Python 优先 basedpyright，未装自动回退 pyright
- **工具窗口与调试**：内置 Terminal、Database（SQL 查询）、HTTP Client（`.http` 文件发请求存历史）、Run/Debug（适配 debugpy、JVM 系调试协议）
- **Vim 模式**：内置 Vim 模拟器，支持 `.vimrc`/`.openideavimrc` 配置文件与 `map`/`nmap`/`imap` 映射；提供快捷键冲突仲裁表格，逐个指定交 Vim 或 IDE 处理
- **键位方案**：内置 IntelliJ IDEA / VS Code / Eclipse 的 macOS/Windows 键位，可切换
- **命令行 Agent 开发（核心亮点）**：支持 15 个 Agent——Claude Code、Codex、Gemini CLI、GitHub Copilot、Cursor、OpenCode、Kimi CLI、Qwen Code 等；每段对话组织为"任务"，可在独立 Git worktree（分支以 `agent/` 开头）运行或直接在当前项目动手；支持多任务并行，完成后逐条展示 diff，不满意可追问或复制任务重跑
- **主题**：内置 Islands Light/Dark、High Contrast、Solarized、One Light/One Dark 等，编辑器与界面配色可独立设置
- **构建**：源码构建需 Rust 1.96、Node 22、pnpm、Tauri，`pnpm install && pnpm tauri dev`

## 关联连接
- [[摘要-openidea-开源ide]] — 来源
- [[终码一生]] — 来源作者
- [[Rust]] — 重写内核语言
- [[LSP]] — 智能补全底层协议
- [[Vim]] — 内置模拟器对应编辑器
- [[Tauri]] — 桌面端构建框架
- [[ClaudeCode]] — 可接入的 Agent
- [[Codex]] — 可接入的 Agent
- [[IntelliJIDEA]] — 对标并保留习惯的 IDE
