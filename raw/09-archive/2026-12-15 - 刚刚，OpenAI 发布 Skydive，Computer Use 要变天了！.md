---
source_url: "https://mp.weixin.qq.com/s/EVgGU0cBKp4wUO6poJ7bjQ"
title: "刚刚，OpenAI 发布 Skydive，Computer Use 要变天了！"
account: "JavaGuide"
published_at: "2026-12-15 17:07:29"
saved_at: "2026-12-16 06:15:54"
sync_id: "art_787fbb92ed794efc998bc8014b994cc4"
parse_status: "ok"
---

# 刚刚，OpenAI 发布 Skydive，Computer Use 要变天了！

你好，我是小 G。

Computer Use 大家应该都用过，AI 能直接操作你的电脑，很厉害吧？

**现在更牛逼了，你话还没说完，GPT 就已经动起鼠标了。。。**

今天凌晨，OpenAI 给 Mac 版 ChatGPT 上了个新功能，叫 Skydive[1]。你可以一边看着它操作，一边跟它说接下来怎么弄。中途改主意了，直接打断它就行。

我直接用这个功能打了一把王者荣耀，还拿了个人头，你敢信吗？

![](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg5SFNZINVF5ouibfEibkn0nUvqB5N6y6u6StRLZ2qoVliaPTpsdxU1dRicPYngmZqmw5l9Z7MuBUnqWGaBkGWlREopMnspZjL1jrgM/640?wx_fmt=png&from=appmsg)

OpenAI 发布 Skydive

挺巧的，昨天发布的 DeepSeek V4.1 Flash 1214[2] 也重点加强了操作电脑的能力。DS 官方演示让模型挑东西、找客服问参数，用的就是 Codex[3]。

有读者说，常规的测试都看腻了，要不让 GPT 打把王者荣耀试试？

排位就算了，队友是无辜的。。。

于是，我让 Skydive 开了把人机。**人机打人机，看看谁更像人机。**

还真让它拿了个人头！

你们注意看第 38 秒，回城读条都到一半了，它突然给取消了。

干嘛去了呢？往旁边挪了两步，接着回城。。。

不过，说实话我觉得用这玩意打游戏就是对 Token 和游戏的不尊重，真没必要。我这把游戏也是实测了三四分钟就直接自己接手了。

说实话哈，电脑上操作王者真的挺难搞的，Skydive 比我玩的好太多太多了。

## 跟 Codex 之前的 Computer Use 有啥区别？

之前我就给大家分享过，跟 Codex 聊完方案，可以让它自己去找反重力[4]审一遍。它俩慢慢聊呗，我正好可以干点别的。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg7iak9sydkWqg2U9BjZfdROWG1JrTdeFxu33VS2OQnQlkmasp7em5QyzMFI1icF9ibCTYSch9tYCUUdnb9aibgbo1dbc2rZ9F1e1ZE/640?wx_fmt=png&from=appmsg)

Codex 的 Computer Use 可以在后台操作 Mac

可要是我正跟 GPT 一块儿看技术方案，想找里面的一张架构图，又记不清在第几页，就可以这么跟它说。

> 往下翻，再往下翻一点……哎，过了过了，往回翻。对，就这张！

你说，这句“过了过了”，我咋提前写到提示词里去？**我得先看到那张图，才知道啥时候喊停啊！**

**那 Skydive 是怎么做到边听边操作的？**

之前 ChatGPT 操作电脑，得先截张图发给模型，模型看完决定点哪儿。点完了，菜单弹出来没有？里面有哪几个选项？再截张图发过去。

现在相当于直接给 GPT 开了个屏幕共享。整个桌面的画面实时传给模型，鼠标还在动，它就能看到屏幕上发生了什么。你说的话也一样，边说边往模型里传。

