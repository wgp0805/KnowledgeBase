---
title: "摘要-octop开源版workbuddy-程序汪"
type: source
tags: [来源, Octop, 腾讯, AI助手, 开源项目, 多用户]
sources: [raw/09-archive/腾讯又扔王炸！悄悄放出"开源版 WorkBuddy"，多用户多 Agent 全开源.md]
last_updated: 2026-12-03
---

## 核心摘要
程序汪 2026-12-02 从「仓库底细 + 全功能界面」视角评测腾讯云开源自部署 AI 助手 **Octop**（github.com/TencentCloud/Octop，Python 写，MIT，2026 年 7 月建仓，1.2 万多 Star、1800+ fork，当前版本仍带 beta 标记，600 多个 open issue）。这是与已有 [[摘要-octop开源版workbuddy]]（锋哥 11-12 版）同一产品的不同作者/不同侧重点文章，本篇侧重技术架构与部署细节。

它和普通单机 AI 工具差别最大的是**多用户 + 专家体系**：管理员给全家/团队开账号（账号体系走 JWT，初始化向导建第一个管理员），每用户有独立专家（工作区、模型渠道、定时任务互相隔离）；内置十个专家模板（通用助手、基层临床医师、系统医生、集群医生、热点记者、办公自动化、运维工程师、育儿管家、证券观察员等）一键新建并可共享，16 种 MBTI 人格模板，AgentTeams 协调者调度多专家处理多步骤任务（beta）。**一个入口接所有 IM**：微信/QQ/企业微信/飞书/钉钉/Telegram/Discord/Slack/WhatsApp 内置通道统一处理，定时任务自然语言或 Cron 配置。三大实操能力：终端 AI+（浏览器交互式 shell）、浏览器 AI+（Chromium 无头会话，网页自动化/截图/录制技能）、远程桌面（Linux/Windows/macOS 支持，无头 Linux 一键起隔离桌面）。另有知识库 RAG（语料共享）、连接器（OAuth + MCP 网关）、双向 ACP（外部 IDE 可调你的专家，也可把编码委派 OpenCode/Claude Code）、插件系统与市场。

**技术架构**：后端 Python 3.12 + FastAPI，前端 React 18 + TypeScript + Vite + Ant Design，控制面数据库默认 SQLite（WAL 模式）可换 PostgreSQL；Agent 运行时/IM 网关/分层记忆/浏览器自动化拆成 octop-harness / octop-gateway / octop-memory / octop-browser 独立组件组合进一个进程；无外部消息队列，Web/IM/定时任务走进程内同一处理器，重启后状态从数据库重建；专家工作区后端可插拔（本地磁盘/Docker 沙箱/PostgreSQL/COS-S3）。**部署**：macOS/Linux 一行脚本（uv 在 `~/.octop/` 准备隔离环境，`octop init` 建管理员 `octop run` 启动，默认端口 8088）；生产推荐 Docker Compose（含国内镜像版），多人可 Helm Chart 接 PostgreSQL 起多副本；GitHub Releases 有 Windows/macOS/Linux 桌面客户端及 NAS FnOS 安装包。**短板**：还在 beta（600+ open issue，AgentTeams/移动端/托管专家未转正）、模型 Token 费用自出（可接 Ollama）、远程桌面和 shell 权限大（有工具审批/命令护栏/PII 脱敏但仍需网络访问控制）、单进程架构高并发需靠外部数据库和 Helm 才成集群。

## 关联连接
- [[Octop]] — 本篇主角（增量合并实体页）
- [[WorkBuddy]] — 同门闭源成品对照
- [[摘要-octop开源版workbuddy]] — 同产品另一篇（锋哥 11-12 视角）
- [[ACP]] — 双向接入协议
- [[MCP]] / [[OAuth2]] — 连接器接入
- [[程序汪]] — 来源作者
