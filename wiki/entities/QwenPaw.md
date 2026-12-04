---
title: "QwenPaw"
type: entity
tags: [项目, Agent, 常驻服务, 记忆系统, 阿里, 开源]
sources: [raw/01-articles/阿里AgentScope团队在GitHub开源的AI神器火了，已标星到38.5K+，钉钉和微信通吃！.md]
last_updated: 2026-12-04
---

## 定义
QwenPaw 是 [[AgentScope]] 团队开源的**常驻 Agent 服务**（Apache-2.0，38.5K+ Star，原名 CoPaw）：部署一次后长期跑在本机，通过钉钉/飞书/企微/QQ/Telegram/iMessage 等 18 个聊天渠道汇入同一个 Agent。核心形态是"一份常驻服务 + 一份记忆 + 多个聊天入口"，区别于用完即走的"工具箱型" Agent。

## 关键信息
- **文件式记忆**：三层 Markdown 文件——`MEMORY.md`（核心记忆）、`memory/日期.md`（当天笔记 + 同名目录）、`digest/`（整理知识库，分 personal/procedure/wiki，用 [[Wikilink]] 互串）；由 [[ReMe]] 索引器切成带祖先标题与行号的片段，可在 [[Obsidian]] 中直接编辑回溯
- **部署**：`pip install qwenpaw` → `qwenpaw init --defaults` → `qwenpaw app`（Python 3.11-3.13，端口 8088）；或 curl 一键脚本；或 Docker 三卷（qwenpaw-data/secrets/backups，密钥与数据分家）
- **本地模型**：内置 `QwenPaw Local`（llama.cpp），2B-35B-A3B，Q4/Q8
- **安全**：`ShellEvasionGuardian` 七项检查默认全关（源码 `if not self._check_enabled.get(check_name, False): continue`），内置约 21 条 YAML 危险命令规则；技能扫描默认仅提醒需切拦截，白名单绑 SHA-256 内容哈希；容器沙箱会回退 `mode=none`；`--defaults` 静默接受遥测。默认安全坑较多，装后须手动加固，详见 [[沙箱]]
- **适合谁**：有常开机器、想让 AI 常驻 IM 的小团队/个人；不适合想开箱即安全或只接单渠道者

## 关联连接
- [[AgentScope]] — 开发团队所属框架
- [[ReMe]] — 文件记忆索引器
- [[AgentMemory]] — 记忆系统所属概念域
- [[ProcedureMemory]] — digest/procedure 记忆形态相关
- [[沙箱]] — 安全策略与隔离机制
- [[Obsidian]] — 记忆文件的编辑与回溯载体
- [[冰河]] — 报道作者
- [[摘要-qwenpaw常驻agent]] — 来源
