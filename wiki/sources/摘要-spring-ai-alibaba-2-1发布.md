---
title: "摘要-spring-ai-alibaba-2-1发布"
type: source
tags: [来源, SpringAI, Java, Alibaba, 多智能体, Graph, 检查点]
sources: [raw/01-articles/2026-12-05 - 沉寂8个月之后，Spring AI Alibaba 2.1正式发布.md]
last_updated: 2026-12-08
---

## 核心摘要

苏三说技术 2026-12-05 文章，解读 **Spring AI Alibaba 2.1.0.1** 正式发布（2026-11-29，距 1.1.2.2 隔了 8 个半月）。本文讲的是 **Spring AI Alibaba**（基于 Spring AI 的多 Agent 编排框架，管"多个 Agent 怎么协同干活"），与库内 [[摘要-spring-ai-2-1-苏三解读]]、[[摘要-spring-ai-2-1发布]] 所讲的 **Spring AI 2.1**（管"怎么接模型"，侧重 Tool Call Confirmation/Responses API）是**互补而非替代**的两个项目。2.0 埋下 Session Memory（替代 ChatMemory）、DecisionModel、Message Parts 等种子，2.1 把力气花在**让 Graph 编排能扛住生产环境**：检查点瘦身三策略（`externalizeCheckpointKeys`/`checkpointDeltaKeys`/`untrackedCheckpointKeys`）、并行任务检查点（`taskCheckpoints(true)` 实现"成功任务不重复执行"）、`forkState` 任意检查点分叉、子图状态边界隔离，以及滚动升级的格式兼容与清晰回退路径。外功上增强百炼多模态（图像/视频/语音）与知识检索（Knowledge API、预计算向量直写直查）。

## 关键要点
- **定位区分**：Spring AI 管"怎么接模型"，Spring AI Alibaba 管"多个 Agent 怎么协同干活"，两者互补
- **检查点瘦身三策略**：① `externalizeCheckpointKeys("documents")` 大对象（文档/检索结果）扔外部 BlobStore，检查点只留引用、按需懒加载；② `checkpointDeltaKeys("messages")` 多轮对话只存增量（按 MessageId 更新/删除）；③ `untrackedCheckpointKeys("requestContext")` 不可序列化的运行时对象（连接句柄/请求上下文）不存
- **并行任务检查点**：`taskCheckpoints(true)` 记录每个并行任务的成功状态，恢复时成功任务复用结果不重跑、只重跑失败分支——分布式系统的"至少一次执行 + 成功任务不重复"
- **forkState**：从选定检查点创建新分支，原检查点不受影响，适合 what-if 场景
- **子图状态边界**：子图状态与外层图有明确隔离边界，防止同名变量覆盖
- **滚动升级**：兼容期内 2.1.0.1 继续写 2.1.0.0 可读的旧格式，所有实例升级后再显式切换 `checkpoint-v1`，提供清晰回退路径
- **百炼外功**：多模态（图像生成编辑、Wan 视频、Qwen 语音、CosyVoice 合成）、Knowledge API 知识检索与流式问答、AnalyticDB/OceanBase/OpenSearch/Tablestore/Tair 预计算向量直写直查
- **对停更传闻的回应**：本篇证实 Spring AI Alibaba 并未停更，8 个半月后交出 2.1，更新了 [[SpringAI_Alibaba]] 页的"养护模式"判断

## 关联连接
- [[SpringAI_Alibaba]] — 本篇主角
- [[摘要-spring-ai-2-1-苏三解读]] — 同一作者、同一 2.1 主题但讲 Spring AI（互补项目）
- [[摘要-spring-ai-2-1发布]] — 同上，锋哥版 Spring AI 2.1
- [[检查点机制]] — 检查点瘦身与并行任务检查点的上位概念
- [[苏三]] — 作者
- [[StateGraph]] — Graph 编排核心抽象
- [[Session]] — Session Memory 会话管理
- [[DecisionModel]] — 2.0 引入的带概率判断模型
- [[MessageParts]] — 2.0 引入的有序消息片段
