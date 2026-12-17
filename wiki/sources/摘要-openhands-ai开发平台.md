---
title: "摘要-openhands-ai开发平台"
type: source
tags: [来源, 原始文件, OpenHands, AI编程, Agent, 沙箱]
sources: ["raw/09-archive/2026-12-17 - 这个GitHub上能让AI自己出方案，写代码，修Bug的开源项目火了，Star数已超过95.7K+！.md"]
last_updated: 2026-12-17
---

## 核心摘要
冰河介绍 [[OpenHands]]（95.7K+ Star）：它不是代码问答工具，而是在授权工作环境里实际读项目文件、改代码、执行命令、跑测试的 AI 开发平台。典型任务包括从零写小型管理系统、给现有项目加登录、检查错误、分析项目结构与编写运行测试。新版 Agent Canvas 把自身变成开发者控制中心，可统一接入 Claude Code、Codex、Gemini CLI、OpenCode 等兼容 Agent，避免被单一实现锁死。安全边界靠 Docker 容器：AI 只能操作挂载的工作目录与容器，碰不到宿主机文件系统。技术栈为 Python（Agent 与后端）+ TypeScript/Node.js（前端与 Canvas）+ Docker；本地可用一条 `docker run` 暴露 127.0.0.1:8000 启动，公网部署必须补访问认证、网络隔离与执行权限。文章强调沙箱只解决“能碰什么”，不解决“做得对不对”，代码仍需人工审核。

## 关联连接
- [[OpenHands]] — 核心项目
- [[沙箱]] — 安全边界
- [[Docker]] — 隔离执行载体
- [[Codex]] — Agent Canvas 可接入
- [[ClaudeCode]] — Agent Canvas 可接入
- [[冰河]] — 来源作者
