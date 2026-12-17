---
source_url: "https://mp.weixin.qq.com/s/gBVgjnlEGI9guw87SnV36w"
title: "Spring Boot + Netty 构建高并发即时通讯服务"
account: "小哈学Java"
published_at: "2026-12-09 21:29:58"
saved_at: "2026-12-10 07:43:23"
sync_id: "art_823acb10689341069c9940f71538e416"
parse_status: "ok"
---

# Spring Boot + Netty 构建高并发即时通讯服务

将 **小哈学Java**** **设为“**星标****⭐**”

第一时间收到文章更新

![](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/fff94c7011083e32e5fdf2a8763854c6_MD5.png)

来源：https://juejin.cn/post/7491864432747479094

**在线 Java 面试刷题（已更新362题，25个分类，图文并茂）**：https://www.quanxiaoha.com/java-interview

**目录**

- 引子
- 前置科普
- IO 模型的基础概念
- Java 中的三种 IO 模型

- 初识 Netty
- 实时通讯技术方案选型
- 代码实现

- 小结

## 引子

**Netty** 作为异步事件驱动的网络框架，凭借出色的性能和设计，已成为高并发通信领域的标杆。它不仅简化了 **Java NIO** 编程的复杂性，还能轻松支持数万并发连接，被 **Dubbo**、**Elasticsearch** 等众多知名项目采用。本文将探索如何结合 **Spring Boot 3** 与 **Netty**，打造高性能即时通讯系统。

## 前置科普

在深入 **Netty** 之前，让我们先系统地了解 **IO** 模型的基础知识。已熟悉这些概念的读者可直接跳至下一章节。

### IO 模型的基础概念

##### 阻塞与非阻塞

线程访问资源，该资源是否准备就绪的一种处理方式：

- 阻塞 ：线程请求资源时，如果资源未就绪，线程会一直等待，期间无法执行其他任务
- 非阻塞 ：线程请求资源时，无论资源是否就绪，都会立即返回，线程可以继续执行其他任务

##### 同步与异步

同步和异步是指访问数据的一种机制：

- 同步 ：线程主动等待资源就绪并主动获取结果
- 异步 ：线程不主动等待，通过回调或通知机制在资源就绪时获得结果

##### 小结一下：

- 阻塞/非阻塞 ：是关于你在等待结果时能不能去做别的事
- 同步/异步 ：是关于谁负责"盯着"任务完成 - 是你自己不断去查看，还是由别人通知你

### Java 中的三种 IO 模型

##### BIO (Blocking I/O)

传统的同步阻塞 **IO** 模型，特点如下：

- 工作流程 ：线程发起 IO 请求 → 线程阻塞等待 → IO 操作完成 → 线程继续执行
- 资源消耗 ：每个连接需要独立的线程处理，当并发连接数增加时，系统需要创建大量线程
- 适用场景 ：连接数较少、请求处理时间短的简单应用
- 优缺点 ：实现简单直观，但在高并发场景下性能严重下降

![1.png](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/5db9a074c29b25d11a0c67a972f8ea76_MD5.jpg)

BIO 模型示意图

##### NIO (Non-blocking I/O)

JDK 1.4 引入的同步非阻塞 **IO** 模型：

- 工作流程 ： Selector （选择器）监控多个 Channel （通道） → 有事件发生时处理对应 Channel （通道） → 处理完成后继续监控
- 资源效率 ：单个线程可以管理多个连接，显著提高了系统的并发处理能力
- 适用场景 ：高并发、低延迟的网络应用，如聊天服务器、游戏服务器

![2.png](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/127da7b5f682bcf6261756683febed2e_MD5.jpg)

NIO 模型示意图

##### AIO (Asynchronous I/O)

JDK 7 引入的异步非阻塞 **IO** 模型：

- 工作流程 ：应用程序发起 IO 请求 → 继续执行其他任务 → IO 完成后回调通知
- 特点 ：完全由操作系统通知机制驱动，应用无需主动轮询，真正实现了异步通信
- 局限性 ：虽然 API 设计先进，但在 Linux 系统上实际表现不如预期，底层仍依赖多路复用
- 适用场景 ：需要极高吞吐量的应用，特别是在 Windows 平台

