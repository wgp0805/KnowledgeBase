---
title: "NovelToGame"
type: entity
tags: [开源项目, Skill, 游戏生成, Agent]
sources: [raw/01-articles/2026-12-05 - 又一个神级 Skill：把小说丢给 AI，直接吐出能通关的游戏.md]
last_updated: 2026-12-09
---

## 定义
开源技能包（zenstory-ai/novel-to-game，MIT 协议，2026 年 7 月建仓，1300+ Star），装进 [[ClaudeCode]]、[[Codex]]、Kimi Code 等编程 Agent 后，把小说改编成可通关的游戏。本身不是可执行程序，而是一组 Agent 技能，调用用户当前 Agent 的模型干活，Token 费用走用户自己的账户。

## 关键信息
- **五阶段流水线**：通读拆书 → 玩法比选 → 设计定稿 → 本机构建 → 盲玩验收，每阶段产出一份 Markdown 文档
- **原著与改编分离**：拆书产出 SOURCE_BIBLE，主线、人物关系、世界规则、改编红线标明章回出处，书里没有的内容明确标为新增设定；玩法淘汰原因写进 CONCEPT 文档
- **构建工具链**：先检查本机可用工具，可接 [[Three.js]]、Blender、生图生 3D、微信/抖音小游戏工具链、Godot、Unity；目标引擎缺失时先补环境，不会偷偷降级成普通网页
- **盲玩验收**：在无源码/策划上下文的独立会话里从标题页试玩，卡关和引导问题记入 playtest 报告，再对照策划案跑通启动、主循环、结局与重开，结果写入 verification.json
- **调用方式**：`npx skills add zenstory-ai/novel-to-game -g -y -a claude-code -s '*'` 全局安装后用 `/novel-to-game` 调用；默认 quick 模式自动推荐，只在平台、核心玩法、版权合规等问题上停下询问，director 模式让用户自己拍板玩法选型与视觉样张
- **平台与支持**：网页游戏、微信/抖音小游戏、TapTap 制造的 UrhoX+Lua；示例《西游记·三借芭蕉扇》（回合制 RPG）与《金瓶梅·风月总账》（18+ 互动影游，16 种结局）可直接在浏览器玩
- **边界**：改编版权由用户负责；产出是可玩原型而非商业成品；需人工代码审查与测试；上架、版号、平台审核不在范围内

## 关联连接
- [[摘要-novel-to-game小说改游戏skill]] — 来源
- [[游戏生成]] — 上位概念
- [[盲玩验收]] — 流水线关键阶段
- [[ClaudeCode]] — 承载 Agent
- [[Codex]] — 承载 Agent
- [[CocosCreator]] — 同类游戏引擎参照
