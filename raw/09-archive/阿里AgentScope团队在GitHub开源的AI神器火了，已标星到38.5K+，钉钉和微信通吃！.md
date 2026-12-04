---
title: "阿里AgentScope团队在GitHub开源的AI神器火了，已标星到38.5K+，钉钉和微信通吃！"
source: "https://mp.weixin.qq.com/s/GtSL7v15ppNI5xZvMRuV6A"
author:
  - "[[冰v河]]"
published:
created: 2026-12-04
description: "阿里开源的这个AI项目确实很强！！\x0d\x0ahttps://binghe.site"
tags:
  - "clippings"
---
冰v河 冰河技术 *2026年12月4日 11:29*

**大家好，我是冰河~~**

起因很朴素。我有台闲置的旧笔记本，本来打算卖掉，后来想想不如改成常年开机的小主机，跑点自动化脚本。

既然机器一直开着，就想顺手挂个 AI 助理，最好能在微信、钉钉里直接对话，省得每次都开浏览器。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/mciaHGibPzCIT2scG9Ok458BPqjwd8rxFThlxciboqCEZ4scicDjpicO6mV0BMR7Jf1pzCLRK4m3q1sr2IvKEzouJFpw5ZSZHWEaveTL2E6QN7B0/640?wx_fmt=png&from=appmsg#imgIndex=0)

试了几个方案，最后落在 QwenPaw 上。用了十天左右，我决定认真写一次，因为它确实解决了我不少问题，但也确实有几个地方让我在装完第一晚就想把它卸了。

## 先说清楚它是什么东西