![3.png](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/3a7ea0cd05a0c0916688b16c4ebc4bdb_MD5.jpg)

AIO 模型示意图

##### 小结一下：

**BIO (阻塞 I/O)**：好比你去餐厅点餐，点完后只能坐在位置上干等，不能做其他事情，直到服务员把饭菜端上来。每个客人都需要一个专属服务员全程等候。

**NIO (非阻塞 I/O)**：好比你去餐厅点餐，拿了一个取餐号，然后可以去逛逛、玩手机。但你需要时不时自己去看电子屏幕，检查自己的号码是否显示。一个服务员可以同时应对多个客人的点餐需求。

**AIO (异步 I/O)**：好比你去餐厅点餐，点完后给服务员留下手机号，然后你可以随意活动。餐做好后，服务员会主动打电话通知你来取餐。你完全不需要操心查看进度。

## 初识 Netty

**Netty** 是一个高性能的异步事件驱动网络框架，为开发客户端/服务端应用提供了简洁而强大的 API。它成功解决了原生 **NIO** 编程中的诸多痛点：API 复杂难用、网络异常处理困难以及 **JDK** 内置的 **NIO** Bug。

**Netty** 在 **NIO** 的基础上进行了优化封装，既保留了 **NIO** 的高并发特性，又提供了更友好的开发体验。它通过零拷贝技术提升传输效率，同时支持多种协议，具备强大的功能定制能力。

**Ps：** 零拷贝技术让数据传输更高效，通过减少内存间的数据复制次数实现。普通 **IO** 读写文件需要在内核空间和用户空间之间多次复制数据，而零拷贝允许数据直接从磁盘传输到网络，跳过中间环节，大幅提升性能，特别适合大文件传输场景。

#### 线程模型

**Netty** 提供了三种核心线程模型，可根据应用需求灵活选择：

##### 单线程模型

所有的 **IO** 操作(连接建立、数据读写、业务处理)均由同一个 **NIO** 线程完成。结构简单，适用于连接数少、业务逻辑轻量的场景。

![4.png](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/f3fa2aa7af9a326227949cbd895acb14_MD5.jpg)

Netty 单线程模型

##### 多线程模型

由一组 **NIO** 线程共同处理所有 **IO** 操作，提高系统吞吐量。每个连接可能被不同线程处理，但同一时刻只会被一个线程处理，避免了多线程竞争。

![5.png](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/38c40b02e9c106b1bffaf6a6646e8e3c_MD5.jpg)

Netty 多线程模型

##### 主从线程模型

将职责分离 - Boss 线程池专门负责接受连接请求，Worker 线程池负责处理 IO 和业务逻辑。这种模型在高并发场景下表现最佳。

![6.png](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/c82e253a95f83148bc150c71715b8af3_MD5.jpg)

Netty 主从线程模型Netty 的一大亮点是它的"管道处理"机制，这就像一条流水线：

想象一下，每个网络连接（Channel）就像一个独立的生产线，数据包从一端进入，经过多个"工序"（Handler）处理后从另一端输出。这些"工序"可以是数据解码、安全检查、业务逻辑等不同步骤。每个"工序"只负责自己的专长工作，不需要关心整体流程。

这样设计的好处很直观 - 就像现代工厂的流水线一样，每个岗位只专注做好一件事，整体效率更高，而且可以轻松调整或替换某个环节而不影响整体运作。对开发者来说，这意味着代码结构清晰、容易维护，还能重复利用这些"工序模块"来搭建不同的应用。

#### 生命周期

**Netty** 组件的生命周期管理是其框架设计的重要部分，理解这些生命周期有助于我们在编码时能够更好地控制应用程序的行为。

##### Channel 的生命周期

**Channel** 在 **Netty** 中代表一个网络连接，它的生命周期包括以下几个主要状态：

- **注册(Registered)**：Channel 被注册到 EventLoop 上
- **激活(Active)**：Channel 连接建立并就绪
- **非激活(Inactive)**：Channel 连接断开
- **注销(Unregistered)**：Channel 从 EventLoop 中注销

