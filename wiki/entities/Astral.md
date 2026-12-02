---
title: "Astral"
type: entity
tags: [公司, Python 工具链, Rust, 开源]
sources: [raw/09-archive/仅几MB大小！Rust 开源 Markdown 神器，专为 AI 设计.md]
last_updated: 2026-12-01
---

## 定义

Astral 是一家专注 **Python 开发者工具链** 的公司（创始人 Charlie Marsh），产品统一用 [[Rust]] 重写以保证速度，代表作品为 [[Ruff]]（Python linter/formatter）与 [[uv]]（包管理与项目管理）。官方域名 `astral.sh`，是 uv 一键安装脚本的提供方。

## 关键信息

- **产品矩阵**：[[Ruff]]（lint + format）、[[uv]]（pip/venv/pipx/pyenv 合一的包管理器）、ty（类型检查器，新一代）
- **技术路线**：全部用 [[Rust]] 实现，以"比原 Python 实现快一到两个数量级"作为卖点
- **行业地位**：Python 生态"用 Rust 重写基础设施"的代表厂商；其工具已成为 AI 工具发布时的默认安装方式（[[MinerU]]、[[Graphify]]、[[SpecKit]] 等均如此）
- **对 Java 开发者的意义**：不必专门学习，但这些工具的安装命令 `curl -LsSf https://astral.sh/uv/install.sh | sh` 会频繁出现

## 关联连接

- [[uv]] — 包管理器
- [[Ruff]] — Python linter/formatter
- [[Rust]] — 实现语言
- [[Python]] — 目标生态
