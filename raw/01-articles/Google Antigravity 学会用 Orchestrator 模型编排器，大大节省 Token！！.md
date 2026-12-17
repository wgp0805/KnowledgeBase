---
title: "Google Antigravity 学会用 Orchestrator 模型编排器，大大节省 Token！！"
source: "https://mp.weixin.qq.com/s/wwcfVS2W45g0VuScBKnn7A"
author:
  - "[[R哥]]"
published:
created: 2026-12-17
description: "大大节省 Token！！"
tags:
  - "clippings"
---
Java技术栈 *2026年12月17日 11:08*

大家好，我是R哥。

前面分享了两篇 Google Antigravity 教程：

- [Google Antigravity 安装和启动，快速入门教程！](https://mp.weixin.qq.com/s?__biz=MzU0OTc0NzAxMg==&mid=2247488191&idx=1&sn=d37dfbbf889e660a9dcae95463c22074&scene=21#wechat_redirect)
- [Google Antigravity 订阅方案与模型选择，保姆级教程！](https://mp.weixin.qq.com/s?__biz=MzU0OTc0NzAxMg==&mid=2247488205&idx=1&sn=90e9710d5a0e2f395c1c60debed31991&scene=21#wechat_redirect)

在使用 AI 编程工具时，我们经常面临一个问题：

> 推理能力强的模型执行速度慢、Token 消耗大，而执行速度快的模型在复杂任务中的规划和推理能力又相对有限。

那么，能不能让两个模型各司其职，既保证任务质量，又能提高执行效率、减少 Token 消耗呢？

Google Antigravity 中的 **Orchestrator（模型编排器）** 就是为了解决这个问题而设计的。

今天就来详细分享一下 Orchestrator 的工作原理、模型搭配以及具体使用方法，看看如何通过双模型协同，让 AI 编程更加高效。

## Orchestrator 是什么？

Orchestrator（模型编排器）是一种双模型协同工作机制，将 AI 编程任务中的 **规划与执行交给不同的模型负责** ，从而兼顾模型的推理能力、执行效率和 Token 消耗。

Orchestrator 可以在一次会话中搭配使用两个不同的模型：

- **规划模型** ：一般由体量更大的模型担任，负责规划和审查工作等工作。
- **执行模型** ：一般由速度更快的模型担任，负责执行搜索、文件编辑、构建和测试等工作。

简单来说， **就是让擅长推理的模型负责思考，让擅长执行的模型负责干活** 。

根据所使用的订阅方案，规划模型和执行模型一般也可以在模型选择器中独立使用。而 Orchestrator 则将两个模型组合起来，自动协调它们之间的工作。

与单独使用规划模型相比，这种协同机制能够在保持高质量规划的同时，提高任务执行效率，并减少 Token 消耗。

> Orchestrator 目前仅对订阅会员开放，免费用户不能使用。

## Orchestrator 支持的模型

Orchestrator 支持的模型如下：

| 角色 | 职责 | 支持的模型 |
| --- | --- | --- |
| **Orchestrator Model**<br>（规划模型） | 探索代码库、编写计划并审阅进度 | **Gemini 4 Neon**<br>（默认）<br>**Gemini 4 Carbon**<br>**Claude Opus 5.5** |
| **Executor Model**<br>（执行模型） | 搜索、编辑文件、运行构建和测试 | **Gemini 4 Hydrogen**<br>（默认）<br>**Gemini 4 Neon**<br>**Claude Sonnet 5.5** |

如果规划模型和执行模型都选择相同的模型，比如： **Gemini 4 Neon** ，是否进行控制权交接，取决于两者的思考级别：

- **思考级别不同：** 比如规划使用 `High`，执行使用 `Low`，Orchestrator 仍会按照正常流程，在规划和执行阶段之间动态交接控制权。
- **思考级别相同：** Antigravity 会直接使用该模型完成整个任务，不再进行额外的控制权交接。

所以，即使使用同一个模型，也可以通过设置不同的思考级别，实现高深度推理与高效率执行的协同。

## Orchestrator 的核心机制

Orchestrator 并不是传统的模型路由器（Router），不会根据提示词选择单一模型处理整个任务， **而是让两个模型在同一任务中协同工作，并根据执行情况动态交接控制权** 。

来看看它是如何动态交接控制权的：

![图片](assets/Google%20Antigravity%20%E5%AD%A6%E4%BC%9A%E7%94%A8%20Orchestrator%20%E6%A8%A1%E5%9E%8B%E7%BC%96%E6%8E%92%E5%99%A8%EF%BC%8C%E5%A4%A7%E5%A4%A7%E8%8A%82%E7%9C%81%20Token%EF%BC%81%EF%BC%81/a50c8a407b6a8f33e38bfff4af2fb818_MD5.png)

具体流程如下：

- **任务规划：** 规划模型负责理解需求、探索代码库、消除歧义并制定实现计划。如果不涉及代码修改，比如提问、代码审查或代码解释，则直接回答。
- **任务执行：** 执行模型（比如 Gemini 4 Hydrogen）接管任务，按照计划完成代码编写、文件修改、项目构建、测试和结果验证。
- **动态重规划：** 如果执行过程中遇到阻碍或计划之外的问题，则将控制权交还给规划模型，调整计划后继续执行。
- **进度审查：** 对于长时间运行的任务或用户中途发送的新消息，规划模型会审查当前进度，决定结束任务、继续执行还是重新规划。

整个过程在单次响应内自动完成，无需用户手动切换模型，从而实现了 **规划、执行、反馈、审查的完整闭环** 。

> 需要注意的是，Orchestrator 并不是启动多个独立的 Agent，而是 **在同一个 Agent 中，通过动态交接控制权实现规划模型与执行模型的协同工作** 。

## 设置和使用 Orchestrator 编排器

打开 **Antigravity App** ，你可以在 **settings** > **model** > **Orchestrator Settings** 菜单中选择规划模型和执行模型及其思考级别：

![图片](assets/Google%20Antigravity%20%E5%AD%A6%E4%BC%9A%E7%94%A8%20Orchestrator%20%E6%A8%A1%E5%9E%8B%E7%BC%96%E6%8E%92%E5%99%A8%EF%BC%8C%E5%A4%A7%E5%A4%A7%E8%8A%82%E7%9C%81%20Token%EF%BC%81%EF%BC%81/98c2d5c99cab4f4ee8d0b87148b8e928_MD5.png)

也可以在每个会话中的模型选择器中，将鼠标悬停在 **Orchestrator** 上，为该对话覆盖编排器的模型：

![图片](assets/Google%20Antigravity%20%E5%AD%A6%E4%BC%9A%E7%94%A8%20Orchestrator%20%E6%A8%A1%E5%9E%8B%E7%BC%96%E6%8E%92%E5%99%A8%EF%BC%8C%E5%A4%A7%E5%A4%A7%E8%8A%82%E7%9C%81%20Token%EF%BC%81%EF%BC%81/b769f6b068c52bf725606f300295489d_MD5.png)

在 **Antigravity CLI** 中也可以设置，输入 `/model` 命令，然后切换到 **Orchestrator** 选项进行设置：

![图片](assets/Google%20Antigravity%20%E5%AD%A6%E4%BC%9A%E7%94%A8%20Orchestrator%20%E6%A8%A1%E5%9E%8B%E7%BC%96%E6%8E%92%E5%99%A8%EF%BC%8C%E5%A4%A7%E5%A4%A7%E8%8A%82%E7%9C%81%20Token%EF%BC%81%EF%BC%81/bfe4b5d2e627e47cc41cda467a73ca2d_MD5.png)

这样设置和选择 Orchestrator 模型编排器后，它就能自动选择相应的模型干活了，无需手动干预。

## 写在最后

Orchestrator 最大的价值，就是 **通过模型之间的合理分工，在保证任务质量的同时，降低 Token 消耗，提高开发效率** 。

以前使用 AI 编程工具，我们往往需要在模型的智能程度、响应速度和使用成本之间做取舍。而 Orchestrator 则将不同模型的优势结合起来，自动完成规划、执行和审查工作。

对于大多数日常开发任务，建议直接将 Orchestrator 作为默认选项，没有必要让高成本的推理模型全程参与每一个编码环节。

**AI 编程并不是模型越强越好，而是让合适的模型做合适的事情。**

好了，今天的分享就到这里，后续会继续分享 Google Antigravity 的更多实用技巧，感兴趣的朋友可以关注我。

< END >

推荐阅读：

[教你 30 元就能拿下 Google AI Pro！！](https://mp.weixin.qq.com/s?__biz=MzU0OTc0NzAxMg==&mid=2247488181&idx=1&sn=d6c7bd2dc9ac556403c2abf1316424e8&scene=21#wechat_redirect)

[新手从 0 入门 Jev，手把手带你快速试玩！](https://mp.weixin.qq.com/s?__biz=MzU0OTc0NzAxMg==&mid=2247488102&idx=1&sn=521f2377b0f2b133b9a6fb88a23a151c&scene=21#wechat_redirect)

[Claude Code 命令大全（2026 最新版！）](https://mp.weixin.qq.com/s?__biz=MzU0OTc0NzAxMg==&mid=2247487805&idx=1&sn=7ce88b8eeabe31f31af93528806b3291&scene=21#wechat_redirect)

[玩转 Claude Code 的 23 个实用小技巧！](https://mp.weixin.qq.com/s?__biz=MzU0OTc0NzAxMg==&mid=2247485524&idx=1&sn=dfabb331208e1b3cef651ec766c9f618&scene=21#wechat_redirect)

[Claude 封号的原因终于被人找到了！！](https://mp.weixin.qq.com/s?__biz=MzU0OTc0NzAxMg==&mid=2247487816&idx=1&sn=2836d8b1d88794d69bb96131b233108d&scene=21#wechat_redirect)

更多 ↓↓↓ 关注公众号 ✔ 标星⭐ 哦