这些状态变化会触发 ChannelHandler 中的相应生命周期方法，如 channelRegistered()、channelActive() 等。

##### Handler 的生命周期

**Handler** 是数据处理的核心组件，它们也有清晰的生命周期：

- 添加 ：handlerAdded() 在 Handler 被添加到 ChannelPipeline 时调用
- 移除 ：handlerRemoved() 在 Handler 从 ChannelPipeline 移除时调用
- 异常 ：exceptionCaught() 在处理过程中发生异常时调用

##### 服务器启动流程

- 创建服务器引导类 ：使用 ServerBootstrap 配置服务器参数
- 设置线程模型 ：指定 Boss 线程组和 Worker 线程组
- 配置 Channel ：选择 NioServerSocketChannel 等实现
- 添加处理器 ：配置 ChannelInitializer 来设置每个新连接的处理链
- 绑定端口 ：调用 bind() 方法启动服务器并监听端口

我们可以把这个过程想象成组装和使用一台机器：首先准备好零件（创建组件），然后按照说明书组装（配置连接），接通电源（启动服务），机器开始工作（处理数据），最后关闭电源拆解维护（关闭资源）。整个过程有条不紊，每个组件都知道自己什么时候该做什么事情。

### 实时通讯技术方案选型

在构建需要实时数据交互的应用时，有三种主流技术方案：

#### Ajax 轮训

**原理**：客户端定时向服务器发送请求，检查是否有新数据。

**优势**：实现简单，兼容性极佳，几乎所有浏览器都支持，服务器逻辑直观。

**劣势**：产生大量无效请求浪费资源，实时性受轮询间隔限制，延迟明显，高并发时可能造成服务器压力。

#### Long pull（长轮询） 原理 ：客户端发送请求后，服务器保持连接不立即响应，直到有新数据或超时才返回，客户端收到后立即发起新请求。

**优势**：减少无效请求，实时性较轮询有所提升，兼容性良好。

**劣势**：服务器需维持大量连接，高并发场景资源消耗大，仍有一定延迟。

#### WebSocket

**原理**：建立单一 TCP 连接后提供持久双向通信通道，双方可随时发送数据。

**优势**：真正的实时双向通信，延迟低，协议开销小，适合频繁数据交换，资源消耗相对较低。

**劣势**：实现复杂度较高，部分老旧浏览器不支持，某些网络环境可能受限。

在我们要构建的即时通讯服务中，**WebSocket** 无疑是最佳选择，它能最好地满足我们对实时性的要求。值得一提的是，**Netty** 提供了对 **WebSocket** 的原生支持和优化实现，这让我们能够轻松构建可扩展且高效的实时通讯系统，省去了处理底层通信细节的繁琐工作，更专注于业务逻辑的实现。

### 代码实现

本节将围绕前后端关键实现展开，给大家展示如何基于 **Netty** 开发即时通讯服务。

#### 前端

本文侧重于后端服务的构建，因此前端只展示核心通信代码。以下代码实现了与 **Netty** 服务器建立 **WebSocket** 连接、消息收发及状态管理的关键功能，为后续后端实现提供了交互基础。

