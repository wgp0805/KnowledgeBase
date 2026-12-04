---
title: "StickmanVideoDirector"
type: entity
tags: [项目, Skill, 视频生成, 代码做视频, 开源]
sources: [raw/01-articles/装上这个 Skill，你的 Agent 也能做出这样惊艳的视频.md]
last_updated: 2026-12-04
---

## 定义
Stickman Video Director（火柴人视频导演）是一个开源的**视频导演 Skill**（MIT，截至原文约 9650 Star，18 款画风）：给 Agent 装上后，从想法/长文/链接/脚本一键产出脚本、分镜、旁白字幕、音乐音效直到成片，并附封面图与标题简介。技术核心是"声音驱动画面"——先旁白后字幕对齐，再逐帧计算图层并用 FFmpeg 编码。

## 关键信息
- **18 款画风两引擎**：模型引擎 9 款（吉卜力/橡皮管/史前洞穴等，几十秒短视频，提示词或浏览器操作生成，低分辨率试片 + 末帧接续保动作连续）；代码引擎 9 款（极简线稿/复古电视/白板图解等，几分钟中长，生图工具画分层底图 + 代码绘制渲染）
- **技术管线**：`align_captions.py` + 本地 Whisper 对齐逐词时间戳按语义停顿切字幕 → B1-B4 写 `project.json`、B5-B9 走专用场景渲染 → Node.js `@napi-rs/canvas` 建画布按 30 帧/秒逐帧算图层 → FFmpeg 编码 → 打包 SRT/VTT 输出 MP4
- **两道质量关卡**：画面静止检查（扣字幕连续静止 ≤2.5s，B4 ≤3s）+ 20 秒样片 preview 审查后才 render
- **离线声音库**：774 音效转场 + 31 背景音乐 + 85 提示音，附授权记录与署名
- **依赖**：Node 20+、FFmpeg、FFprobe、canvas、sharp；Git 稀疏检出跳过视频大文件

## 关联连接
- [[代码做视频]] — 代码引擎路线的上位概念
- [[视频工程]] — 视频生产流水线概念
- [[AI视频生成]] — 视频生成所属概念域
- [[DeepSeekHarness]] — 可用来安装该 Skill 的 Agent
- [[沉默王二]] — 报道作者
- [[摘要-stickman-video-director]] — 来源
