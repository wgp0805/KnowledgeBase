---
title: "uv"
type: entity
tags: [Python, 包管理, 工具链, Rust, 开发环境]
sources: []
last_updated: 2026-12-01
---

## 定义

uv 是 [[Astral]] 公司（[[Ruff]] 的同一出品方）用 [[Rust]] 编写的 Python 包管理器与项目管理器，一个二进制把 pip、virtualenv、pip-tools、pipx、pyenv 的职责合并到一起，主打"快、可复现、零配置跑起来"。官方安装脚本域名 `astral.sh`，PyPI 包名就叫 `uv`。

> 与 Java 生态对照：uv ≈ [[Maven]]（依赖解析 + 锁文件）+ jenv/pyenv（版本切换）+ Wrapper（项目内自带工具）三合一，只是目标语言换成了 [[Python]]。

（来源与散落用例：本页除通用知识外，主要归纳自知识库中多个工具页的安装片段——[[MinerU]]、[[Graphify]]、[[SpecKit]]、[[BrowserUse]]、[[Harness2]]、[[HermesAgent]]，以及综合页 [[speckit-usage-guide-with-openspec-comparison]]。）

## 关键信息

### 核心能力对照

| uv 命令 | 以前对应的做法 |
|---|---|
| `uv venv` / `uv run` | `python -m venv` + 手动 activate |
| `uv pip install` | `pip install`（解析依赖快 10~100 倍） |
| `uv lock` / `uv sync` | pip-tools / 手工维护 requirements |
| `uvx 某工具` | `pipx run`（临时下载运行，不污染环境） |
| `uv tool install` | `pipx install`（CLI 工具装进独立环境） |
| `uv python install 3.12` | pyenv |

### 安装

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows（已装 Python 时最省事）
pip install uv
```

安装后执行 `uv tool update-shell` 刷新 PATH，再**开一个新终端**，否则会出现 `command not found`。

### 为什么 AI 工具几乎都选它

1. **速度**：Rust 实现 + 全局缓存 + 硬链接，比 pip 快一个数量级；AI 工具动辄依赖 PyTorch/transformers/onnx 等数百个包，安装体验直接决定下载量。
2. **一条命令跑起来**：`uvx 工具名` 免去建 venv、activate、装依赖的流程，降低非 Python 开发者（如 Java 工程师）的上手成本。
3. **自带 Python 解释器管理**：`uv python install` 自动下载解释器，用户不需要预先装 Python。
4. **可复现**：`pyproject.toml` + `uv.lock` 保证所有人导出同一份依赖树，规避"我这边能跑"。
5. **工具互不干扰**：`uv tool install` 为每个 CLI 工具建独立环境，多个 AI 工具的不同依赖版本可共存。
6. **生态已成事实标准**：Astral 的 [[Ruff]] 早已进入 Python 官方工具链视野，社区跟随度极高。

### 知识库中的应用实例

| 工具 | 安装方式 | 所在页面 |
|---|---|---|
| MinerU | `uv pip install -U "mineru"` | [[MinerU]] |
| Graphify | `uv tool install graphifyy` | [[Graphify]] |
| SpecKit | `uv tool install specify-cli --from git+...` | [[SpecKit]] |
| Browser Use | `uvx browser-use install` | [[BrowserUse]] |
| Harness2 | 要求 Linux + Python 3.12 + uv | [[Harness2]] |
| Hermes Agent | uv 包管理一键安装 | [[HermesAgent]] |

### 常见坑

- **`command not found`**：工具目录没进 PATH，执行 `uv tool update-shell` 后开新终端（[[Graphify]] 页记录的同款问题）。
- **`pip install` 与 `uv pip install` 混用**：uv 默认需要有虚拟环境才能 `uv pip install`，否则报 "no virtual environment found"；要么先 `uv venv`，要么用 `uv tool install` 装 CLI 工具。
- **PyPI 包名 ≠ 命令名**：如 `graphifyy` 装完命令叫 `graphify`，与 Java 里 artifactId 与主类名/命令名分离类似。

## 关联连接

- [[Rust]] — 实现语言
- [[Astral]] — 出品方（[[Ruff]] 同门）
- [[Ruff]] — 同公司的 Python linter
- [[Python]] — 目标语言生态
- [[Maven]] — Java 生态的对应参照物
- [[MinerU]] / [[Graphify]] / [[SpecKit]] / [[BrowserUse]] / [[Harness2]] / [[HermesAgent]] — 知识库中使用 uv 安装的 AI 工具
- [[speckit-usage-guide-with-openspec-comparison]] — uv 安装步骤的实战示例