```
// 1. WebSocket连接全局配置
globalData: {
    // WebSocket服务器连接地址
    chatServerUrl: "ws://127.0.0.1:875/ws",

    // 全局WebSocket连接对象
    CHAT: null,

    // 标记WebSocket连接状态
    chatSocketOpen: false,
},

// 2. 应用启动时初始化WebSocket连接
onLaunch: function() {
    // 程序启动时连接聊天服务器
    this.doConnect(false);
},

// 3. 核心方法：建立WebSocket连接
doConnect(isFirst) {
    // 重连时显示提示
    if (isFirst) {
        uni.showToast({
            icon: "loading",
            title: "断线重连中...",
            duration: 2000
        });
    }

    var me = this;
    // 仅当用户已登录时才连接WebSocket
    if (me.getUserInfoSession() != null && me.getUserInfoSession() != "" && me.getUserInfoSession() != undefined) {
        // 创建WebSocket连接
        me.globalData.CHAT = uni.connectSocket({
            url: me.globalData.chatServerUrl,
            complete: ()=> {}
        });

        // 4. 连接成功事件处理
        me.globalData.CHAT.onOpen(function(){
            // 更新连接状态标记
            me.globalData.chatSocketOpen = true;
            console.log("ws连接已打开，socketOpen = " + me.globalData.chatSocketOpen);

            // 构建初始化消息(消息类型0表示连接初始化)
            var chatMsg = {
                senderId: me.getUserInfoSession().id,
                msgType: 0
            }
            var dataContent = {
                chatMsg: chatMsg
            }
            var msgPending = JSON.stringify(dataContent);

            // 发送初始化消息，通知服务器用户身份
            me.globalData.CHAT.send({
                data: msgPending
            });
        });

        // 5. 连接关闭事件处理
        me.globalData.CHAT.onClose(function(){
            me.globalData.chatSocketOpen = false;
            console.log("ws连接已关闭，socketOpen = " + me.globalData.chatSocketOpen);
        });

        // 6. 接收消息事件处理
        me.globalData.CHAT.onMessage(function(res){
            console.log('App.vue 收到服务器内容：' + res.data);

            // 处理接收到的消息
            me.dealReceiveLastestMsg(JSON.parse(res.data));
        });

        // 7. 连接错误事件处理
        me.globalData.CHAT.onError(function(){
            me.globalData.chatSocketOpen = false;
            console.log('WebSocket连接打开失败，请检查！');
        });
    }
},

// 8. 发送WebSocket消息的通用方法
sendSocketMessage(msg) {
    // 检查连接状态，只有在连接开启时才发送
    if (this.globalData.chatSocketOpen) {
        uni.sendSocketMessage({
            data: msg
        });
    } else {
        uni.showToast({
            icon: "none",
            title: "您已断开聊天服务器的连接"
        })
    }
},

// 9. 处理接收到的消息
dealReceiveLastestMsg(msgJSON) {
    console.log(msgJSON);
    var chatMsg = msgJSON.chatMsg;
    var chatTime = msgJSON.chatTime;
    var senderId = chatMsg.senderId;

    var receiverType = chatMsg.receiverType;
    console.log('chatMsg.receiverType = ' + receiverType);

    var me = this;
    // 获取发送者的用户信息
    var userId = me.getUserInfoSession().id;
    var userToken = me.getUserSessionToken();
    var serverUrl = me.globalData.serverUrl;
    // 请求发送者详细信息
    uni.request({
        method: "POST",
        header: {
            headerUserId: userId,
            headerUserToken: userToken
        },
        url: serverUrl + "/userinfo/get?userId=" + senderId,
        success(result) {
            if (result.data.status == 200) {
                var currentSourceUserInfo = result.data.data;
                me.currentSourceUserInfo = currentSourceUserInfo;

                // 根据消息类型设置显示内容
                var msgShow = chatMsg.msg;
                if (chatMsg.msgType == 2) {
                    msgShow = "[图片]"
                } else if (chatMsg.msgType == 4) {
                    msgShow = "[视频]"
                } else if (chatMsg.msgType == 3) {
                    msgShow = "[语音]"
                }
                // 保存最新消息到本地存储
                me.saveLastestMsgToLocal(senderId, currentSourceUserInfo, msgShow, chatTime, msgJSON);
            }
        }
    })
},

// 10. 将最新消息保存到本地存储
saveLastestMsgToLocal(sourceUserId, sourceUser, msgContent, chatTime, msgJSON) {
    // 构造最新消息对象
    var lastMsg = {
        sourceUserId: sourceUserId,     // 源头用户，聊天对象
        name: sourceUser.nickname,
        face: sourceUser.face,
        msgContent: msgContent,
        chatTime: chatTime,
        unReadCounts: 0,
        communicationType: 1,   // 1:单聊，2:群聊
    }

    // 获取本地存储的聊天列表
    var lastestUserChatList = uni.getStorageSync("lastestUserChatList");
    if (lastestUserChatList == null || lastestUserChatList == undefined || lastestUserChatList == "") {
        lastestUserChatList = [];
    }

    // 更新或新增消息记录
    var dealMsg = false;
    for (var i = 0; i < lastestUserChatList.length; i++) {
        var tmp = lastestUserChatList[i];
        if (tmp.sourceUserId == lastMsg.sourceUserId) {
            // 已存在聊天记录，更新最新消息
            lastestUserChatList.splice(i, 1, lastMsg);
            dealMsg = true;
            break;
        }
    }
    if (!dealMsg) {
        // 新的聊天对象，添加到列表开头
        lastestUserChatList.unshift(lastMsg);
    }
    // 保存更新后的聊天列表
    uni.setStorageSync("lastestUserChatList", lastestUserChatList);

    // 通知UI更新
    uni.$emit('reRenderReceiveMsgInMsgVue', "domeafavor");
    uni.$emit('receiveMsgInMsgListVue', msgJSON);
},

// 11. 关闭WebSocket连接
closeWSConnect() {
    this.globalData.CHAT.close();
}
```

