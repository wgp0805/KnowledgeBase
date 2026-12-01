---
title: "摘要-maven依赖分析去除未使用jar"
type: source
tags: [来源, 原始文件, Maven, 依赖管理, Java]
sources: [raw/09-archive/2026-11-28 - 简化 Maven 项目依赖：优雅去除未使用 Jar 包.md]
last_updated: 2026-11-28
---

## 核心摘要
[[小哈]] 介绍用 Maven 自带命令 `mvn dependency:analyze` 优雅精简 `pom.xml` 依赖：分析后重点看两段输出——`Used undeclared dependencies found`（代码实际用到却未在 pom 显式声明，应补声明以便控制版本、避免隐式传递依赖升级后出错）与 `Unused declared dependencies found`（声明了但未被使用，可移除）。文章强调三点风险：① 分析结果仅供参考、会**误报**（如注解处理器、运行期反射加载、被 SPI 动态装配的依赖可能显示"未使用"，删了会运行时报错）；② 删除前**备份 pom**；③ 删后**充分测试**；老项目刚接手时不要立即做、应先熟悉业务。适用时机是**新项目初始化**与**功能重构**时顺手清理。快捷做法：IDEA 中右键 `pom.xml` → Maven → Analyze Dependencies，比记命令更快。

## 关联连接
- [[Maven]] — `dependency:analyze` 所属工具
- [[小哈]] — 作者（公众号「小哈学Java」）
- [[依赖管理]] — 本主题所属概念
