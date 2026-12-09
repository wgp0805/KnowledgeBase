---
title: "Wikilink"
type: concept
tags: [概念, 知识管理, 双链, Obsidian]
sources: []
last_updated: 2026-12-08
---

## 定义
Wikilink 是 Obsidian 等笔记工具中用于在笔记之间建立**双向链接**的语法，形如 `[[页面名称]]`。它让分散的笔记通过引用关系织成网状知识图谱，点击即可跳转，并自动生成反向链接，形成双向互引。

## 核心特性
- **双向链接**：`[[A]]` 在 A 中建立前向引用，同时在 A 的反向链接中显示所有引用它的页面，无需手动维护反向关系。
- **零配置跳转**：无需关心文件路径，按页面名称即可关联，支持模糊匹配与别名（`[[页面名称|别名]]`）。
- **网状知识图谱**：区别于树状目录，笔记可多向互联，契合 [[LLMWiki]] 等结构化知识库的演进方向。

## 在知识库中的应用
- **文件式记忆**：[[文件式记忆]] 的 digest/wiki 目录中，用 [[Wikilink]] 将长期知识互串成小知识库，可被人类与模型共同阅读。
- **[[QwenPaw]]**：其 digest/wiki 层使用 Wikilink 组织结构化知识，配合 [[ReMe]] 索引器切片检索。
- **[[Obsidian]]**：Wikilink 的原生载体，支持图谱视图可视化知识网络。
- **LLM Wiki**：将 Wikilink 作为知识库的互联机制，配合 ingest/lint 等流程维护链接健康。

## 关联连接
- [[Obsidian]] — Wikilink 的原生载体
- [[文件式记忆]] — 用 Wikilink 互串知识库
- [[QwenPaw]] — 文件式记忆中使用 Wikilink
- [[ReMe]] — 索引器，配合 Wikilink 知识切片
- [[LLMWiki]] — 知识库互联机制
- [[LLMWiki分层架构]] — Wikilink 在分层架构中的位置
