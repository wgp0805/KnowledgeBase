---
title: "摘要-openuu-单窗口远控"
type: source
tags: [来源, 原始文件, OpenUU, 远程控制, Rust]
sources: ["raw/09-archive/2026-12-16 - 又一个好用神器：OpenUU开源远程控制工具.md"]
last_updated: 2026-12-17
---

## 核心摘要
程序汪实测开源远控工具 [[OpenUU]]（onekb/OpenUU，MIT，建仓不到一个月 2942 Star，v0.12.1）。它不传整块桌面，而是把远端单个软件按原尺寸放到本地，macOS 有独立程序坞图标、Windows 有独立任务栏按钮，需要时一键切回整屏。剪贴板与文件双向互通，声音只传该应用的 48kHz 立体声，多台设备窗口可同屏并排；网页端输入 9 位设备码即可通过 WebRTC 点对点控制，手机端是触控工作台。核心 `openuu-core` 用 Rust 实现多路传输、TLS 1.3 + Ed25519 鉴权、Protobuf 与 H.264/HEVC 编解码，七个平台各做原生外壳。连接按局域网 QUIC、P2P 穿透、加密中继顺序尝试，中继打通后可切回直连；可自建 Cloudflare Workers + D1 或 1 核 1G 云服务器。安全上提供零知识密码证明、连续输错封禁、信任设备白名单，Windows 可装 SYSTEM 服务处理锁屏与 UAC。文章提示无付费代码签名、项目年轻、弱网可降到 1 FPS、iOS 只有未签名 IPA。

## 关联连接
- [[OpenUU]] — 核心项目
- [[内网穿透]] — P2P/中继连接背景
- [[开源生态]] — 开源工具定位
- [[程序汪]] — 来源作者
