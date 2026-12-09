---
title: "摘要-maven多模块-idea插件"
type: source
tags: [来源, Maven, IDEA, 插件, 多模块, 工程效率]
sources: [raw/01-articles/2026-12-06 - 还在手动搭Maven多模块？这款IDEA插件让我效率提升10倍.md]
last_updated: 2026-12-08
---

## 核心摘要

终码一生 2026-12-06 文章，介绍一款自研 IDEA 插件 **Maven Aggregation Quickstart**（Gitee `tingyuabc/maven-aggregation-quickstart`），解决手动搭建 Maven 多模块项目重复且易错的痛点。传统方式需手动建目录、写 pom 依赖、调目录结构，团队搭基础框架平均 40 分钟还常配错依赖；该插件**一键生成**全套多模块结构（含 `src/main/java`、`src/test/resources`、模块 pom.xml、父 pom、README、.gitignore），30 秒完成。核心特性：输入模块名（按业务顺序，如 `api,service,pojo,common`）自动建依赖关系（api 依赖 service、service 依赖 pojo、全部依赖 common）、完全自定义模块名与 Java 版本、自带 Maven 官方推荐标准结构；支持修改 Velocity 模板做团队定制。

## 关键要点
- **痛点**：手动搭多模块（建目录、写依赖、调结构）耗时 40 分钟且常配错，新人尤其易把依赖写反
- **一键生成**：IDEA 插件市场搜索 `Maven aggregation Quickstart` 安装（或手动 jar 离线装），`File > New > Create Maven Aggregation Project` 打开向导
- **配置项**：GroupId、ArtifactId、Version、模块名称（逗号分隔，按业务顺序）、Java 版本（推荐 11/17）
- **自动依赖**：按输入顺序自动建立模块间依赖，无需手写 `<dependency>` 标签
- **团队定制**：修改插件 `templates` 目录的 Velocity 模板文件，重启即生效，符合公司规范
- **环境要求**：IDEA 2020.3+（推荐 2021.1+）；源码构建用 Maven 打包，`Install Plugin from Disk` 测试
- **工程价值**：把项目初始化从小时级降到秒级，减少重复机械操作与配置错误

## 关联连接
- [[Maven]] — 所加速的构建工具
- [[终码一生]] — 作者
- [[IntelliJIDEA]] — 插件宿主 IDE
- [[依赖管理]] — 插件自动处理的模块依赖关系
