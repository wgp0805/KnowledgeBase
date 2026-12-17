---
title: "又一个神级绘图Skill开源了！"
source: "https://mp.weixin.qq.com/s/fmHWygIY6RZjLMXcPc2a2Q"
author:
  - "[[小G]]"
published:
created: 2026-12-17
description:
tags:
  - "clippings"
---
小G JavaGuide *2026年12月17日 15:54*

你好，我是小 G，JavaGuide 作者。前两天我把写技术文章时常用的三种画图方式整理成了可以单独安装的 Skill。

不少用过的朋友，都直呼非常好用。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg63HAx8ib21ARsVp71uEv0u9XRmkPibd0dcHKb0KYpQQWyWCENL7QbqRBLJk61LUUjiatv3Z27l55Nibiayd7Xh6M0YorxHh2E5rJoo/640?wx_fmt=png&from=appmsg#imgIndex=0)

我其实本来是只想开源其中两个的，但后面还还是决定都开源出来好了。

- 如果想要更形象的可视化效果，可以用 `xg-tech-diagrams` 画插图。 **这个需要模型支持生图，推荐用 GPT Image 或者 Nano Banana。**
- 如果后面还得调整，可以用 `xg-drawio` 生成可编辑的 `.drawio` 配图。 **模型不支持生图也能用。**
- 想精确控制图里的数字和连线，直接把图放进正文，可以试试 `xg-svg`。 **同样不用生图模型。** 我整理了 24 张 SVG 样图供大家参考。

**Codex、DeepSeek Harness、Claude Code、WorkBuddy** 等支持 Agent Skills 的工具都能用这三个 Skill。

这几个 Skill 每一个都优化完善了挺久，xg-drawio 这个从 Skill 刚出生那会就有了，后面随着 AI 能力进化，持续同步更新完善了好多版本。

