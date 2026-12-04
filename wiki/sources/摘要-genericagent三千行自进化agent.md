---
title: "摘要-genericagent三千行自进化agent"
type: source
tags: [来源, Agent框架, 开源项目, 自进化, Skill固化]
sources: [raw/09-archive/这个GitHub标星14.5K+的开源项目能持续自我进化，关键核心代码只有三千行！！.md]
last_updated: 2026-12-03
---

## 核心摘要
冰河（冰v河）介绍 GitHub 标星 14.5K+ 的开源 Agent 框架 **GenericAgent**（MIT 协议，2026 年 1 月发布，复旦知识工场实验室背景团队出品，仓库 github.com/lsdefine/GenericAgent）。与主流 Agent 框架「越堆越大」相反，它核心代码仅三千行出头（根目录 `agent_loop.py` 一百多行 + `llmcore.py` 等几个模块；仓库五万多行 Python 大部分在 `frontends` 前端目录，与核心逻辑无关）。它最出名的是整个仓库从 `git init` 到每条提交信息都由它自己完成，作者没开过终端。

其核心设计思想是**把「造工具」交给 Agent 自己**：内置工具只有九个（跑代码、读/写/改文件、感知网页、控制浏览器、问人、短期记事、长期记忆），但仅 `code_run` 一个工具就撑开所有可能性——运行时自己装 Python 包、写脚本、调 API、起子进程，今天临时学会的能力可固化成正式工具。**记忆不是聊天记录而是操作手册**：分五层（行为规则 → 记忆索引 → 任务 SOP → 会话归档），`memory` 目录出厂自带 OCR 配置、浏览器自动化、定时任务等 md 手册，碰到场景自己读。**技能固化**是核心——第一次摸索（装依赖写脚本调测试），跑通后把整条执行路径写成 Skill 存进记忆，第二次直接调用不再重新推理，每个实例用久了技能树都不同。

省 token 逻辑：把推理结果固化成代码，第二次直接跑代码不再调模型，上下文窗口压在 30K 以内（别家普遍 200K 起）；官方技术报告（arXiv 全文）称完成同等任务 token 消耗约为别家六分之一（官方自测，实际打折扣）。浏览器走真实 Chrome 非无头沙箱（SannySoft 56 项检测全过、reCAPTCHA v3 0.9 真人分），可接安卓 ADB 驱动支付宝/外卖 App。安装三条命令（`git clone` + `uv venv && uv pip install -e ".[ui]"`，填 `mykey.py` API Key），Python 用 3.11/3.12（明确不兼容 3.14），启动有 TUI / Streamlit / Windows 桌面端三种。定位上它不是编程工具而是奔着整台电脑去（键鼠、屏幕、手机），适合个人自动化与想读 Agent 原理的人；因能执行任意代码且控制键鼠，建议先放虚拟机跑、重视 `ask_user` 确认。项目很吃底座模型。

## 关联连接
- [[GenericAgent]] — 本篇主角（新建实体页）
- [[Skill固化]] — 核心机制（执行路径固化为 Skill）
- [[AgentLoop]] — 核心循环 agent_loop.py 所在
- [[Codex]] / [[ClaudeCode]] / [[OpenClaw]] — 文中对照对象
- [[冰河]] — 来源作者
