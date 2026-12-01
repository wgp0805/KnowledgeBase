---
title: "腾讯在GitHub开源了AI三件套，没一个是模型，但每一个都强的离谱！！"
source: "https://mp.weixin.qq.com/s/s8zHEWKLnUn7BBgAeSIWKQ"
author:
  - "[[冰v河]]"
published:
created: 2026-12-01
description: "腾讯开源的AI三件套强的真的很离谱！\x0d\x0ahttps://binghe.site"
tags:
  - "clippings"
---
冰v河 冰河技术 *2026年12月1日 09:13*

**大家好，我是冰河~~**

腾讯这两年在开源社区的动作不算高调，但细看下来，放出来的东西有一个共同取向：不碰模型本身，专挑 Agent 落地过程中那些绕不开、又没人愿意干的活。

我翻了一下他们近期的仓库，有三个项目值得放在一起看，它们的方向是连着的——**知识、入口、流程** ，正好对应 Agent 从“能聊”到“能干”之间缺的那几块。

## WeKnora：同一个知识库，三种用法

企业知识库这件事，做的人很多，但大多数止步于“上传文档，然后问答”。WeKnora 不太一样的地方在于，同一批文档进来，它能以三种形态被消费。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%9C%A8GitHub%E5%BC%80%E6%BA%90%E4%BA%86AI%E4%B8%89%E4%BB%B6%E5%A5%97%EF%BC%8C%E6%B2%A1%E4%B8%80%E4%B8%AA%E6%98%AF%E6%A8%A1%E5%9E%8B%EF%BC%8C%E4%BD%86%E6%AF%8F%E4%B8%80%E4%B8%AA%E9%83%BD%E5%BC%BA%E7%9A%84%E7%A6%BB%E8%B0%B1%EF%BC%81%EF%BC%81/ad0b6f5d253fc22d3d6a7299b85f0ca0_MD5.png)

最基础的是 RAG 问答，回答带引用出处，能追溯到原文哪一段。

往上一层是 Agent 推理，模型可以多步调用工具直接办事，不是只给答案。再往上一层是自动 Wiki，把散落的文档整理成互相链接的页面和知识图谱，适合做团队内部的长期知识沉淀。

出身是微信体系，官网域名挂在 [weixin.qq.com](http://weixin.qq.com/) 下面，但开放程度比预想的高。

企业微信、飞书、Slack、Telegram 这些 IM 都能接，网页里可以嵌问答组件；飞书文档、Confluence、Notion、语雀这些文档源支持自动同步。

技术底子是 Go 后端加 Vue 前端，向量库八种可插拔，pgvector、Elasticsearch、Milvus、Qdrant 这些都在列表里。

接了 27 家模型厂商，检索走混合检索加重排序，GraphRAG 可选。官方实测支持到四万文档级别的知识库。

最近一版加了个我觉得挺关键的东西：内置 MCP Server。每个工作区一个 `/mcp` 端点，等于把知识库直接发布给 Cursor、Claude Code 这类工具当外挂大脑用。Agent 不需要自己维护一套检索逻辑，接上端点就能查。

部署三条命令的事：

```
git clone 
            https://github.com/Tencent/WeKnora.git
           && cd WeKnora
cp .
            env.example
           .env
docker compose up -d
```

但官方文档里有一句警告得当真：生产环境必须内网部署，不要暴露公网。功能给得全，攻击面也就大，别拿默认配置直接上线。

## BrowserSkill：让 Agent 用你正在用的那个浏览器

Agent 操作浏览器不算新话题，但大部分方案都卡在同一个地方：云端跑的浏览器没有你的登录态，进不了内网系统，什么都要重新登录一遍。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%9C%A8GitHub%E5%BC%80%E6%BA%90%E4%BA%86AI%E4%B8%89%E4%BB%B6%E5%A5%97%EF%BC%8C%E6%B2%A1%E4%B8%80%E4%B8%AA%E6%98%AF%E6%A8%A1%E5%9E%8B%EF%BC%8C%E4%BD%86%E6%AF%8F%E4%B8%80%E4%B8%AA%E9%83%BD%E5%BC%BA%E7%9A%84%E7%A6%BB%E8%B0%B1%EF%BC%81%EF%BC%81/1c3d8e552cf303f7e800e7e885c1baf9_MD5.png)

BrowserSkill 的思路是反过来的。它不让 Agent 另起一个浏览器，而是让它直接用你此刻正在用的这个。

你登录过的内网后台、网页版系统，Agent 接着用就行，不需要重新认证。

形态是三件套：Rust 写的 `bsk` 命令行加常驻守护进程，再加一个浏览器扩展。装好之后，任何能开终端的 Agent，Cursor、Claude Code、Codex、OpenClaw 这十来个都行，都能拿到一组浏览器工具。

