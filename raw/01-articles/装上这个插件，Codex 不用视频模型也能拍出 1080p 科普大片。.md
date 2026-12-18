---
title: "装上这个插件，Codex 不用视频模型也能拍出 1080p 科普大片。"
source: "https://mp.weixin.qq.com/s/fSLB5yg_WBfiiu3jGZlQMw"
author:
  - "[[沉默王二]]"
published:
created: 2026-12-18
description:
tags:
  - "clippings"
---
沉默王二 王二AI *2026年12月18日 14:32*

你肯定刷到过 3Blue1Brown、Vox 或者 Kurzgesagt 这种 3D 科普视频，画面精细，信息密度高。Explainer Video 这个开源插件，在 GitHub 已经拿到 3294 个 Star，一口气内置了 132 款纯代码的视频模板。

![图片](https://mmbiz.qpic.cn/mmbiz_gif/T2zlmTOnicn87n4Bs5iagalBpI5Aknq30sWI36dJLibw7PDM1fg50Q85SbgVXxSwZVoMk5Lzw1nLriblxNPy8q5A2bAoYeouP0icF8mBafSGDLP8/640?wx_fmt=gif&from=appmsg#imgIndex=0)

把它装进 Codex 以后，你只要给个选题，选定横屏还是竖屏，Codex 就会先写旁白、排镜头，再用 [Three.js](http://three.js/) 和 Canvas 做出动画，配好字幕、背景音乐和音效，最后把 1080p 的 MP4 成片交到你手里，全程不用视频模型。

恭喜看到这里的你，已经成功击败 30% 的学习者。

**那聪明的你一定会问，装上它到底能做出哪些效果的视频？**

这 132 款模板分成了 8 个大类，其中 100 款对标海外的头部科普和动画频道，有 101 款用到了 [Three.js](http://three.js/) 或 WebGL。先看科普和工程拆解类。对标 3Blue1Brown 的模板，能跟着 Token 穿过三维矩阵，看清模型是怎么预测下一个 Token 的。对标 Vox 的模板，能从卫星地图一路推近到街道，再打上荧光笔批注。还有 Kurzgesagt 的矢量科普、Fern 的三维案件还原、芯片剖析等，常见的题材基本都包圆了。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_gif/T2zlmTOnicn9eia0bBCnpPRibpcd5via9g3023M1RAkSOBBiadibRJMomkVunRrlAicOWo1iadmHWvv95ib5X5ZQ8jibRJJInPVSA1HbkbBWlmOIGCq78/640?wx_fmt=gif&from=appmsg#imgIndex=1)

再看开发者的专属模板。除了那 100 款科普画风，仓库还专门打磨了 32 款产品发布、命令行演示和短视频模板。你可以让笔记本电脑在三维展台上打开屏幕，展示项目主页，也能把 GitHub 的提交记录做成三维的城市天际线，或者在磨砂质感的终端窗口里，一步步演示安装命令。

恭喜看到这里的你，已经成功击败 50% 的学习者了。

**那聪明的你肯定会继续问，这么好用的 Skill 怎么装进 Codex？**

安装很省事。最快的做法是在终端执行 `npx skills add doorlessai/explainer-video`，或者把 GitHub 仓库链接发给 Codex，让它帮你安装就行了。同一套仓库也兼容 Claude Code 和 Antigravity。

![图片](https://mmbiz.qpic.cn/mmbiz_png/T2zlmTOnicn9FRDm5fb8xUmBtPwDnzfk99Vn69u6SHkkWtOy2CDICaSweRVBQDfOcDpslXwBeOaw953ZSRuo25bMhTgWFZpsohVOibGT1wL04/640?wx_fmt=png&from=appmsg#imgIndex=2)

如果只想给开源项目拍一条宣传短片，把仓库名发给 Codex，它就会先读取项目简介、Star 数和安装命令，再做出一条带背景音乐的宣传短片。

不过要注意，电脑上需要先装好 [Node.js、Chrome、FFmpeg](http://node.xn--jschromeffmpeg-652mga/) 和 Python 3，以及 numpy、scipy、Pillow 和 edge-tts 这几个依赖包。另外，纯代码擅长做数据图表、三维拆解、地图航线和界面动效，不适合做真人实拍或者角色表演。

恭喜看到这里的你，成功击败 70% 的学习者了。

**聪明的你可能会继续问，纯代码做 3D 视频靠不靠谱？**

先说为什么不用视频模型。做科普最怕文字乱码、数字编造和图表变形，视频模型改一个字就得重新抽卡。从零手写 Remotion 或者 Manim，又得自己搭场景、调运镜。Explainer Video 把 132 款风格写成了导演规范和示例工程，再配上一套叫 ExplainerStage 的舞台框架。Codex 照着规范，把文字、图表和三维场景写成确定性的代码，效率就高了很多。

![图片](https://mmbiz.qpic.cn/mmbiz_gif/T2zlmTOnicniboQyqkBYEox8cV5zn1KiccEoAdf56v1hDteaz7ztACeVGIdMTkKibcl7Gf2Rh1TU9ickTVAxhPlnKnOoXtloTjzYBYfSOqBEbJ34/640?wx_fmt=gif&from=appmsg#imgIndex=3)

渲染的时候，脚本会先启动 Headless Chrome 打开场景页面，再按每秒 30 帧的节奏，循环调用框架里的 seekTo 接口，算完一帧就截一帧，最后通过管道送给 FFmpeg，编码成 [H.264](http://H.264) 格式的 MP4。因为画面是一帧一帧截出来的，就算里面跑着 [Three.js，普通电脑也能稳稳导出不掉帧的](http://three.xn--js,-928drou2pnmu67dl6ou5g717bbkddupa281xdjah07t/) 1080p 视频。

恭喜看到这里的你，成功击败 90% 的学习者了。

**最后聪明的你还会问，Codex 是怎么把画面和声音渲染成片的？**

核心逻辑很简单，就是用声音驱动画面。Codex 选好画风、写完旁白以后，会先运行配音脚本，默认调用免费的 edge-tts 生成中英文配音，同时记下每个词的时间戳，输出 SRT 字幕和 JSON 时间轴。拿到精确的时长以后，Codex 再按时长倒推，写出每一幕镜头，按横竖屏的安全区参数，把 16 比 9 和 9 比 16 两套排版一次写好，最后在动作切换的地方埋上音效标记。

代码写完之后，渲染前还要先做一遍自动化质检。脚本会在横屏和竖屏下各抽 8 个时间点，取出所有文字的坐标，先检查文字离画面边缘有没有小于 14 像素，再两两算出文字的重叠比例，只要重叠超过 32% 就判定不通过。同时，它还会计算画面像素的标准差和前后帧的变化，拦下纯黑的空帧和一动不动的画面。

![图片](https://mmbiz.qpic.cn/mmbiz_png/T2zlmTOnicnicHbDsobYWsSQrxficyhyDnarnYmuCO6QsTsI4u2E9E0L9GiaiaQPk1RpzWuxYDfMViaiaewqI8GH6BiayBOg675fH7J52mbCgVFBoWU/640?wx_fmt=png&from=appmsg#imgIndex=4)

画面过关之后，接着处理音频。和火柴人导演自带离线音效包不同，Explainer Video 用 Python 里的 NumPy 和 SciPy，直接用代码算出了 14 种音效，像翻纸的声音、荧光笔的划线声、敲键盘声、雷达声和转场的风声，都能精确到帧触发，还内置了 6 种氛围的背景音乐。

恭喜你升到王者段位了，成功击败 99% 的学习者。

最后简单总结一下。Explainer Video 是一个开源的插件，只用代码就能做科普视频。它自带 132 款画风，横竖屏都能自动质检，混音也是全自动的。把它装进 Codex，不用视频模型，就能复刻多种多样的科普视频。

![图片](https://mmbiz.qpic.cn/mmbiz_png/T2zlmTOnicnic82dblK8ca8g5eicwiasvTnofq77E1kMIzeJP3fiaRI2f1F6G0KUWZrBxVZ07IADI9KEJMmPucDWT0EexgRlPzLpj1tMMVFmoel0/640?wx_fmt=png&from=appmsg#imgIndex=5)

这个知识点你学会了吗？想解锁更多 Agent 硬核知识，点赞关注，我是二哥，咱们下期见！

AI编程进阶之路 · 目录

作者提示: 个人观点，仅供参考