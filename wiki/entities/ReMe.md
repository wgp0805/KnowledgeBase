---
title: "ReMe"
type: entity
tags: [项目, 记忆索引, 检索, 阿里]
sources: [raw/01-articles/阿里AgentScope团队在GitHub开源的AI神器火了，已标星到38.5K+，钉钉和微信通吃！.md]
last_updated: 2026-12-04
---

## 定义
ReMe 是一套 **Markdown 记忆索引器**，作为 [[QwenPaw]] 文件式记忆的底层组件：把 Markdown 记忆文件解析成 AST，按结构化规则切成可检索片段，让"人可读的文件记忆"也能被模型高效找回。

## 关键信息
- **切分策略**：Markdown → AST，按标题递归切；表格按行切并重复表头；每片带祖先标题 + 原文件行号（改动摘要即可顺手回溯源文）
- **自报评测分数**（记忆库本身分数，非端到端）：LongMemEval 89.4%，BEAM 100K 66.1%，BEAM 1M 65.0%
- **意义**：支撑"记忆即 Markdown 文件"的落地——平铺文件本身不可检索，ReMe 把它变成带结构的索引，兼顾人类可编辑与机器可检索

## 关联连接
- [[QwenPaw]] — 使用 ReMe 作为记忆索引器
- [[AgentMemory]] — 记忆系统所属概念域
- [[摘要-qwenpaw常驻agent]] — 来源