#### 后端

万事要开头，始于导入依赖。（Ps：这里大家在实操的时候去 Maven 仓库找最新版本，不一定非要和我的版本一样）

```
<dependency>
    <groupId>io.netty</groupId>
    <artifactId>netty-all</artifactId>
    <version>4.2.0.Final</version>
</dependency>
```

1. 首先创建服务器启动类，这是整个 Netty 服务器的入口点，负责配置和启动 WebSocket 服务器。

```
import com.pitayafruits.netty.websocket.WSServerInitializer;
import io.netty.bootstrap.ServerBootstrap;
import io.netty.channel.ChannelFuture;
import io.netty.channel.EventLoopGroup;
import io.netty.channel.nio.NioEventLoopGroup;
import io.netty.channel.socket.nio.NioServerSocketChannel;

/**
 * netty 服务启动类
 */
public class ChatServer {

    public static void main(String[] args) throws InterruptedException {
        // 定义主从线程池
        // 主线程池接受客户端连接，不做任何处理
        EventLoopGroup bossGroup = new NioEventLoopGroup();
        // 从线程池处理主线程池交过来的任务
        EventLoopGroup workerGroup = new NioEventLoopGroup();
        try {
            // 构建netty服务器
            ServerBootstrap server = new ServerBootstrap();
            server.group(bossGroup, workerGroup)   // 主从线程池组放入启动类
                    .channel(NioServerSocketChannel.class) // 设置NIO的双向通道
                    .childHandler(new WSServerInitializer()); // 设置处理器，用于处理workerGroup接受的任务
            // 绑定端口号，启动服务器，启动方式为同步
            ChannelFuture channelFuture = server.bind(875).sync();
            // 监听关闭的channel
            channelFuture.channel().closeFuture().sync();
        } finally {
            // 优雅的关闭线程池组
            bossGroup.shutdownGracefully();
            workerGroup.shutdownGracefully();
        }
    }
}
```

**关键点**：

- 采用 Reactor 模式，使用两个线程池 ：bossGroup 和 workerGroup
- bossGroup 负责接受客户端连接
- workerGroup 负责处理 IO 操作
- 服务器绑定在 875 端口

2. 接下来创建通道初始化器，负责配置每个新建立的连接的通道，设置处理器链(Pipeline)。

