---
title: "摘要-uniapp停止app端维护"
type: source
tags: [来源, 原始文件, uni-app, 跨端开发, AI编程]
sources: [raw/09-archive/2026-11-29 - uni-app 官宣：即将停止 App 端维护！.md]
last_updated: 2026-11-29
---

## 核心摘要
[[我是程序汪]] 解读 [[DCloud]] 对 [[uni-app]] 维护计划的最新调整：`uni-app` 的 nvue/5+ 已于 2024 年停止维护；**uni-app 的 App 平台与 uni-app x 的 VDOM 平台将于 2027 年初停止维护**，后续主推 **uni-app x** 的「蒸汽模式」（原生渲染、兼容 js/ts）。作者强调**停止维护≠下线**：无重大兼容问题就只是不再更新，真正的风险在 iOS/Android 新系统适配将失去官方补丁。选型建议：**只做小程序**完全不受影响；**做 App 的新项目直接选 uni-app x**，老项目应争取 2027 年前迁移。迁移成本：把选项式 API 改为 `<script setup lang="ts">` 组合式 API，模板与 `pages.json` 基本不动。文章还讨论 AI 冲击：AI 能分别生成 Swift/Kotlin，使「一套代码省人力」的跨端卖点被削弱——案例有 Shopify 2026-09 宣布移动端回归原生（借助 AI，12 周用 Swift+Kotlin 重建 Shop App）、Coinbase 类似；微软 11 月实验也承认 AI 让「第二端」构建成本大降，但真机测试、商店审核、长期维护仍需要人。结论：跨端不会消失，但价值从「省人力」转为「统一管理与快速验证」。

## 关联连接
- [[uni-app]] — 本文主角
- [[DCloud]] — uni-app 背后的公司
- [[跨端开发]] — 本主题所属概念
- [[我是程序汪]] — 作者
- [[Shopify]] — 文中「回归原生」案例
- [[Coinbase]] — 文中「回归原生」案例
