---
title: "uni-app"
type: entity
tags: [框架, 跨端开发, DCloud, 小程序, App]
sources: [raw/09-archive/2026-11-29 - uni-app 官宣：即将停止 App 端维护！.md]
last_updated: 2026-11-29
---

## 定义
uni-app 是 [[DCloud]] 推出的跨端应用开发框架，一套代码可编译到 iOS/Android App、各家小程序、H5 等多端。其后继产品 **uni-app x** 走「原生渲染 + 兼容 js/ts」路线。国内中小团队常因其「一套代码多端复用」的低成本优势选用。

## 关键信息
- **维护计划变更（2026-11-29 前后）**：`uni-app` 的 nvue/5+ 已于 2024 年停止维护；**uni-app 的 App 平台与 uni-app x 的 VDOM 平台将于 2027 年初停止维护**。
- **后续主推**：uni-app x 的「蒸汽模式」——原生渲染、兼容 js/ts。
- **停止维护 ≠ 下线**：无重大兼容问题只是不再更新，风险点在于 iOS/Android 新系统适配会失去官方补丁。
- **选型建议**：只做小程序 → 不受影响；做 App 的新项目 → 直接上 uni-app x；老项目 → 争取 2027 年前迁移。
- **迁移成本**：选项式 API → `<script setup lang="ts">` 组合式 API，模板与 `pages.json` 基本不改。
- **AI 冲击**：AI 分别生成 Swift/Kotlin 让「一套代码省人力」的卖点变弱（详见 [[跨端开发]]）。

## 关联连接
- [[DCloud]] — 开发公司
- [[跨端开发]] — 所属概念
- [[HBuilderX]] — DCloud 官方 IDE
- [[摘要-uniapp停止app端维护]] — 来源