```
import io.netty.channel.ChannelInitializer;
import io.netty.channel.ChannelPipeline;
import io.netty.channel.socket.SocketChannel;
import io.netty.handler.codec.http.HttpObjectAggregator;
import io.netty.handler.codec.http.HttpServerCodec;
import io.netty.handler.codec.http.websocketx.WebSocketServerProtocolHandler;
import io.netty.handler.stream.ChunkedWriteHandler;

/**
 * 初始化器,channel注册后，会执行里面相应的初始化方法
 */
public class WSServerInitializer extends ChannelInitializer<SocketChannel> {
    @Override
    protected void initChannel(SocketChannel socketChannel) throws Exception {
        // 获取管道
        ChannelPipeline pipeline = socketChannel.pipeline();
        // 通过管道添加handler
        // HttpServerCodec：是netty提供的处理http的编解码器
        // websocket是基于http协议的，所以这边也要使用http编解码器
        pipeline.addLast(new HttpServerCodec());

        // 对写大数据流的支持
        pipeline.addLast(new ChunkedWriteHandler());

        // 对httpMessage进行聚合，聚合成FullHttpRequest或FullHttpResponse
        // 几乎在netty中的编程，都会使用到此handler
        pipeline.addLast(new HttpObjectAggregator(1024 * 64));

        // =========================以上是用于支持http协议========================
        // ========================以下是用于支持websocket协议====================
        // websocket服务器处理的协议，用于指定给客户端连接访问的路由：/ws
        // 此handler会帮你处理一些繁重的复杂的事，比如握手动作、心跳检测、关闭连接
        // 对websocket协议，都是以frames进行传输的，不同的数据类型对应的frames也不同
        pipeline.addLast(new WebSocketServerProtocolHandler("/ws"));

        // 自定义的处理器
        pipeline.addLast(new ChatHandler());
    }
}
```

**关键点**：

- 处理 HTTP 协议 ：HttpServerCodec、ChunkedWriteHandler、HttpObjectAggregator
- 处理 WebSocket 协议 ：WebSocketServerProtocolHandler("/ws")，指定 WebSocket 的路由为"/ws"
- 添加自定义业务处理器 ：ChatHandler，处理具体的消息交互逻辑

3. 接着创建会话管理器，管理用户 ID 与通道(Channel)之间的映射关系，支持同一用户多端登录。（Ps：这个根据实际业务情况来，如果不需要支持多端登录，则不需要创建。）

```
import io.netty.channel.Channel;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 会话管理
 */
public class UserChannelSession {

    // 用于多端同时接受消息，允许同一个账号在多个设备同时在线
    // key：userId value：用户的多个channel
    private static Map<String, List<Channel>> multiSession = new HashMap<>();

    private static Map<String, String> userChannelIdRelation = new HashMap<>();

    public static void putUserChannelIdRelation(String userId, String channelId) {
        userChannelIdRelation.put(channelId, userId);
    }

    public static String getUserIdByChannelId(String channelId) {
        return userChannelIdRelation.get(channelId);
    }

    public static void putMultiChannels(String userId, Channel channel) {
        List<Channel> channels = getMultiChannels(userId);
        if (channels == null || channels.size() == 0) {
            channels = new ArrayList<>();
        }
        channels.add(channel);
        multiSession.put(userId, channels);
    }

    public static void removeUserChannels(String userId, String channelId) {
        List<Channel> channels = getMultiChannels(userId);
        if (channels == null || channels.size() == 0) {
            return;
        }
        for (Channel channel : channels) {
            if (channel.id().asLongText().equals(channelId)) {
                channels.remove(channel);
            }
        }
        multiSession.put(userId, channels);
    }

    public static List<Channel> getMultiChannels(String userId) {
        return multiSession.get(userId);
    }

}
```

4. 最后是创建消息处理器，它是核心业务逻辑处理器，负责处理客户端发送的 WebSocket 消息。大家可以注意到这里对于消息类型留了扩展的口子，本次我们实现先只实现文字消息。

