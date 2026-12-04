---
title: "GenericAgent"
type: entity
tags: [Agent框架, 开源项目, 自进化, Skill固化, 复旦]
sources: [raw/09-archive/这个GitHub标星14.5K+的开源项目能持续自我进化，关键核心代码只有三千行！！.md]
last_updated: 2026-12-03
---

# GenericAgent

## 定义
GenericAgent 是一个极简开源 Agent 框架（MIT 协议，2026 年 1 月发布，GitHub 标星 14.5K+，来自复旦知识工场实验室背景团队，仓库 github.com/lsdefine/GenericAgent）。它与主流「工具越接越多、抽象层越堆越厚」的 Agent 框架反着来：核心代码仅三千行出头，主打**持续自我进化**——整个仓库从 `git init` 到每条提交信息都自己完成。详见 [[摘要-genericagent三千行自进化agent]]。

## 关键信息
- **极简核心**：根目录 `agent_loop.py`（一百多行）+ `llmcore.py` 等几个模块即核心逻辑；仓库五万多行 Python 大头在 `frontends` 前端目录，与核心无关
- **九工具 + code_run 撑开一切**：内置工具仅九个（跑代码、读/写/改文件、感知网页、控制浏览器、问人、短期记事、长期记忆）；`code_run` 单工具即可运行时装包、写脚本、调 API、起子进程——今天临时学会的能力可固化成正式工具，工具上限由模型与任务共同决定而非设计者预设
- **五层记忆＝操作手册而非聊天记录**：从行为规则 → 记忆索引 → 任务 SOP → 会话归档；`memory` 目录出厂自带 OCR/浏览器自动化/定时任务等 md 手册，遇到场景 Agent 自读。区别：聊天记录是"发生过什么"，操作手册是"这类事该怎么做"
- **技能固化（核心）**：第一次摸索（装依赖/写脚本/跑测试/调试）跑通后把整条执行路径写成 Skill 存进记忆，第二次直接调用不再重新推理，每个实例用久后技能树各不相同（详见 [[Skill固化]]）
- **省 token**：推理结果固化成代码，第二次跑代码不调模型；上下文窗口压在 30K 内（别家 200K 起）；官方技术报告称同等任务 token 消耗约别家六分之一（官方自测）
- **真实能力**：浏览器走真实 Chrome 非无头（SannySoft 56 项全过、reCAPTCHA v3 得 0.9 真人分）；可接安卓 ADB 驱动支付宝/外卖 App；微信/QQ/飞书/钉钉/Telegram 可接成 Bot 前端
- **安装与运行**：`git clone` + `uv venv && uv pip install -e ".[ui]"`，复制 `mykey_template.py` 为 `mykey.py` 填 Key；Python 3.11/3.12（明确不兼容 3.14）；启动有终端 TUI / Streamlit 浏览器 / Windows 原生桌面端三种；"代码即文档"——让它看代码自己补依赖环境
- **定位**：不是编程工具（对比 Claude Code 管文件终端），而是奔着整台电脑去（键鼠、屏幕、手机），适合个人自动化与想读 Agent 原理的人；因能执行任意代码 + 控制键鼠，建议先放虚拟机、重视 `ask_user` 确认；很吃底座模型

## 关联连接
- [[摘要-genericagent三千行自进化agent]] — 来源
- [[Skill固化]] — 核心机制
- [[AgentLoop]] — 核心循环所在
- [[Codex]] / [[ClaudeCode]] / [[OpenClaw]] — 对照框架
- [[冰河]] — 介绍作者