QwenPaw 是阿里 AgentScope 团队开源的常驻 Agent 服务， [Apache-2.0，38.5K+星。仓库二月底建的时候叫](http://apache-2.0,38.xn--5k+-i78f.xn--4kqpgr1b18hwvqna12e606bnkcw85d/) CoPaw，后来改名，阿里云帮助中心现在还能搜到旧名字。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/mciaHGibPzCIRxy3qKLogtk0QbOEt5au31mW0ia5ZP7sRS2YIDXB2EkLmpUyf3JADYpnOcp4TwCsXgTMzNlTsMSliczVNvwEawajKYoUZ6icbT24/640?wx_fmt=png&from=appmsg#imgIndex=1)

它的核心结构不复杂：一个跑在你机器上的服务，一份记忆，挂若干个聊天入口。

你不需要专门打开一个网页界面，在钉钉、飞书、企业微信、QQ、Telegram 这些地方发消息，它就在后台接着。

这和“网页版 ChatGPT 换了个壳”是两回事。网页版你关掉就没了，常驻服务是你合上笔记本盖、拔掉网线去睡觉，它还在那台机器上跑着。当然，前提是你得有一台常年不关的机器。

## 我为什么选它，而不是别的

选它之前我看过几个同类。有些只支持海外渠道，WhatsApp、Teams、Discord 一堆，但国内办公真正用的钉钉、飞书、企微，要么没有，要么做得敷衍。

![图片](https://mmbiz.qpic.cn/mmbiz_jpg/mciaHGibPzCISIQVds9symmu3usDSwNLkjiaUNQyFJksCJgtxchXCOD2pe9Jno0RARjicvadZbibGkFdPw8cjU4z3mohPHRS2f1hCuzibibZCn4Bg4/640?wx_fmt=jpeg&from=appmsg#imgIndex=2)

有些做得挺全，但装完之后发现要配一堆环境变量、改一堆配置文件，折腾两小时还没跑通第一条消息。

QwenPaw 打动我的地方很具体：`plugins/channel/` 下面有 18 个渠道目录，钉钉、飞书、微信、企微、QQ、元宝、小艺、Discord、Telegram、iMessage、Slack、Matrix 都在。而且它不是“能收消息就算接入了”。

钉钉群聊要显式配 `robot_code`，工具调用的展示长度能单独调；QQ、Telegram、企微各带一个 `              tool_guard.py            `，把审批卡片做到了聊天窗口里。

这些细节说明做的人自己用过钉钉群和企微，知道审批流和机器人卡片是实际办公里绕不过去的东西，不是接口文档里写写就算完的。

## 记忆落到文件

我本来差点把它卸了，是记忆机制让我决定再给一次机会。

它的三层记忆全部是 Markdown 文件，放在你能直接打开看的地方。`              MEMORY.md            ` 放少量核心记忆；`memory/             2026-11-02.md           ` 加同名目录放当天笔记；`digest/` 放整理过的知识库，分 personal、procedure、wiki 三类，用 Wikilink 互相串。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/mciaHGibPzCIRPGFUH6NgbDkZ6OKaBpP4VVPMkD5DpcAgMIabrRpGHiaDDmRYkLfxCG8WCum1nKXcrhdCpoulqfk8ZTBeG4M1vV5c70gwUQSkM/640?wx_fmt=jpeg&from=appmsg#imgIndex=3)

底层是同一个团队的 ReMe，索引器把 Markdown 建成 AST，按标题层级递归切，超长表格按行切并重复表头，每片带祖先标题和原文件行号。

我为什么在意这个？因为之前用过的 Agent，记忆都存在向量库里，模型记错了一条，你不知道它在哪、也不知道怎么改，只能整个清空重来。

QwenPaw 的记忆是文件，模型记错了，你打开对应的 md 删掉那行就行。

这个设计对建立信任的价值，比我用过的任何“记忆管理面板”都大。

ReMe 在 LongMemEval 上 89.4%，BEAM 100K 是 66.1%，BEAM 1M 是 65.0%。这是记忆库本身的分数，不是端到端，文档自己也写了不代表每一种真实业务。我认这个态度。

## 如何安装不踩坑

pip 装：

```
pip install qwenpaw
qwenpaw init --defaults
qwenpaw app
```

Python 3.11 到 3.13。装完打开 `http://127.0.0.1:8088/`。

一键脚本连 uv 和 Node 一起装：

```
curl -fsSL 
            https://qwenpaw.agentscope.io/install.sh
           | bash
```

Docker 是三个卷：

```
docker run -p 127.0.0.1:8088:8088 \
  -v qwenpaw-data:/app/working \
  -v qwenpaw-secrets:/app/
            working.secret
           \
  -v qwenpaw-backups:/app/
            working.backups
           \
  agentscope/qwenpaw:latest
```

data 放配置和记忆，secrets 单放 API 凭证，backups 放备份。密钥和数据分家，这个划分我认为是对的。

不想花钱接 API 也能用，内置的 QwenPaw Local 是 [llama.cpp](http://llama.cpp/) 运行时，控制台点下载，按硬件推荐 QwenPaw-Flash 的某一档，2B 到 35B-A3B 都有，Q4 和 Q8 量化可选。

但装完之后，我把文档和源码对着读了一遍，发现几处默认值不太对劲。

工具守卫里有个 `ShellEvasionGuardian`，七项检查，专门对付命令替换、标志位混淆、反斜杠转义空白、裸换行、引号错位这些绕过手法。

文档写着默认全关。我去源码里找到那句 `if not              self._check_enabled.get(check_name,            False): continue`，确认缺省就是 False。

也就是说，这层偏细的反混淆防护，装上就是关的，得自己去控制台勾。

内置的规则本身倒是不含糊：21 条 YAML，从 `rm -rf`、`mkfs`、Fork 炸弹、`curl | bash`、`/dev/tcp` 反弹 shell、`sudo` 提权，到 `$IFS` 注入、Unicode 空白绕过、`/proc/self/environ` 读环境块，比我预想的细。

技能扫描也有类似的问题。控制台那个下拉框默认是“仅提醒”，扫出问题了记一条告警，技能照样能启用。

要真的拦下来，得手动切到“拦截”。白名单绑的是 SHA-256 内容哈希，技能改一个字节哈希就变，白名单失效重扫——这个设计比按名字放行严谨，但默认不拦这件事本身，值得留意。

## 容器里跑，最底下那层是空的

这是我觉得最需要说清楚的一点。

QwenPaw 的安全设计有五层，最底下那层是沙箱，靠内核机制隔离：macOS 用 Seatbelt，Linux 用 Bubblewrap 或 Landlock，Windows 用 AppContainer 或受限令牌。这层是其他四层的基础。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/mciaHGibPzCISsZ1uq2RGMBTMdWWRp5gK3OHJib1DgBVZic9nkfhFrOfMsELoY20klb5x6aIf0IzvD9bbELIlvkoDiaJvSMVyr3AiaXRTpZa2cIec/640?wx_fmt=jpeg&from=appmsg#imgIndex=4)

但文档的限制页写得很直白：容器环境通常没有可用的内核后端，QwenPaw 会回退到 `mode=none`，此时所有隔离类约束都被忽略。用 Docker 部署，五层里的底座就是空的，只剩四层在岗。

同一页还写着：`max_processes` 和 `max_memory_mb` 会被接受但任何后端都不强制执行；`env_mode="allowlist"` 没实现，而它本意正是防止宿主机 API key 漏进沙箱子进程；Windows 上不用管理员跑，`network_allow` 从不生效。

官方把这些写进文档、还不允许日志静默丢弃，这一点我认。但这些东西写在限制页，不是选型页，很多人装之前根本不会翻到那一页。

还有个细节：官方文档首推的 `qwenpaw init --defaults`，副作用是遥测自动接受。

采的东西列出来了——版本号、安装方式、系统版本、Python 版本、CPU 架构、有没有 GPU，每版本收一次，声明不含个人数据、文件、凭证、IP。真在意就走 `qwenpaw init` 交互式，它会问你。

## 十天用下来，我的真实感受

QwenPaw 不是装完就能放心托付密码的东西，但它确实是一个能长期挂着的助理。

我现在的用法是：每天早上八点，它自动整理前一天的工作笔记，推到飞书群；我在钉钉群里 @ 它，能查资料、记待办；晚上回家在终端敲 `qwenpaw` 起全屏 TUI，跟网页端和 IM 渠道共享同一个 Agent、同一份记忆、同一个会话。

它适合谁？手里有台常年开机的机器，想让 AI 常驻钉钉、飞书、企微，替你收消息、出简报、跑定时任务的人。对数据出内网敏感的小团队。愿意折腾本地模型、走离线路线的人。

不适合谁？想一句话生成一个 Agent 应用的人。指望开箱即安全的人。只接一个渠道、为它单独起一套常驻服务的人。

项目38.5K+星，但星数跟成熟度关系不大。它还在长，值不值得用，取决于你愿不愿意接受“默认值只是厂家替你做的选择”这件事。

我的建议是：装完之后，先去设置里把七项 shell 规避检查打开，把技能扫描切到拦截，再考虑把钉钉群交给它。在把它当成可以托付的助理之前，先把它当成一个随时能关掉的常驻服务。

项目地址： [https://github.com/agentscope-ai/QwenPaw](https://github.com/agentscope-ai/QwenPaw)

**好了，今天就到这儿吧，我是冰河，我们下期间~~**

推荐阅读：

[给大家推荐一款AI短剧生成平台](https://mp.weixin.qq.com/s?__biz=Mzg4MjU0OTM1OA==&mid=2247515806&idx=1&sn=6214e0ec2a9ebc09b1c68eb23e818eae&scene=21#wechat_redirect)

[给大家推荐一款可直接使用的AI-CR系统](https://mp.weixin.qq.com/s?__biz=Mzg4MjU0OTM1OA==&mid=2247515790&idx=1&sn=5aeda9e93df686b5e753cb9870fda0da&scene=21#wechat_redirect)

**微信扫一扫赞赏作者**

AI开源合集 · 目录

阅读原文