几个设计细节能看出分寸。Agent 的任务跑在独立的 Agent Window 里，你看得见，随时能停。要借你的标签页时会先弹确认，用完归还。

登录、验证码这类只有人能做的步骤，它会主动交还给人——**“人在回路”是产品机制，不是事后补的提示词** 。

代价也直白：Agent Window 不是安全沙箱，Agent 是以你的登录身份在操作。官方反复强调只派给信任的 Agent 和任务，别拿它跑来源不明的自动化。隐私方面倒是干净：没有强制云服务，没有产品遥测，扩展本身不调用任何 AI 厂商。

安装三步：

```
curl -fsSL 
            https://raw.githubusercontent.com/Tencent/BrowserSkill/main/install.sh
           | sh
# 浏览器商店装扩展，弹窗启用本地连接
bsk install-skill
```

三个月近八千星，发版很勤。这条路子对不对，市场已经给出了一部分答案。

## LoopForge：给编码 Agent 套一套流程

LoopForge 不做编码 Agent，它管的是编码 Agent 怎么干活。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%9C%A8GitHub%E5%BC%80%E6%BA%90%E4%BA%86AI%E4%B8%89%E4%BB%B6%E5%A5%97%EF%BC%8C%E6%B2%A1%E4%B8%80%E4%B8%AA%E6%98%AF%E6%A8%A1%E5%9E%8B%EF%BC%8C%E4%BD%86%E6%AF%8F%E4%B8%80%E4%B8%AA%E9%83%BD%E5%BC%BA%E7%9A%84%E7%A6%BB%E8%B0%B1%EF%BC%81%EF%BC%81/be2c0bda26b823961b400453d0db5ef9_MD5.png)

给 CodeBuddy、Codex、Cursor、Claude Code 这些工具装上同一套多阶段工作流：先理解需求、确认边界，再设计、实现、独立评审、测试交付。

它要治的都是实际踩过的坑——需求没对齐就动手、实现越界、自己写自己审、长任务断了丢上下文。

两个设计我觉得比较实用。一是交付留痕：任务结束，确认过的需求、技术设计、独立评审的发现、测试结果，全部归档到 `artifacts` 目录，交接和复盘有据可查，而不是只留一个 diff。二是断点续跑：状态持久化，中断之后一条命令接着跑。

还有一个本地可观测面板，把每个会话的 token 消耗、成本曲线、工具失败率摊开看。这类数据平时都锁在各家 Agent 的黑盒里，现在至少有个总表。

团队的边界感是清楚的：README 里明说一次性的小改动直接用编码 Agent 就行，它的定位是中大任务和需要留痕的团队工程。

```
npx -y loopforge-cli@latest install codebuddy
# 会话内启动：/start-devflow "任务描述"
# 断点续跑：/resume-devflow {task_slug}
```

用之前留意官方警告：部分宿主配置会开启自动执行模式，只在可信项目里使用。

## 三样东西放在一起看

腾讯挑的位置很一致：不碰模型，全在“Agent 能不能真用起来”的必经之路上。

知识解决的是“Agent 不知道你公司的事”，浏览器解决的是“Agent 进不了你公司的系统”，流程解决的是“Agent 干活没规矩”。三个问题都不性感，但每一个不解决，Agent 就只能停在演示阶段。

姿态也一致：全 MIT，不绑云，没有强制遥测，“人在回路”写进机制而不是写在宣传语里。

大模型能力普惠之后，这类配套件的价值会越来越显性。WeKnora 已经验证过了，BrowserSkill 正在验证，LoopForge 刚上路。要不要用，取决于你手头的 Agent 现在卡在哪一步。

**项目地址：**

Weknora： [https://github.com/Tencent/WeKnora](https://github.com/Tencent/WeKnora)

BrowserSkill： [https://github.com/Tencent/BrowserSkill](https://github.com/Tencent/BrowserSkill)

LoopForge： [https://github.com/Tencent/LoopForge](https://github.com/Tencent/LoopForge)

**好了，今天就到这儿吧，我是冰河，我们下期见~~**

推荐阅读：

[给大家推荐一款AI短剧生成平台](https://mp.weixin.qq.com/s?__biz=Mzg4MjU0OTM1OA==&mid=2247515806&idx=1&sn=6214e0ec2a9ebc09b1c68eb23e818eae&scene=21#wechat_redirect)

[给大家推荐一款可直接使用的AI-CR系统](https://mp.weixin.qq.com/s?__biz=Mzg4MjU0OTM1OA==&mid=2247515790&idx=1&sn=5aeda9e93df686b5e753cb9870fda0da&scene=21#wechat_redirect)

**微信扫一扫赞赏作者**

AI开源合集 · 目录

阅读原文