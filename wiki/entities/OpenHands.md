---
title: "OpenHands"
type: entity
tags: [AI编程, Agent, 开源, Docker, 沙箱]
sources: ["raw/09-archive/2026-12-17 - 这个GitHub上能让AI自己出方案，写代码，修Bug的开源项目火了，Star数已超过95.7K+！.md"]
last_updated: 2026-12-17
---

## 定义
OpenHands 是一个能在授权工作环境里实际动手的开源 AI 开发平台（95.7K+ Star）：它会读项目文件、改代码、执行命令、跑测试，把“出方案—写代码—修 Bug”串成一条连续动作链，而不是只返回代码片段。

## 关键信息
- **典型任务**：从零写一个小型管理系统、给现有项目加登录功能、检查代码错误、分析项目结构并产出技术文档、编写并运行测试。
- **Agent Canvas**：新版把 OpenHands 变成开发者控制中心，可统一管理和使用 Claude Code、Codex、Gemini CLI、OpenCode 等兼容 Agent，避免被单一实现锁死；Node.js 支撑 Canvas 运行环境。
- **Docker 沙箱**：AI 的操作被限制在指定工作目录与容器内，碰不到宿主机文件系统；沙箱只解决“它能碰什么”，不解决“它做得对不对”。
- **技术栈**：Python 负责 AI Agent 与后端逻辑，TypeScript 做前端与客户端，Node.js 支撑 Agent Canvas，Docker 负责容器化与隔离执行，LLM 通过 API 接入。
- **本地启动**：准备 Docker 与模型 API 后，用 `docker run` 暴露 `127.0.0.1:8000`，挂载 `openhands-state` 与 `$HOME/projects`，浏览器打开 `/canvas` 按首次引导配置 Agent、执行环境与模型；公网部署必须补访问认证、网络隔离与执行权限。
- **价值**：对个人开发者可处理重复性维护任务，对团队可做代码审查与测试辅助，对研究 Agent 架构的人是一套可拆解、可运行的参考实现。
- **边界**：生成与修改的代码仍需人工审核；不能替代专业开发者；最终能否上生产仍由人判断。

## 关联连接
- [[摘要-openhands-ai开发平台]] — 来源
- [[沙箱]] — 安全边界
- [[Docker]] — 隔离执行载体
- [[Codex]] — Agent Canvas 可接入
- [[ClaudeCode]] — Agent Canvas 可接入
- [[冰河]] — 来源作者