```
import com.pitayafruits.enums.MsgTypeEnum;
import com.pitayafruits.pojo.netty.ChatMsg;
import com.pitayafruits.utils.JsonUtils;
import com.pitayafruits.pojo.netty.DataContent;
import com.pitayafruits.utils.LocalDateUtils;
import io.netty.channel.Channel;
import io.netty.channel.ChannelHandlerContext;
import io.netty.channel.SimpleChannelInboundHandler;
import io.netty.channel.group.ChannelGroup;
import io.netty.channel.group.DefaultChannelGroup;

import io.netty.handler.codec.http.websocketx.TextWebSocketFrame;
import io.netty.util.concurrent.GlobalEventExecutor;

import java.time.LocalDateTime;
import java.util.List;

/**
 *  自定义助手类
 */
// TextWebSocketFrame: 在netty中，是用于为websocket专门处理文本数据对象，frame是消息的载体
public class ChatHandler extends SimpleChannelInboundHandler<TextWebSocketFrame> {

    // 用于记录和管理所有客户端的channel组
    public static ChannelGroup clients = new DefaultChannelGroup(GlobalEventExecutor.INSTANCE);

    @Override
    protected void channelRead0(ChannelHandlerContext channelHandlerContext,
                                TextWebSocketFrame textWebSocketFrame) throws Exception {
        // 获取客户端传输过来的消息并且解析
        String content = textWebSocketFrame.text();
        DataContent dataContent = JsonUtils.jsonToPojo(content, DataContent.class);
        ChatMsg chatMsg = dataContent.getChatMsg();

        String msgText = chatMsg.getMsg();
        String receiverId = chatMsg.getReceiverId();
        String senderId = chatMsg.getSenderId();

        // 时间校准
        chatMsg.setChatTime(LocalDateTime.now());

        Integer msgType = chatMsg.getMsgType();

        // 获取channel
        Channel currentChannel = channelHandlerContext.channel();
        String currentChannelId = currentChannel.id().asLongText();

        // 根据消息类型处理不同的业务
        if (msgType == MsgTypeEnum.CONNECT_INIT.type) {
            // 当websocket初次open的时候，初始化channel，把用户的channel和userid关联起来
            UserChannelSession.putMultiChannels(senderId, currentChannel);
            UserChannelSession.putUserChannelIdRelation(currentChannelId, senderId);
          // 发送文字消息
        } else if (msgType == MsgTypeEnum.WORDS.type) {
            List<Channel> receiverChannels = UserChannelSession.getMultiChannels(receiverId);
            if (receiverChannels == null || receiverChannels.size() == 0 || receiverChannels.isEmpty()) {
                // multiChannels为空，表示用户离线/断线状态，消息不需要发送
                chatMsg.setIsReceiverOnLine(false);
            } else {
                chatMsg.setIsReceiverOnLine(true);
                // 当multiChannels不为空，同账户多端设备接受消息
                for (Channel receiverChannel : receiverChannels) {
                    Channel findChannel = clients.find(receiverChannel.id());
                    if (findChannel != null) {
                        dataContent.setChatMsg(chatMsg);
                        String chatTimeFormat =
                                LocalDateUtils.format(chatMsg.getChatTime(), LocalDateUtils.DATETIME_PATTERN_2);
                        dataContent.setChatTime(chatTimeFormat);
                        // 发送消息给在线的用户
                        findChannel.writeAndFlush(
                                new TextWebSocketFrame(
                                        JsonUtils.objectToJson(dataContent)));
                    }
                }
            }
        }

        currentChannel.writeAndFlush(new TextWebSocketFrame(currentChannelId));

    }

    // 当客户端连接服务器后，获取客户端的channel，并且放到ChannelGroup中进行管理
    @Override
    public void handlerAdded(ChannelHandlerContext ctx) throws Exception {
        Channel currentChannel = ctx.channel();
        clients.add(currentChannel);
    }

    // 当客户端断开连接后，ChannelGroup会自动移除对应客户端的channel
    @Override
    public void handlerRemoved(ChannelHandlerContext ctx) throws Exception {
        Channel currentChannel = ctx.channel();

        // 移除多余的会话
        String userId = UserChannelSession.getUserIdByChannelId(currentChannel.id().asLongText());
        UserChannelSession.removeUserChannels(userId, currentChannel.id().asLongText());

        clients.remove(currentChannel);
    }

    // 发生异常并且捕获，移除channel
    @Override
    public void exceptionCaught(ChannelHandlerContext ctx, Throwable cause) throws Exception {
        Channel channel = ctx.channel();
        // 发生异常之后关闭连接
        channel.close();
        clients.remove(channel);

        // 移除多余的会话
        String userId = UserChannelSession.getUserIdByChannelId(channel.id().asLongText());
        UserChannelSession.removeUserChannels(userId, channel.id().asLongText());
    }
}
```

再梳理一下完整流程：

- 服务器启动 ：ChatServer 创建并配置 Netty 服务器，设置线程模型和端口；
- 通道初始化 ：当有新连接时，WSServerInitializer 设置处理器链 Pipeline；
- 连接建立 ChatHandler.handlerAdded()将连接添加到 ChannelGroup；
- 消息处理 ：

