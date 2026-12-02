---
title: "Ruff"
type: entity
tags: [Python, linter, Rust, 代码质量]
sources: [raw/09-archive/仅几MB大小！Rust 开源 Markdown 神器，专为 AI 设计.md]
last_updated: 2026-12-01
---

## 定义

Ruff 是 [[Astral]] 用 [[Rust]] 编写的 Python linter 与 formatter，单文件二进制即可运行，一个工具同时替代 flake8、isort、pylint、pycodestyle、black 等多个工具，速度通常快 10~100 倍。

## 关键信息

- **与 [[uv]] 同门**：两者同属 Astral 产品线，共享"Rust 重写 Python 基础设施"的技术路线
- **对标 Java**：定位相当于把 Checkstyle（代码风格）+ SpotBugs（静态缺陷）+ isort（导入排序）三件事合成一个工具，且不需要 JVM 预热
- **生态意义**：AI 工具发布时普遍采用 Astral 工具链（`uv tool install` / `uvx`），Ruff 是这条路线最早打出声誉的产品

## 关联连接

- [[Astral]] — 出品方
- [[uv]] — 同门包管理器
- [[Rust]] — 实现语言
- [[Python]] — 目标生态
- [[Maven]] — Java 侧的依赖与构建参照
