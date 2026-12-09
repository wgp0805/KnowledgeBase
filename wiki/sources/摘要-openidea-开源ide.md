---
title: "摘要-openidea-开源ide"
type: source
tags: [来源, OpenIDEA, IDE, Rust, AI编程, 编辑器]
sources: [raw/01-articles/开源版 IDEA 来了：169MB 内存，Codex 直接进窗口。。.md]
last_updated: 2026-12-08
---

## 核心摘要

终码一生 2026-12-04 文章，介绍用 Rust 重写的开源原生 IDE [[OpenIDEA]]（GitHub `l0ng-ai/openidea`），完整保留 IntelliJ IDEA 操作习惯的同时以极轻量姿态拥抱 AI 编程。基准测试（打开 770 文件 Python 项目）：打开 0.9 秒、就绪 1.1 秒、内存 169MB、退出 0.3 秒，全面碾压 IDEA 2026.2.3（3.1 秒/13.2 秒/2011MB/5.9 秒），内存仅约 1/12。它内置 60+ 语言开箱即用高亮、LSP 智能补全、完整工具窗口（Terminal/Database/HTTP Client/Run/Debug）、Vim 模拟器与多套键位方案，核心亮点是**把命令行 Agent 直接搬进 IDE 窗口**——支持 Claude Code、Codex、Gemini CLI 等 15 个 Agent，每段对话组织为"任务"，可在独立 Git worktree 运行或直接在项目动手，多任务并行，完成展示 diff。

## 关键要点
- **核心卖点**：Rust 内核 + 原生界面，性能对标 IDEA 但内存仅 1/12
- **基准数据**：打开 0.9s / 就绪 1.1s / 内存 169MB / 退出 0.3s（vs IDEA 2026.2.3 的 3.1s/13.2s/2011MB/5.9s）
- **IDE 体验**：Search Everywhere、工具窗口、布局与 IDEA 一致，零成本迁移
- **60+ 语言**：TOML 配置高亮/缩进/语言服务器/调试器，拖入即用
- **LSP 补全**：basedpyright 优先、pyright 回退；补全/跳转/悬停/诊断
- **工具窗口**：Terminal、Database、HTTP Client、Run/Debug（debugpy、JVM 调试协议）
- **Vim 模式**：内置模拟器，支持 .vimrc，快捷键冲突仲裁表
- **Agent 开发**：15 个 CLI Agent 进窗口，任务级 Git worktree 隔离，并行运行，diff 展示
- **构建**：Rust 1.96 + Node 22 + pnpm + Tauri

## 关联连接
- [[OpenIDEA]] — 本篇主角
- [[终码一生]] — 作者
- [[Rust]] — 重写内核语言
- [[LSP]] — 智能补全底层协议
- [[Vim]] — 内置模拟器
- [[Tauri]] — 桌面端构建框架
- [[Codex]] — 可接入的 Agent
- [[ClaudeCode]] — 可接入的 Agent
