---
title: "摘要-QwenPaw常驻Agent服务"
type: source
tags: [来源, Agent, 常驻服务, 记忆系统, 阿里, 沙箱]
sources: [raw/01-articles/阿里AgentScope团队在GitHub开源的AI神器火了，已标星到38.5K+，钉钉和微信通吃！.md]
last_updated: 2026-12-04
---

## 核心摘要
[[QwenPaw]] 是 [[AgentScope]] 团队开源（Apache-2.0，38.5K+ Star，原名 CoPaw）的常驻 Agent 服务：跑在本机的一份服务 + 一份记忆 + 多个聊天入口，钉钉/飞书/企微/QQ/Telegram/iMessage 等 18 个渠道汇到同一个 Agent。记忆层最特别——全部存成 Markdown 文件（`MEMORY.md` 核心记忆、`memory/日期.md` 当天笔记、`digest/` 整理知识库），用 [[ReMe]] 索引器把记忆变成带祖先标题与行号的片段，可在 Obsidian 里直接编辑回溯。安装 `pip install qwenpaw` + `qwenpaw init --defaults` + `qwenpaw app`（Python 3.11-3.13，端口 8088），亦支持 curl 一键脚本与 Docker 三卷部署。作者（[[冰河]]）重点警示安全默认坑：七项 shell 检查默认全关、技能扫描默认只提醒、容器沙箱会回退 `mode=none`、遥测被 `--defaults` 静默接受等。

## 关键信息

### 定位与形态
- 团队：阿里 AgentScope 团队；许可：Apache-2.0；Star：38.5K+（原文时点）；源码 github.com/agentscope-ai/QwenPaw
- "工具箱型" Agent 用完即走；QwenPaw 是"常驻员工"——部署一次后通过聊天的那个东西一直是它
- 结构：本地常驻服务 + 一份记忆 + 多个聊天入口；渠道在 `plugins/channel/` 下约 18 个目录

### 文件式记忆（三层 + ReMe 索引）
- `MEMORY.md`：核心记忆，几百字
- `memory/2026-11-02.md`：每天笔记，旁边带同名目录放当天新增文件
- `digest/`：整理出的知识库，分 `personal/`（偏好）、`procedure/`（技能操作流程，自然语言描述）、`wiki/`（长期知识，用 [[Wikilink]] 互串成小知识库）
- 契合 [[Karpathy 的 LLM Wiki]] 思路：记忆是给人看也可给模型看的结构化文件
- [[ReMe]] 索引器：Markdown → AST，按标题递归切，表格按行切并重复表头，每片带祖先标题 + 原文件行号；改动摘要即可顺手回溯源文
- ReMe 自报分数：LongMemEval 89.4%，BEAM 100K 66.1%，BEAM 1M 65.0%（记忆库本身分数，非端到端）

### 部署
- pip 三行：`pip install qwenpaw` → `qwenpaw init --defaults` → `qwenpaw app`；首次需填模型信息，默认开 8088
- 配置存 SQLite（`~/.qwenpaw/` 或 `QWENPAW_WORKING_DIR`），API Key 存 `.secret/` 下单独文件
- curl 一键脚本：装 Python/uv/Node，再装 QwenPaw
- Docker 三卷分家：`qwenpaw-data`（数据）/`qwenpaw-secrets`（密钥）/`qwenpaw-backups`（备份）
- 内置 `QwenPaw Local`（llama.cpp）：2B-35B-A3B，Q4/Q8

### 安全默认坑（原文重点）
- `ShellEvasionGuardian` 七项检查默认全关（源码 `if not self._check_enabled.get(check_name, False): continue`），需手动开
- 内置约 21 条 YAML 危险命令规则（rm -rf/mkfs/Fork 炸弹/curl|bash//dev/tcp 反弹/sudo/$IFS/Unicode 空白 //proc/self/environ 等）
- 技能扫描默认"仅提醒"，需切"拦截"；白名单绑 SHA-256 内容哈希（改内容即失效）
- 五层安全最底层沙箱在容器里回退 `mode=none`（隔离全忽略）；`max_processes/max_memory_mb` 不强制，`env_mode=allowlist` 未实现，Windows 非管理员下 `network_allow` 不生效
- `qwenpaw init --defaults` 会静默接受遥测（版本/安装方式/系统/Python/CPU 架构/GPU，每版本一次；声明不含个人数据/文件/凭证/IP），介意者用交互式 `qwenpaw init`
- 作者建议：装完先开七项 shell 检查、把技能扫描切到拦截

### 适合谁 / 不适合谁
- 适合：有常开机器、想让 AI 常驻钉钉/飞书/企微的小团队或个人
- 不适合：想开箱即安全、或只需接单一聊天渠道的人

## 关联连接
- [[QwenPaw]] — 本文主角项目
- [[AgentScope]] — 开发团队所属框架
- [[ReMe]] — 文件记忆索引器
- [[冰河]] — 文章作者
- [[沙箱]] — 安全策略回退与隔离概念
- [[AgentMemory]] — 记忆系统所属概念域
- [[ProcedureMemory]] — digest/procedure 记忆形态相关
- [[摘要-agentmemory开源记忆层]] — 同类记忆系统来源
