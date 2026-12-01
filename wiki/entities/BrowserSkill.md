---
title: "BrowserSkill"
type: entity
tags: [工具, Agent, 浏览器, 腾讯, 开源, MIT]
sources: [raw/09-archive/2026-12-01 - 腾讯在GitHub开源了AI三件套，没一个是模型，但每一个都强的离谱！！.md]
last_updated: 2026-12-01
---

## 定义
BrowserSkill 是 [[腾讯]] 开源的 Agent 浏览器入口项目（MIT License，github.com/Tencent/BrowserSkill），核心思路是**让 Agent 使用你当前正在用的那个浏览器**——复用你已登录的账号与内网环境，从而绕过自动化浏览器常见的登录/内网权限障碍。

## 关键信息
- **组成**：Rust 编写的 `bsk` CLI + 常驻守护进程 + 浏览器扩展。
- **工作方式**：任务跑在独立的「Agent Window」里，可随时停止；Agent 借用你的标签页时会**先弹确认**；登录、验证码等**交还给人**——作者强调「人在回路」是产品机制而不是提示词约束。
- **代价/风险**：Agent Window **不是安全沙箱**，它以你的登录身份操作，因此只应派发信任的 Agent 任务。
- **隐私**：干净——无强制云、无遥测、扩展不调用任何 AI 厂商。
- **热度**：发布约三个月接近八千星。
- **定位**：腾讯 Agent「三件套」中的**入口层**（知识层是 [[WeKnora]]，流程层是 [[LoopForge]]）。

## 关联连接
- [[腾讯]] — 开源方
- [[WeKnora]] — 同批开源的知识层项目
- [[LoopForge]] — 同批开源的流程层项目
- [[摘要-腾讯ai三件套-weknora-browserskill-loopforge]] — 来源
- [[BrowserUse]] — 同类浏览器自动化（对照）
