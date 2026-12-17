---
title: "摘要-mise-java-home配置"
type: source
tags: [来源, 原始文件, mise, JDK, JAVA_HOME, Windows]
sources: ["raw/09-archive/mise-管理JDK与环境变量.md"]
last_updated: 2026-12-17
---

## 核心摘要
这篇 Windows 11 实操文档回答三个问题：改环境变量不需要重启电脑，重开终端/IDE 即可；mise 与手动环境变量不会互相破坏，但会造成 `java` 与 `JAVA_HOME` 版本不一致；让 `JAVA_HOME` 跟随 mise 切换的正确做法是指向 `installs/java/global` 这个由 mise 自动维护的 Junction。文章把目录拆成 `installs`（真实安装与大版本别名）、`shims`（命令路由）、`global`（当前全局指针）、`latest`（最新安装，不等于当前使用）与 `config.toml`（全局声明），指出 shims 与 global 是两条互不依赖的链路，只靠 `mise use -g` 同步。项目级 `mise use java@21` 只改当前目录的 `mise.toml`，不会改 `JAVA_HOME`，因此 Maven/Gradle 仍可能用全局 JDK。文末给出诊断命令、`setx JAVA_HOME`、常见坑与速查表。

## 关联连接
- [[Mise]] — 核心工具
- [[Java]] — 被管理的运行时
- [[Maven]] — 读取 JAVA_HOME 的构建工具
- [[IntelliJIDEA]] — 需要同步的 IDE
- [[Windows]] — 操作环境
