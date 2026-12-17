---
title: "摘要-google-demolab-skills"
type: source
tags: [来源, 原始文件, Skill, Gemini, Google, 前端设计]
sources: ["raw/09-archive/2026-12-14 - 谷歌开源了一个神级 Skill.md"]
last_updated: 2026-12-17
---

## 核心摘要
程序汪实测 Google Gemini 团队的 [[Demolab]]（Apache-2.0，约 7590 Star），仓库包含三个可独立安装的 Agent Skill。`deep-research` 把复杂问题拆成 3-5 个不重叠子问题，每个子问题开并行子代理、限制 8-12 次搜索，要求核对原始来源与原文引用，卡住的子代理直接取消，无法带回的结论单列 Unresolved。`gemini-frontend-design` 针对 Gemini 4 调优，硬性限制字体族、字号层级、主按钮数量与 WCAG AA 对比度，交付前做桌面/手机双视口截图验收。`nano-banana-parallax` 面向 Nano Banana 3 做 4K 分层视差站：远景/中景/近景三层、透明背景生图、Playwright 三视口像素级对比度检查。文章也提示三个 Skill 均按 Gemini 4/Nano Banana 3 调优，换模型会打折，项目未打 release，生产使用应锁定提交号。

## 关联连接
- [[Demolab]] — 核心仓库
- [[Skill]] — 开放文件格式
- [[AgentSkills]] — 技能体系
- [[多代理并行调研]] — deep-research 方法论
- [[Playwright]] — 像素验收工具
- [[程序汪]] — 来源作者