![](https://mmbiz.qpic.cn/mmbiz_png/icJuV9QZRqg4TDNdpFqVSD7nrbuQRbnBsvnLdhoDMlcJGg54fKfypyxzJnY57XE3rS6IhZfVke8S20oSUDnRibGhkTdgF2zWsg5VWBrMDknFE/640?wx_fmt=png&from=appmsg)

逐次截图与 Skydive 实时接收画面和语音的流程对比

看了下 OpenAI 公布的 OSWorld 2.1[5] 桌面操作测试结果，两边用的都是 GPT-6.1 Terra[6]，任务成功率差不多。用原来的 Computer Use 做一个任务要 11 分钟左右，换成 Skydive，**只要 2 分钟左右**。

还有个功能我觉得挺实用。碰到不会用的软件，你可以直接问 GPT，“下一步点哪儿？给我圈一下。”

它还真能在你屏幕上把那个按钮圈出来。要是看完懒得自己点，顺嘴再补一句，“算了，还是你来吧。”

## 怎么用上 Skydive？

目前 Skydive 只支持 Mac，正分批开放给 Pro 和 Business Premium 用户。欧洲经济区、英国和瑞士的 Pro 用户还得等等，Plus 暂时也用不了。

把 ChatGPT 桌面端更新到最新版，退出再打开。看左侧栏最底下，头像那一行，最右边有个小图标。鼠标移上去会提示 **Open Skydive**，点它就行。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg6M3FgQdkjOPKA9CLSK12rIe5MIEPmfxFoGgf9e5rGZOr1NMSIlHnHU2ibvuzVia0tINRBicdlDBzdRUx5yYOMtlAEG9MvhVckCn4/640?wx_fmt=png&from=appmsg)

侧栏底部的 Open Skydive 入口

第一次打开，按官方指引[7]点右边的 **Allow**，到 Mac 的系统设置里给 Skydive 开两项权限。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg52XQupw68ImekRtZ7e5ekvwTlWIIqQ8dMRCUctkuDLUw0micRALJre36LoUnbnRDLoMtSf33f8VqoxfbzhiayEx6BAReyFTExow/640?wx_fmt=png&from=appmsg)

Skydive 请求设备控制和屏幕录制权限

上面那项“设备控制和数据访问”，让它能点鼠标、敲键盘。下面那项“屏幕录制”，让它能看到你屏幕上的内容。想直接跟它说话，再给它开个麦克风权限就行。

设置好以后，在其他软件里也可以按快捷键调出 Skydive，默认是  `Control + 空格` 。想让它停手，点一下 Stop 就行。用完语音，记得点一下声波图标，让它停止收音。

对了，Skydive 跟 ChatGPT Work、Codex 共用额度。拿我每个月 200 美元的 Pro 套餐来说，按 OpenAI 的估算，一周的额度全拿给 Skydive 用，大概能用 10 个小时。

![](https://mmbiz.qpic.cn/mmbiz_png/icJuV9QZRqg7JbOpm17bwIhkpRn1c1JaoUYDWubqFAzM2X6vGo8LgG9jD0pfNZSWOXZXN67CLqzxHIxmck71hAYicE3tRrF6Z3AOYYDEfibZrs/640?wx_fmt=png&from=appmsg)

各套餐每周额度全用于 Skydive 时的预计时长

前两天为了把 Codex 的额度用完，我硬是蹬到了凌晨一点多，还剩将近 40%。

现在好了，**只要 Skydive 还在后台听，我一句话都不说也能消耗额度了。。。**

参考资料

[1] https://openai.com/index/meet-skydive/

[2] https://api-docs.deepseek.com/zh-cn/news/news261214/

[3] https://openai.com/index/codex-for-almost-everything/

[4] https://antigravity.google/

[5] https://osworld-v2.xlang.ai/

[6] https://deploymentsafety.openai.com/gpt-6-1-terra/skydive

[7] https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac

---
原文链接：https://mp.weixin.qq.com/s/EVgGU0cBKp4wUO6poJ7bjQ