- 客户端先发送初始化消息，建立用户 ID 与 Channel 的映射关系；
- 客户端后续发送聊天消息，服务器查找接收者的 Channel 并转发消息；

- 连接断开 ChatHandler.handlerRemoved()清理资源，移除映射关系。

##### 效果演示

![7.gif](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/57991ed01249d06b4f757091b1500319_MD5.gif)

效果演示

## 小结

至此，我们已成功构建了一个基于 **Netty** 的即时通讯服务。虽然当前实现仍有一些局限，如缺少离线消息存储机制、消息类型较为单一、未实现消息持久化等，但本文 + 代码示例给大家展示了基于 **Netty** 构建聊天服务的核心架构与完整流程。

基于现有示例，可以轻松地扩展更多功能，如添加消息队列实现离线消息推送、集成数据库实现消息持久化、增加群聊和多媒体消息支持等。

希望本文能为各位读者提供实现思路，也鼓励大家在这个基础上进行实践操作，打造更加完善的即时通讯服务。

[加入小哈的星球](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247566317&idx=1&sn=ede64496766addace122dd32f6cfbdcf&scene=21#wechat_redirect)，你将获得: **专属的项目实战（4个项目） / 1v1 提问 / 简历修改 / Java 学习路线 / **社群讨论 / **学习打卡 / 每月赠书**

- 《仿小红书（微服务架构 ）》 已完结，基于 Spring Cloud Alibaba + Spring Boot 3.x + JDK 17..., [点击查看项目介绍](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247538491&idx=1&sn=576995017721766d0fe15723fd135619&chksm=fd5787bdca200eab54d2fb8ca07fcc2bffdec3eaab4ab82ab5eaf949f0254c1683455e02010b&token=343952052&lang=zh_CN&scene=21#wechat_redirect) ； 演示地址： http://116.62.199.48:7070/
- 《 Spring AI 应用（RAG 智能客服） 》已完结, 基于 Spring AI 2.x + Spring Boot 4.x + JDK 21
- 《 秒杀系统设计 》正在更新中，单体到微服务高并发架构演进

- 《 前后端分离博客项目（全栈开发） 》 已完结,演示链接： http://116.62.199.48/
- 项目阅读地址： https://quanxiaoha.com/column

截止目前，**累计输出 150w+ 字，讲解图 4013+ 张，还在持续爆肝中..** [戳我加入学习，解锁全部项目，已有4900+小伙伴加入](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247566317&idx=1&sn=ede64496766addace122dd32f6cfbdcf&scene=21#wechat_redirect)

![图片](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/df95f03fcf108bf41e98f713f22df8c0_MD5.gif)

![图片](assets/2026-12-09%20-%20Spring%20Boot%20+%20Netty%20%E6%9E%84%E5%BB%BA%E9%AB%98%E5%B9%B6%E5%8F%91%E5%8D%B3%E6%97%B6%E9%80%9A%E8%AE%AF%E6%9C%8D%E5%8A%A1/f08b267459fe5c336a6eb80f550385c9_MD5.webp)

```
1. 我的私密学习小圈子，从0到1手撸企业实战项目~
2. 一个员工的离职成本到底有多恐怖！
3. 代码总是被嫌弃写的太烂？装上这个IDEA插件再试试！
4. Java 和 Lua 的完美结合：实现 Java 程序的动态扩展和脚本自动升级
```

```

```

```
最近面试BAT，整理一份面试资料《Java面试BATJ通关手册》，覆盖了Java核心技术、JVM、Java并发、SSM、微服务、数据库、数据结构等等。
获取方式：点“在看”，关注公众号并回复 Java 领取，更多内容陆续奉上。
```

```
PS：因公众号平台更改了推送规则，如果不想错过内容，记得读完点一下“在看”，加个“星标”，这样每次新文章推送才会第一时间出现在你的订阅列表里。
点“在看”支持小哈呀，谢谢啦
```

---
原文链接：https://mp.weixin.qq.com/s/gBVgjnlEGI9guw87SnV36w
