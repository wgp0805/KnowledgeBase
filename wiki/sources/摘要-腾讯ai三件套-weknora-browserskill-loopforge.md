---
title: "摘要-腾讯ai三件套-weknora-browserskill-loopforge"
type: source
tags: [来源, 原始文件, 腾讯, Agent, 开源, WeKnora, BrowserSkill, LoopForge]
sources: [raw/09-archive/2026-12-01 - 腾讯在GitHub开源了AI三件套，没一个是模型，但每一个都强的离谱！！.md]
last_updated: 2026-12-01
---

## 核心摘要
[[冰河]]（公众号「冰河技术」）盘点 2026-12-01 前后腾讯在 GitHub 开源的三个 Agent 配套项目——**没有一个是大模型，但都补齐了 Agent 落地的关键环节**，且全部 MIT、不绑云、无强制遥测。① **[[WeKnora]]（知识层）**：同一知识库提供三种消费形态（RAG 问答带引用 / Agent 推理多步调工具 / 自动生成 Wiki + 知识图谱）；Go 后端 + Vue 前端；八种可插拔向量库（pgvector/ES/Milvus/Qdrant 等）；可接 27 家模型厂商；混合检索 + 重排，GraphRAG 可选；支持四万文档级；近期内置 **MCP Server**（每个工作区 `/<workspace>/mcp` 端点，可发布给 Cursor/Claude Code 当外挂大脑）；docker compose 部署，生产必须内网部署。② **[[BrowserSkill]]（入口层）**：让 Agent 用你**当前正在用的浏览器**（复用登录态/内网环境）；Rust `bsk` CLI + 常驻守护进程 + 浏览器扩展；任务在独立 Agent Window 跑、可随时停，借标签页会先弹确认，登录/验证码交还给人——「人在回路」是产品机制而非提示词；代价：Agent Window **不是安全沙箱**，以你的登录身份操作，只应派信任的 Agent；隐私干净（无强制云、无遥测、扩展不调 AI 厂商）；三个月近八千星。③ **[[LoopForge]]（流程层）**：给 CodeBuddy/Codex/Cursor/Claude Code 装同一套多阶段工作流（理解需求→确认边界→设计→实现→独立评审→测试交付）；交付留痕归档 `artifacts` 目录；状态持久化支持**断点续跑**；本地可观测面板（token 消耗/成本曲线/工具失败率）；安装 `npx -y loopforge-cli@latest install codebuddy`，用 `/start-devflow "任务描述"` 启动、`/resume-devflow {task_slug}` 续跑。三者共同点：只做 Agent 的「知识/入口/流程」外围基础设施，不碰模型、开源可审计。项目地址 github.com/Tencent/{WeKnora,BrowserSkill,LoopForge}。

## 关联连接
- [[WeKnora]] — 知识层项目（详细解读见已有页面）
- [[BrowserSkill]] — 入口层项目
- [[LoopForge]] — 流程层项目
- [[腾讯]] — 开源方
- [[冰河]] — 作者（公众号「冰河技术」）
- [[MCP]] — WeKnora 内置 MCP Server
- [[Agent]] — 三件套共同服务对象
