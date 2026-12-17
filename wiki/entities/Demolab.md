---
title: "Demolab"
type: entity
tags: [Google, Gemini, AgentSkill, 开源, 前端设计]
sources: ["raw/09-archive/2026-12-14 - 谷歌开源了一个神级 Skill.md"]
last_updated: 2026-12-17
---

## 定义
Demolab 是 Google Gemini 团队开源的 Agent Skill 仓库（`google-gemini/demolab`，Apache-2.0），把调研、前端设计与视差网站三类经验固化成可被 Agent 按需加载的 Markdown 技能包。

## 关键信息
- **deep-research**：主研究员把复杂问题拆成 3-5 个不重叠子问题，每个子问题开并行子代理，搜索上限 8-12 次；要求核对原始来源、关键数字带原文引用；子代理卡住直接取消，无法带回的结论单列 Unresolved；报告开头给两句话结论，引用全部可点击。
- **gemini-frontend-design**：针对 Gemini 4 调优，明确点名模型常见毛病（米色配陶土色、深色底加紫色霓虹、首屏 50/50 分栏、无意义 eyebrow）。硬要求包括全项目最多 2 个字体族、正文最多 3 个字号、小标题靠字重与颜色区分、每个内容区只留一个主按钮、正文对比度满足 WCAG AA 4.5:1，交付前做桌面与手机双视口截图验收。
- **nano-banana-parallax**：面向 Nano Banana 3 做 4K 滚动视差故事站，规划 5-6 个场景，每场景按 `z-scene`、`z-mid`、`z-near` 三层设计，滚动速度依次变快；先出不透明底图，人工确认视线与留白后再用透明模式生成中景/近景；最后用 Playwright 截 1440×900、1366×768、390×844 三个视口做像素级对比度检查。
- **安装**：可用 `npx skills add google-gemini/demolab --skill deep-research` 只装单个 Skill，也可在 Claude Code、Cursor、Codex、Context7、Antigravity 中装整个插件。
- **边界**：仓库明确不是 Google 官方支持产品，不进漏洞奖励计划；三个 Skill 均按 Gemini 4/Nano Banana 3 调优，换模型会打折；视差 Skill 需自备 `GEMINI_API_KEY`，4K 分层生图按调用计费；项目未打 release，生产使用建议锁定提交号。

## 关联连接
- [[摘要-google-demolab-skills]] — 来源
- [[Skill]] — 开放技能格式
- [[AgentSkills]] — 技能体系
- [[多代理并行调研]] — deep-research 方法论
- [[Playwright]] — 像素级验收工具
- [[Google Gemini]] — 开发团队
- [[程序汪]] — 来源作者
