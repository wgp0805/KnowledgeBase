---
title: "摘要-clipforge-ai带货短视频"
type: source
tags: [来源, 原始文件, ClipForge, 短视频, 电商, AI生成]
sources: ["raw/09-archive/一个神级 AI 带货短视频生成工具，开源了.md"]
last_updated: 2026-12-17
---

## 核心摘要
程序汪部署并实测开源带货短视频工具 [[ClipForge]]（原名带货剪手，xixihhhh/clipforge，1666 Star，AGPL-3.0，v0.12.0）。上传商品图/商品链接/一句话即可建项目，工具自动提炼卖点、写种草脚本、锁定商品原图不变形，再配画面、配音、字幕与 BGM，输出抖音小店、快手、小红书、视频号、TikTok Shop 规格的竖屏视频。出片分免费快剪（Openverse/Wikimedia 素材 + Edge TTS，本地合成约 2 分钟、0 元）与 AI 生成（自有模型 Key，按秒计费，一条约 5-35 元）。脚本页是花钱闸门：先看口播文案，不满意可重生成或进导演模式精修，确认后才扣费。时间线按片段对应文案，支持 AI 过渡、TTS 音色、字幕烧录、BGM 闪避与单镜头重做；导出默认带 AIGC 标识，支持多平台比例、标题/话题/文案生成与批量出片。技术栈 Next.js 16 + React 19 + Tailwind 4 + 本地 SQLite + FFmpeg，可 Docker 一行启动，也有 Electron、MCP 与 CLI。文章提示 AGPL 授权、AI 档费用、FFmpeg 依赖、只产出待发草稿与合规人工判断。

## 关联连接
- [[ClipForge]] — 核心项目
- [[视频工程]] — 视频生产工程化
- [[Next.js]] — 前端框架
- [[SQLite]] — 本地数据存储
- [[程序汪]] — 来源作者
