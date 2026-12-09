---
source_url: "https://mp.weixin.qq.com/s/JrVAbowgTyNgJO9g_fN91w"
title: "沉寂8个月之后，Spring AI Alibaba 2.1正式发布"
account: "苏三说技术"
published_at: "2026-12-05 09:52:42"
saved_at: "2026-12-05 10:57:18"
sync_id: "art_2af349411b1b46288706149509272aeb"
parse_status: "ok"
---

# 沉寂8个月之后，Spring AI Alibaba 2.1正式发布

**大家好，我是苏三，又跟大家见面了。**

最近缺项目经历想快速提升项目实战能力（包含多个AI项目），或者最近找工作，或者想学习AI的小伙伴，可以看看下面👇🏻的这个链接（或许真的能够帮到你）:

[推荐几个牛逼的Agent项目](https://mp.weixin.qq.com/s?__biz=MzkzNzg4MzI2MQ==&mid=2247537541&idx=1&sn=e5f70059694a0118eb35408101ba0408&scene=21#wechat_redirect)

[推荐一个牛逼的RAG+KAG双引擎系统](https://mp.weixin.qq.com/s?__biz=MzkzNzg4MzI2MQ==&mid=2247535459&idx=1&sn=46cb5e406ec8dc7e6c61edab95ed321d&scene=21#wechat_redirect)

## 前言

今天不聊虚的，聊一个我盯了很久的东西。

**2026年11月29日**，Spring AI Alibaba 2.1.0.1 正式发布。

![图片](assets/2026-12-05%20-%20%E6%B2%89%E5%AF%828%E4%B8%AA%E6%9C%88%E4%B9%8B%E5%90%8E%EF%BC%8CSpring%20AI%20Alibaba%202.1%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83/b82f861e8bea1cdac735b8fd4997d099_MD5.png)

终于在3天前，2.0.3.0也正式发布了。

上一版有记录的正式发布，是 **2026年3月10日的 1.1.2.2**。

从 1.x 线到 2.x 线，中间隔了整整**8个半月**。

这期间 Java AI 圈子里 LangChain4j 在追，Spring 官方 AI 在迭代，但 Spring AI Alibaba 这边一直静悄悄的。

做我们这行的都懂，一个开源项目突然安静下来，要么是凉了，要么是在憋大招。

今天这篇文章，这篇文章就专门跟大家一起来聊聊Spring AI Alibaba 2.1，希望对你会有所帮助。

**最近建了一些AI技术交流群，加我微信：li_su223，备注：AI，即可进群交流和学习，获取最新AI资讯。**

## 一、先聊 2.0 到底带来了什么

很多小伙伴可能没注意到，2.0 其实是一次**静悄悄的重构**。

它没有大张旗鼓地宣传，但几个关键能力的加入，直接决定了 2.1 能玩出什么花样。

### 1.1 Session Memory：ChatMemory 的替代者

2.0 引入了 **Session Memory**，官方直接给 Spring AI 的  `ChatMemory`  标记了废弃。

为什么？

因为  `ChatMemory`  的设计太“薄”了。

它就是一个消息列表，你往里塞，它往外吐。

但生产级的对话需要什么？

需要**按轮压缩**，需要 **conversation_search 召回**，需要 **JDBC 持久化**。

Session Memory 记录的是“追加式会话事件”，而不是简单的消息堆砌。

这意味着你可以对会话做更细粒度的操作：压缩某一轮、检索历史片段、按时间线回溯。

有些小伙伴在工作中可能已经踩过坑：用  `ChatMemory`  存了几百轮对话，内存直接撑爆。Session Memory 的按轮压缩机制，就是冲着这个场景来的。

### 1.2 DecisionModel：让 Graph 能做“有类型”的判断

以前在 Graph 里做分类或者路由，你得自己写 prompt，让模型返回一个字符串，然后自己解析、自己判断。

2.0 引入了  `DecisionModel` ，提供**有类型的选择、判断和评分**。

什么意思？

你定义一个  `ChoiceQuestion` ，模型返回的结果直接就是选项值，而不是让你去  `if ("通过".equals(result))`  这样裸写字符串比较。

Graph 的分类节点可以直接使用它，RAG 也可以用它做基于决策的文档过滤和重排。

**类型安全，在 Java 世界里永远比裸字符串值钱。**

### 1.3 Message Parts：多模态消息的有序载体

这个能力 2.0 就埋下了伏笔，2.1 才真正用起来。

Message Parts 携带**有序的**文本、媒体、推理过程、工具调用与结果。

Graph 的流式聚合、检查点和 Studio 都保持这些内容的顺序和完整性。

为什么“有序”很重要？

因为推理模型返回的内容结构是：推理过程 → 工具调用 → 工具结果 → 最终回答。如果序列化的时候把这些拍平成一个字符串，恢复之后就再也还原不回去了。Message Parts 保住了这个结构，旧 checkpoint 也仍然可读。

### 1.4 工具审批与调用预算

2.0 的 ReactAgent 支持**按工具声明的审批**。一个批次可以混合批准、修改参数与拒绝。

默认限制是：**单个工具每轮最多 40 次调用，所有工具合计 150 次**。

这个数字不是拍脑袋定的。做过 Agent 的人都知道，模型有时候会陷入“反复调同一个工具”的死循环。没有预算限制，你的 token 账单会在半夜给你惊喜。

### 1.5 Modern MCP 与 Nacos 网关

MCP Java SDK 升级到了 2.2.0，支持**同步、异步**两种模式。

Nacos 注册、发现、路由和网关让 Modern MCP、Streamable HTTP、SSE 三种服务可以并存。Graph 的 MCP 节点按目标服务**自动选择协议**。

你不用再手动配“这个服务用 SSE，那个用 Streamable HTTP”，节点自己会判断。

## 二、2.1 检查点不再失控

好，铺垫完了。现在进入正题。

有些小伙伴在工作中可能已经用上了 Graph 来做审批流、长对话、RAG 问答。你搭了一个流程：用户提交 → AI 预审 → 人工复核 → 归档。

本地跑，丝滑。

上了生产，跑了三个月，开始出事了。

**检查点越来越大，恢复越来越慢。**

一开始恢复一个流程 200ms。三个月后变成 10 秒。你打开数据库一看， `checkpoint`  表里单条记录膨胀到了几十兆。

为什么？

因为检查点机制的本质是：**每个关键节点，把整个运行时状态序列化存一遍**。你的流程里如果带了文档提取文本、检索结果、几十轮对话历史，每一次保存都是全量重写。

我见过一个合同审核流程：每个检查点塞了整份 PDF 的提取文本，3MB。流程 8 个节点，一个流程跑完 24MB 检查点数据。数据库连接池直接写爆。

2.1.0.1 给出的解法，**比我预想的要细**。

### 2.1 三种瘦身策略，按键开启

官方提供了三个配置，默认全部关闭，你按需开启。

**第一个： `externalizeCheckpointKeys("documents")` **

```
var config = CompileConfig.builder()
    .saverConfig(SaverConfig.builder().register(saver).build())
    .checkpointBlobStore(blobs)
    .externalizeCheckpointKeys("documents")
    .build();
```

翻译成人话： `documents`  这个键的数据，**不塞在检查点里**。扔到外部的 BlobStore 去，检查点里只留一个引用。恢复的时候，如果后续节点需要读  `documents` ，再去 BlobStore 按需拉取。如果不需要读，那 3MB 的 PDF 文本就安安静静躺在外面。

**这就是懒加载思想在检查点场景的落地。**

**第二个： `checkpointDeltaKeys("messages")` **

多轮对话的  `messages`  键，每次只追加一条新消息。但检查点如果全量保存整个列表，浪费极大。

 `checkpointDeltaKeys`  的作用是：**只保存增量**。按消息 ID 做更新和删除时使用  `MessageIdStrategy` 。检查点里只记“相比上一次多了哪条消息”，而不是把整个历史重写。

**第三个： `untrackedCheckpointKeys("requestContext")` **

有些状态键，比如数据库连接句柄、HTTP 请求上下文，**根本不应该被序列化**。你序列化一个  `HttpServletRequest`  进去，恢复时反序列化出一堆代理对象，根本没法用。

 `untrackedCheckpointKeys`  告诉引擎：这个键留在运行时内存里，**别碰它，别存它**。恢复时如果需要，从输入重新构建。

**三个配置，三种策略：**

| 配置项 | 解决的问题 | 适用场景 |
| --- | --- | --- |
|  `externalizeCheckpointKeys`  | 大对象占空间 | 文档、检索结果、附件 |
|  `checkpointDeltaKeys`  | 列表全量重写 | 消息历史、操作日志 |
|  `untrackedCheckpointKeys`  | 不可序列化的运行时对象 | 连接、上下文、句柄 |

### 2.2 底层到底发生了什么

光看配置不够，我们往下挖一层。

**保存的时候：**

![Mermaid 流程图：节点执行完毕](assets/2026-12-05%20-%20%E6%B2%89%E5%AF%828%E4%B8%AA%E6%9C%88%E4%B9%8B%E5%90%8E%EF%BC%8CSpring%20AI%20Alibaba%202.1%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83/14dc07abb92e0bfea5c7a676bbb4da3b_MD5.png)

**恢复的时候，关键变化在这里：**

![Mermaid 时序图：应用](assets/2026-12-05%20-%20%E6%B2%89%E5%AF%828%E4%B8%AA%E6%9C%88%E4%B9%8B%E5%90%8E%EF%BC%8CSpring%20AI%20Alibaba%202.1%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83/05d344e3a68ab99a85cd53743c1c223d_MD5.png)

**核心洞察：检查点加载和正文加载是解耦的。**

元数据（节点位置、执行状态、引用列表）始终很小，加载极快。只有在某个节点**显式访问** `documents`  时，才触发 BlobStore 读取。

如果你的恢复路径上，前几个节点不需要那个 3MB 的 PDF 文本，它就永远不会被加载。**恢复速度从“加载整个状态”变成了“加载骨架 + 按需加载血肉”。**

## 三、并行任务检查点：这个才是真功夫

上面说的还是“存什么、怎么存”的优化。真正体现 2.1 底层功力的，是**并行任务场景下的恢复语义**。

先看一段官方示例的精简版：

```
var definition = new StateGraph(() -> Map.of("results", new AppendStrategy()))
    .addNode("dispatch", node_async((state, config) -> {
        List<?> items = state.value("items", List.class).orElseThrow();
        var sends = items.stream()
            .map(item -> new Send("worker", Map.of("item", item)))
            .toList();
        return MultiCommand.dispatch(sends, Map.of());
    }), Map.of("worker", "worker"))
    .addNode("worker", (state, config) -> {
        var item = state.value("item", String.class).orElseThrow();
        if ("left".equals(item)) {
            // 正常处理
        } else {
            throw new WorkerUnavailableException();
        }
        return CompletableFuture.completedFuture(Map.of("results", List.of(item)));
    })
    .addEdge(START, "dispatch")
    .addEdge("worker", END);
```

 `items`  是  `["left", "right"]` 。 `dispatch`  把两个任务并行派发给两个  `worker` 。 `left`  成功了， `right`  抛异常了。

**没有并行任务检查点之前：** 整个流程失败，从上一个检查点恢复， `dispatch`  重新执行， `left`  和  `right` **全部重跑**。 `left`  明明已经成功了，还得再算一遍。如果  `left`  里有外部 API 调用，你还得自己保证幂等。

**启用  `taskCheckpoints(true)`  之后：**

引擎记录**每一个并行任务的成功状态**。恢复时：

-  `left`  已经成功 → 直接复用保存的结果，不重跑
-  `right`  失败了 → 只重跑  `right`

官方示例的预期输出写得很清楚：

```
Results: [left, right]
Dispatches: 1
Calls: left=1, right=2
```

 `dispatch`  只执行了 1 次（恢复时没有重新派发）， `left`  只被调用了 1 次（成功那次）， `right`  被调用了 2 次（失败 + 恢复后重试）。

**这个语义在分布式系统里叫什么？**

**至少一次执行 + 成功任务不重复。**

做过微服务的小伙伴对这个味道应该很熟悉。它把并行分支当作独立的工作单元来管理，每个分支有自己的完成状态，恢复时按分支粒度做决策。

### 3.1 forkState：从任意检查点分叉

还有一个能力值得单独说：** `forkState` **。

从选定的检查点创建一个新分支，**原检查点不受影响**。

这个能力在“what-if”场景下极其有用。比如你想试试“如果当时审批走了另一条路径会怎样”，不用重新跑整个流程，从某个检查点 fork 出去就行。原路径的进度和状态纹丝不动。

### 3.2 子图状态边界

嵌套工作流的时候，子图里改了一个同名变量，把外层状态覆盖了。这种 bug 排查起来有多痛苦，做过的人都知道。

2.1 加了**子图状态边界**：子图的状态和外层图有明确的隔离边界。子图内部再怎么折腾，边界之外的东西它碰不到。

## 四、滚动升级

Release Notes 里有一句话，我读了好几遍：

> Existing 2.1.0.0 checkpoint stores keep writing the previous format during a rolling upgrade.

翻译：**已有的 2.1.0.0 检查点存储，在滚动升级期间继续以旧格式写入。**

官方文档写得更具体：兼容期里，2.1.0.1 继续写 2.1.0.0 可读的旧格式（裸 state）。显式切换后，新写入才使用托管格式  `checkpoint-v1` 。

这意味着什么？

多实例生产集群里，你可以**先升级一部分实例**。新实例能读旧格式的检查点，也继续写旧格式。等所有实例都升级完了，再通过配置切换成新的格式。

**这不是技术炫技，这是对生产环境的尊重。**

做过灰度发布的人都懂，最怕的就是“新版本上线，旧数据读不了，回滚又写不回去”。

Spring AI Alibaba 在检查点格式演进上，把兼容性路径设计得很清楚：**先让所有人能读新能写旧，再统一切换。**

官方甚至给了回退方案：如果还没调用切换方法，直接回退到 2.1.0.0 即可，兼容期内保存的进度仍可读取。

对于正在跑生产环境的小伙伴，这个细节比任何新功能都值钱。

## 五、百炼多模态与知识检索：2.1 的“外功”

内功补完了，外功也没落下。

2.1.0.1 在百炼集成上做了一波集中增强：

**多模态**：图像生成与编辑、Wan 视频、Qwen 语音识别与合成、CosyVoice 合成。

**知识库**：使用业务空间的 Knowledge API，支持知识检索、文件导入和流式问答。你可以把百炼知识库作为  `DocumentRetriever`  接入自己的 RAG 流程。

**预计算向量**：AnalyticDB、OceanBase、阿里云 OpenSearch、Tablestore 和 Tair 都支持直接写入预计算向量，并用同维度向量检索。如果你的嵌入向量是离线批处理生成的，不用再经过  `EmbeddingModel`  推理，直接写、直接查。

还有一个细节： `KnowledgeRetrievalNode`  现在可以直接接收 Spring AI 的  `DocumentRetriever` 。**同一个检索器，可以同时喂给 Graph 的固定检索和 Agent 的按需检索。** 不用写两套适配代码。

## 六、给正在选型的小伙伴一个参考

有些小伙伴可能会问：那我到底该不该升？

我的判断很简单：

**如果你只用 Spring AI Alibaba 做简单的模型调用（ChatClient 调通义千问），不涉及 Graph 和检查点**，这次升级的紧迫性不高。

但如果你在跟进 Spring 生态的版本节奏（Spring Boot 4.2.0 + Spring AI 2.1.0），顺带升了也没问题。

**如果你在用 Graph 做审批流、多轮对话、RAG 或者任何带状态的长流程，而且已经感受到了检查点膨胀的痛**，那 2.1.0.1 值得你专门排期做升级验证。

 `externalizeCheckpointKeys`  和  `taskCheckpoints`  这两个能力，能直接解决你数据库写入压力和恢复延迟的问题。

**如果你还在观望 Spring AI Alibaba 和 Spring AI 的关系**，一句话：Spring AI 管“怎么接模型”，Spring AI Alibaba 管“多个 Agent 怎么协同干活”。

两者是互补，不是替代。

## 总结

从 2026 年 3 月到 11 月，8 个半月的沉寂之后，Spring AI Alibaba 在 **11 月 29 日** 交出的这份答卷，**不是堆功能，是补内功**。

2.0 埋下了 Session Memory、DecisionModel、Message Parts 这几颗种子，让 Graph 有了**做复杂 Agent 编排的底子**。

2.1 则把力气花在了**让这套底子能扛住生产环境**上。

检查点瘦身的三种策略，解决的是存储和恢复瓶颈。

并行任务的成功状态复用，把分布式系统里“成功任务不重复执行”的语义带进了 AI 工作流。

滚动升级的格式兼容和清晰回退路径，体现的是对灰度节奏的敬畏。

forkState 和子图状态边界，让 Graph 从“能跑”往“能管复杂场景”走了一大步。

如果你觉得这篇文章对你有帮助，点个**在看**，转发给正在踩检查点坑的同事。

我们下期见。

最近缺项目经历想快速提升项目实战能力（包含多个AI项目），或者最近找工作，或者想学习AI的小伙伴，可以看看下面👇🏻的这个链接（或许真的能够帮到你）:

[推荐几个牛逼的Agent项目](https://mp.weixin.qq.com/s?__biz=MzkzNzg4MzI2MQ==&mid=2247537541&idx=1&sn=e5f70059694a0118eb35408101ba0408&scene=21#wechat_redirect)

[推荐一个牛逼的RAG+KAG双引擎系统](https://mp.weixin.qq.com/s?__biz=MzkzNzg4MzI2MQ==&mid=2247535459&idx=1&sn=46cb5e406ec8dc7e6c61edab95ed321d&scene=21#wechat_redirect)

---
原文链接：https://mp.weixin.qq.com/s/JrVAbowgTyNgJO9g_fN91w