项目地址： **[https://github.com/Snailclimb/xg-tech-diagrams](https://github.com/Snailclimb/xg-tech-diagrams)**

拿 **读缓存** 举个例子。服务先查缓存，命中就直接返回，没命中才去查数据库，回填缓存后再返回。用三个 Skill 分别画一遍，大家可以点开看大图。

**技术插画 · xg-tech-diagrams**

![图片](https://mmbiz.qpic.cn/mmbiz_jpg/icJuV9QZRqg4FXGXHl3qzLO7yBw0v0ZlwKPI02z4wBoqzj2aibEFicI2qIicsF4icuia8lDYf9mlB0vW7sVegTcw77jVNwjBTEHiczxnsUatiabDUrE/640?wx_fmt=webp&from=appmsg#imgIndex=1)

想换种画法？去在线配图风格库看看 19 种风格。

**[https://draw.javaguide.cn/](https://draw.javaguide.cn/)**

![图片](https://mmbiz.qpic.cn/mmbiz_png/icJuV9QZRqg6OdFjnzNZUay4CCChNb70Lsib5eqYGyAib0z4Gh1vbXcVJ4loQuzcOUyvkllicvZOGBADpDddl481GSIL7fGNyAOwajDCIDqic9f8/640?wx_fmt=png&from=appmsg#imgIndex=2)

**可编辑流程图 · xg-drawio**

![图片](https://mmbiz.qpic.cn/mmbiz_png/icJuV9QZRqg553G5KXzyIZ3eY3LsHk5IDicrpN3uojGYsQ2E43K8BBKU1Houuu3ep0iaoywpFjLiaBOCZChtgIRGolF3eDVb7u5e4n3JWg6I7m8/640?wx_fmt=png&from=appmsg#imgIndex=3)

想给查库加个异常分支？下载.drawio 源文件，直接拖动节点、修改连线。

**两次请求对比 · xg-svg**

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg6tzk2gwL987bCZ4fk3MtzxjkicVUwhYYpg6mgibPmT3WomTTZR2eAepdtPM5NLUPeiaHvlSkgWxJ17Ffj99EFgb94R69yHafibia6Q/640?wx_fmt=png&from=appmsg#imgIndex=4)

为什么第二次不用查库？看这张 SVG，下面那组箭头只在应用和缓存之间往返。

## 怎么安装？

最省事的办法是让 Agent 帮你装，一句话的事：

> 帮我装一下这个仓库里的绘图 Skill： **[https://github.com/Snailclimb/xg-tech-diagrams](https://github.com/Snailclimb/xg-tech-diagrams)**

只需要其中一个，直接告诉它名字就行。习惯用命令行的同学，也可以按需执行下面的命令。

```
# 只装 AI 技术插图
npx skills add Snailclimb/xg-tech-diagrams --skill xg-tech-diagrams

# 只装可编辑图表
npx skills add Snailclimb/xg-tech-diagrams --skill xg-drawio

# 只装静态 SVG 配图
npx skills add Snailclimb/xg-tech-diagrams --skill xg-svg
```

**想手动安装？** 下载并解压仓库，把 `skills/` 下的 xg-tech-diagrams、xg-drawio 或 xg-svg 整个文件夹复制到对应目录。下面的路径都从你写文章的项目根目录算起。

| 平时用的工具 | 把 Skill 文件夹放到哪里 |
| --- | --- |
| Codex | `.agents/skills/` |
| DeepSeek Harness | `.dsh/skills/`<br>或 `.agents/skills/`，任选一个 |
| Claude Code | `.claude/skills/` |
| WorkBuddy（项目模式） | `.codebuddy/skills/` |

比如你在同一个项目里用 Codex 和 DeepSeek Harness，装一份就够了。以 `xg-drawio` 为例，装好后应该能看到 `.agents/skills/xg-drawio/             SKILL.md           `。

想先看看有哪些画风？直接打开在线配图风格库就行，不用安装。下载项目后，也可以用浏览器打开本地的 gallery/ [index.html。](http://index.html./)

## 如何使用？

写完文章后，最简单的方式就是直接把全文发给 Agent，或者告诉它文章的文件路径，让它自己判断哪些地方配上图更容易看懂。这里以 xg-tech-diagrams 为例：

> 用 $xg-tech-diagrams 给这篇文章配几张书架手绘风格的插图，告诉我每张图适合放在哪一段后面。

如果想先看看配图方案，可以换个说法。

> 用 $xg-tech-diagrams 看看这篇文章哪些地方值得配图，每张图要讲清楚什么，先别画。

### xg-tech-diagrams 绘制插图

下面是配图风格库的截图。我个人比较喜欢 **书架手绘** ，截图下面的两张图用的就是这种风格。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg67DBNtHh9ia7kZ3XBgT08oKQygPDW9UiaQiax5oZU2cdvZRCDcwscV0bGF9n7wm3EEmMbfgdJVhcZkw72uCx453YdoycHOY3AJSQ/640?wx_fmt=png&from=appmsg#imgIndex=5)

书架手绘 · Redis 消息机制对比

![图片](https://mmbiz.qpic.cn/mmbiz_png/icJuV9QZRqg4ZPwAFA5R6keCq55XWZQhL7bNSywpfDw0AO9VENJibqqj0G0VBoFKX3RjR1xEc0sJRnltfH0bcw6f8icYWw3yOtdWwRMqrL3kKw/640?wx_fmt=png&from=appmsg#imgIndex=7)

书架手绘 · 标准流程与辩论流程

本地图鉴中的书架手绘精选了 3 张 Go 样图。用 BK10 Channel 发送 对照不同条件下数据的去向，用 BK09 优雅停机 展示正常完成和等待超时，用 BK15 事务与连接池 解释代码为什么卡住。

注意：这里只是为了演示，实际使用不需要这么复杂，你直接让 AI 自己用 Skill 自己根据文章或者情况绘制就好，很简单方便的。

> 用 $xg-tech-diagrams 的书架手绘风格，参考样图 BK10，分三行画出查询商品价格的路径。第一行本地缓存命中，第二行本地未命中但 Redis 命中，第三行两级缓存都未命中，需要查数据库。

拿上面截图里的 LRU 缓存淘汰示意图 举个例子。你可以直接把要讲的内容发给 Agent。

> 用 $xg-tech-diagrams 的图解百科插画风格，帮我画一张图，讲清楚 LRU 是怎么淘汰数据的。
> 
> 缓存最多能放 3 条数据。用一个三格信架表示缓存，最近访问的卡片放在最左边。现在从左到右依次是 A、B、C。先访问一次 B，再放入 D，把每一步的变化画出来。

**没想好用哪种风格？** 把文章里需要配图的那一段贴过去，让它先帮你选。

> 用 $xg-tech-diagrams 给这段内容推荐两种配图风格，找现成的样图给我对比一下，先别画。

**只想要绘图提示词？** 在需求后面加一句“只给我提示词，先别画”就行。

### xg-drawio 生成 drawio 配图

**电脑上没装 [draw.io，也能用这个](http://draw.xn--io,-l68dmji86r1krsf1a/) Skill 画图。** 比如，想给一篇讲缓存的文章配图，直接把流程说清楚就行。

> 用 $xg-drawio 画一张缓存读取流程图。命中就直接返回，未命中才查数据库、回填缓存，最后返回数据。

默认会得到一份可编辑的 `.drawio` 文件。打开 [draw.io](http://draw.io/) 在线编辑器，选择“文件 → 从以下位置打开 → 设备”，就能打开这份文件，拖动节点、修改连线。想放到文章里，再点“文件 → 导出为”，选 PNG 或 SVG 就行。

如果你安装了 [draw.io](http://draw.io/) 桌面版，还可以让 Agent 改完图顺手导出 PNG。拿上面的缓存流程图试试。

> 用 $xg-drawio 修改这份缓存读取流程图。如果数据库里也没有这条记录，直接返回“未找到”，不回填缓存。保留原图，另存一份.drawio，再导出 PNG。

我一般会顺着图里的箭头走一遍。比如这次修改，缓存命中时就不该查库，数据库没查到时也不该走到“回填缓存”。

一篇文章要配好几张图，也可以放进同一个文件里。比如这份订单示例就有两页。第一页讲订单在哪一步可以取消，第二页单独讲支付成功后谁来更新订单。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg5w70f8HgfBRqUrFAslAXnXK1dOqPQ90AAKhcS8pE5ibBeEPHVKL9iaZ0yrn2KP8zTMOz9AjRkOs8bjlkQXVqxQ8rsGSDNs2j0ibI/640?wx_fmt=png&from=appmsg#imgIndex=8)

> 用 $xg-drawio 把订单示例的第二页导出成 SVG，再把两页合成一份 PDF。不要改源文件。

同样是讲订单，如果想让读者看懂订单表和订单明细表是怎么关联的，就可以画一张 ER 图。我把用 `xg-drawio` 画的 **6 种技术图** 拼在了一起，大家可以对比着看。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg5MUPt4s4XYASUSFiaI1gzryRJLgkgmC5mc2Oc8icGpj5ZAgenxvufibhiba41rctjKQEsrhjg3vnCFrvBze2CL7KKRZseOb0RG2X0/640?wx_fmt=png&from=appmsg#imgIndex=9)

想自己改改看？下载这 6 张图的 [draw.io](http://draw.io/) 源文件。第 1 页是拼图，第 2～7 页每页一张图，可以单独修改和导出。

写到更复杂的后端设计时，同样用自然语言把边界、异步通道和异常出口讲清楚就行。比如讲事务发件箱（Outbox）怎么保证下单事件不丢：

> 用 $xg-drawio 画一张订单事务发件箱架构图，分生产侧、消息通道区和消费侧。生产侧同事务写订单表和发件箱表，中继拉取待发事件投递到主题并在确认入队后回写已发送；消费侧同事务记 event\_id 去重并扣减库存、提交后再确认，重复只跳过已处理消息，重试耗尽转死信队列。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg6FUdufg38FUKDV7cqZw2LjmPFhe3pby4EzqeLZEG54nv5j4CjVkIoSjPHSeJms4ytDUOHDlg44EIicMK5t03ye1C0YibKJqWZzU/640?wx_fmt=png&from=appmsg#imgIndex=10)

需要调整分区或增减下游服务？直接打开事务发件箱.drawio 源文件拖动修改。

如果配图主要在文章正文或手机里阅读，可以让它画成两列竖向流程。比如讲 **支付扣款超时与重试** 时，把“超时或断网”和“明确终态”分开：

> 用 $xg-drawio 画一张适合手机正文阅读的支付扣款重试流程图。限定渠道支持幂等，只画成功、明确拒绝、超时或断网这几类结果：超时或断网带同一幂等键退避重试最多 2 次，耗尽后挂起待查单对账、不直接判失败；终态响应中成功更新已支付，明确拒绝直接标记失败不再重试，并在图底注明“处理中”需查单对账而非再次扣款。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg6YPn11KFnxGFx3h0eStfyGoGxssIicITJoMkVPianq4oicuABDfNjnoibEibSzoG2KpFZkG4wJvANicPzVrH2zx54ZJ31hf7qiby2pnE/640?wx_fmt=png&from=appmsg#imgIndex=11)

这份支付重试.drawio 源文件也可以按你的业务重试次数直接改字。

画图不需要接入绘图模型。项目里附带的生成、结构检查和单页编辑工具以及导出工具都只用 Python 3.9+ 标准库。自动导出时找不到桌面版，Agent 会保留源文件，不会自动安装软件或把图传到网上。

### xg-svg 绘制技术配图

不确定怎么画，直接把想讲清楚的问题告诉 Agent 就行。比如，购物车合并时重试了一次，为什么没多出一双鞋？

> 用 $xg-svg 画出购物车合并的重试过程。游客车 1 双，账号车 2 双。首次合并已提交但响应丢失，重试时用原标识 M1 查回合并记录。让读者看清为什么仍是 3 双鞋。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg7GZPUhLB6Tng2ocfBkpqhVKLTPrrichuOrRQPZCct7qoWJtGuV67LxTNIxz9gQMzEic2w2h2L5hZlcX24w4xNWdwTOjfH05Co2I/640?wx_fmt=png&from=appmsg#imgIndex=12)

下面这三张图都是用 DeepSeek Harness 调用 `xg-svg` 画的，点开就能看原图。

**主从复制 · 时间轴图解**

同样是讲主从复制，想讲清楚“请求发给了谁”，画出请求和返回就行。想讲清楚“写入成功了，为什么还能读到旧价格”，把主库和从库的价格放在同一条时间轴上更直观。图里浅黄色的部分，就是两边价格不一致的那段时间。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg5mdcUticzFN0mdKh4yO9jYOkZyoxTMwJiaiakX2d7hHDk2ViaKCq4A4NOlZjUPpSiacnjuMOa2AQvGclSERqO7ltRfB6pkK9yV9YUQ/640?wx_fmt=png&from=appmsg#imgIndex=13)

**环形队列 · 数据结构图解**

C 写到了下标 0，为什么还排在 B 后面？从队首 `head` 开始读，读到 `tail` 前一格为止。经过的下标依次是 3、4、0，对应的元素就是 A、B、C。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg73JJp6VtUqJgiaBflYibsMt2c9SiatxMlUnYmNZGDS6ibc3kicPtZH4HT1dVKBobZ8Y2l2qtFOuXuPAL9r0rslgkmJwsn5rJkTib7yE/640?wx_fmt=png&from=appmsg#imgIndex=14)

**重复通知 · 书架浅色**

一箱书有 12 本，这次要出库 3 本。同一条出库通知收到了两次，最后还剩几本？看看两封信上的事件号，再数数架子上的书。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg6XJpvxGibw9qdVokjpTCUHkaMU629uTbu1zoqEndqLEtvwxwltTC9ccNWLMQwWIqKIY2kcsPHfGSrpV3ajAKxdliatP5ykKkT48/640?wx_fmt=png&from=appmsg#imgIndex=15)

下载项目后，用浏览器打开 SVG 图集就能看 24 张原图。可以按位置、归属、时序等八类关系筛选，也可以直接搜图里的字，比如“布隆过滤器”“PUBLISH”。搜“Go 横版”能找到左右对照、逐列换算和共用时间轴的三张示例。点开图片能看原始尺寸，手机上可以用两根手指放大。

图集里还可以直接选画法，复制调用语句。默认用 **书架浅色** ，讲服务调用可以试试 **极简工程** ，讲数组、队列用 **数据结构图解** ，讲等待、延迟用 **时间轴图解** 。这 23 个图元可以拆开用，文字和线条都能改。

担心手机上看不清？让 Agent 用检查脚本按正文宽度和 320 px 各预览一次。打开对照页，能看到关键读数缩小后还有多大、哪些字可能贴边或被线穿过。脚本还能帮你找出交叉、重合和穿过其他节点的连线。只需要 Python 3.9+ 和浏览器。

### 配图风格选择

我建议先看看风格库里的 **同题对比** 。同一段内容换个画法，区别就很直观了。

| 同一个问题 | 可以对比什么 |
| --- | --- |
| 开发工作流 | 审批没通过，退回哪一步？对比 6 种画法，沿着流程图的折线或工厂的回送带找答案。 |
| 缓存读取 | 缓存没命中，查到数据后先做什么？对比 6 种画法，跟着仓库里的包裹或档案卡看回填过程。 |
| 工具编排 | 谁决定下一步调用哪个工具？对比 6 种画法，看看机器人什么时候只要交任务单，什么时候得自己操纵拨杆。 |

也可以自己挑 2–4 种风格，分别点“加入对比”。如果文章主要在手机上看，建议把图宽切到 320 像素，看看图里的小字和箭头还能不能看清楚。

选好后，点“复制调用”，把复制出来的这句话和正文一起发给 Agent。

> $xg-tech-diagrams 用书架手绘风格配图。

一般说清楚风格名称就够了。想让新图沿用某张样图的画风，再到详情里勾选“指定这张样图”，复制的内容就会带上样图编号。

### 给配图加署名

点风格库顶部的“署名”，选择“自定义”，填上名字，选好位置，保存即可。比如，你想在左下角加上“技术笔记”，就可以这样调用。

> $xg-tech-diagrams 用书架手绘风格配图，左下角署名“技术笔记”。

默认跟随 Skill 的设置，首次安装不加署名。选“不署名”后，复制的语句里就不会带上你的名字。浏览器会记住你的选择，点“清除署名偏好”可以删掉保存的名字和位置。

如果你习惯直接在对话里用这个 Skill，可以把常用的画风、画幅和署名写到 `.local/             preferences.md           ` 里。比如“默认用书架手绘，横版，右下角署名技术笔记”。具体见本地设置。

### 绘图提示词示例

想先试试出图效果，直接复制下面任意一段提示词就行，不用安装 Skill。

| 风格 | 提示词 | 重点检查 |
| --- | --- | --- |
| B 极简工程 | 文档读取权限 | 无权读取时停在 403 |
| F 扁平卡通 | 领取任务 | 每张卡只交给一个人 |
| I 等轴微缩 | 异步复制 | 写入到主库，备库可能滞后 |
| J 编辑拼贴 | 只暂存一处修改 | 工作区里仍有两处改动 |
| P 黑板粉笔 | 查找第一个 5 | 命中重复值时继续缩小范围 |
| Q 工程手稿 | 齿轮和齿条 | 上方齿轮顺时针转，下方齿条向左移动 |

## 开发和测试

### 怎么维护配图风格库？

平时只用风格库的同学，和之前一样，双击 Skill 里的 gallery/ [index.html](http://index.html/) 就能用。保留整个 Skill 文件夹，页面会直接读取里面的样图和风格说明。

如果想改风格库，改下面这几个源文件就行。

| 想改什么 | 源文件 |
| --- | --- |
| 页面结构和帮助文案 | [index.template.html](http://index.template.html/) |
| 布局、配色和手机端样式 | [gallery.css](http://gallery.css/) |
| 搜索、对比、收藏和复制调用 | [gallery.js](http://gallery.js/) |
| 风格、样图、同题分组和选用建议 | [catalog.json](http://catalog.json/) |

改完后，在仓库根目录执行下面的命令。只需要 Python 3.9+ 标准库。

```
# 重新生成 Skill 里的 gallery/
            index.html
          
python3 scripts/
            build_gallery.py
           --offline

# 只检查生成页是否与源码一致
python3 scripts/
            build_gallery.py
           --check-offline
```

提交时记得带上生成的 HTML。想把 AI 插图风格库拷到另一台电脑上，只带一个文件也可以。下面的命令会把 AI 样图、风格说明和许可一起打包，生成的 HTML 可以单独打开，样图仍遵循展示样图许可。

```
python3 scripts/
            build_gallery.py
           --standalone ../
            xg-tech-diagrams-offline.html
```

### 怎么在本地预览三个图集？

比如你准备写一篇介绍缓存的文章，可以试着搜一下“缓存读取”。点顶部的 **AI 插图、SVG 技术图、 [draw.io](http://draw.io/) 图表** ，就能看到同一个问题的不同画法，不用反复输入关键词。

- 想借鉴构图，可以按技术关系筛选 SVG，点开后切到 320 像素，看看放在手机正文里能不能读清。
- 想自己拖动节点、调整连线，可以按图表类型挑一份 `.drawio` 文件。多页示例会展示第一页和目录，下载的源文件包含全部页面。
- 想换成自己的例子，点“复制调用”，把调用语句和原文一起发给装了对应 Skill 的 Coding Agent。收藏只保存在当前浏览器里。
![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/icJuV9QZRqg7EJmlagtmreYicoJJwaFTaAJsDVUs61G4v2WrFwwFB1MjFECR7f7dGf4aPUzS5C7QyvPiaUrh4iaHCEO02YjBQkv5kxsMw36rWfQ/640?wx_fmt=png&from=appmsg#imgIndex=16)

单独安装 Skill 时，仍可分别打开 AI 插图风格库和 SVG 图集，或直接编辑 [draw.io](http://draw.io/) 缓存读取示例。

在仓库根目录运行下面的命令，需要 ImageMagick 7 生成预览图。输出目录请用仓库外的新目录。

```
python3 scripts/
            build_gallery.py
           ../gallery-preview
python3 scripts/
            build_gallery.py
           --verify ../gallery-preview
python3 -m 
            http.server
           8000 --bind 127.0.0.1 --directory ../gallery-preview
```

在浏览器里打开 `127.0.0.1:8000` 就能预览。网站版的导航、搜索和布局在 [library.js](http://library.js/) 和 [library.css](http://library.css/) 里。SVG 从样图索引读取标题和分组， [draw.io](http://draw.io/) 的分类与调用语句在 [drawio.json](http://drawio.json/) 里。更多检查步骤见回归用例。

AI 编程实战与技术快报 · 目录