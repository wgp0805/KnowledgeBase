---
source_url: "https://mp.weixin.qq.com/s/GYCzXdAV6JskaXNnUWGJBQ"
title: "你还在使用 WebSocket 实现实时消息推送吗？"
account: "小哈学Java"
published_at: "2026-12-02 21:04:06"
saved_at: "2026-12-03 06:04:35"
sync_id: "art_2e0075596c064208928b2d0e180e3078"
parse_status: "ok"
---

# 你还在使用 WebSocket 实现实时消息推送吗？

将 **小哈学Java**** **设为“**星标****⭐**”

第一时间收到文章更新

![](assets/2026-12-02%20-%20%E4%BD%A0%E8%BF%98%E5%9C%A8%E4%BD%BF%E7%94%A8%20WebSocket%20%E5%AE%9E%E7%8E%B0%E5%AE%9E%E6%97%B6%E6%B6%88%E6%81%AF%E6%8E%A8%E9%80%81%E5%90%97%EF%BC%9F/78a4c6cd6e062caaad105639ad7ec256_MD5.png)

来源：https://juejin.cn/post/7325730345840066612

**在线 Java 面试刷题（已更新362题，25个分类，图文并茂）**：https://www.quanxiaoha.com/java-interview**目录**

- 服务端向客户端推送数据的实现方案有哪几种？
- 轮询简介
- websocket 简介
- SSE 简介

- websocket 和 SSE 有什么区别？
- 轮询
- Websocket 和 SSE
- Websocket 和 SSE 分别适用于什么业务场景？

- SSE 有哪些主要的 API？
- SSE 连接状态
- SSE 相关事件
- 数据格式

- 如何实操一个 SSE 链接？Demo↓
- 前端代码 Demo
- 后端代码 Demo（node 的 express）

- 总结

在日常的开发中，我们经常能碰见服务端需要主动推送给客户端数据的业务场景，比如数据大屏的实时数据，比如消息中心的未读消息，比如聊天功能等等。

本文主要介绍 SSE 的使用场景和如何使用 SSE。

![](assets/2026-12-02%20-%20%E4%BD%A0%E8%BF%98%E5%9C%A8%E4%BD%BF%E7%94%A8%20WebSocket%20%E5%AE%9E%E7%8E%B0%E5%AE%9E%E6%97%B6%E6%B6%88%E6%81%AF%E6%8E%A8%E9%80%81%E5%90%97%EF%BC%9F/5c7eb28acd7e6993e1f2e9a628b4543b_MD5.jpg)

SSE 示意图

## 服务端向客户端推送数据的实现方案有哪几种？

我们常规实现这些需求的方案有以下三种：

- 轮询
- websocket
- SSE

### 轮询简介

在很久很久以前，前端一般使用轮询来进行服务端向客户端进行消息的伪推送，为什么说轮询是伪推送？因为轮询本质上还是通过客户端向服务端发起一个单项传输的请求，服务端对这个请求做出响应而已。通过不断的请求来实现服务端向客户端推送数据的错觉。并不是服务端主动向客户端推送数据。

显然，轮询一定是上述三个方法里最下策的决定。

**轮询的缺点：**

- 首先轮询需要不断的发起请求，每一个请求都需要经过 http 建立连接的流程（比如三次握手，四次挥手），是没有必要的消耗。
- 客户端需要从页面被打开的那一刻开始就一直处理请求。虽然每次轮询的消耗不大，但是一直处理请求对于客户端来说一定是不友好的。
- 浏览器请求并发是有限制的。比如 Chrome 最大并发请求数目为 6，这个限制还有一个前提是针对同一域名的，超过这一限制的后续请求将会被阻塞。而轮询意味着会有一个请求长时间的占用并发名额。
- 而如果轮询时间较长，可能又没有办法非常及时的获取数据。

### websocket 简介

websocket 是一个双向通讯的协议，他的优点是，可以同时支持客户端和服务端彼此相互进行通讯。功能上很强大。

缺点也很明显，websocket 是一个新的协议，ws/wss。也就是说，支持 http 协议的浏览器不一定支持 ws 协议。

相较于 SSE 来说，websocket 因为功能更强大，结构更复杂，所以相对比较重。

websocket 对于各大浏览器的兼容性↓

![](assets/2026-12-02%20-%20%E4%BD%A0%E8%BF%98%E5%9C%A8%E4%BD%BF%E7%94%A8%20WebSocket%20%E5%AE%9E%E7%8E%B0%E5%AE%9E%E6%97%B6%E6%B6%88%E6%81%AF%E6%8E%A8%E9%80%81%E5%90%97%EF%BC%9F/5e071bee3f88f58347558f2974a5af32_MD5.jpg)

websocket 浏览器兼容性

### SSE 简介

sse 是一个单向通讯的协议也是一个长链接，它只能支持服务端主动向客户端推送数据，但是无法让客户端向服务端推送消息。

长链接是一种 HTTP/1.1 的持久连接技术，它允许客户端和服务器在一次 TCP 连接上进行多个 HTTP 请求和响应，而不必为每个请求/响应建立和断开一个新的连接。长连接有助于减少服务器的负载和提高性能。

SSE 的优点是，它是一个轻量级的协议，相对于 websocket 来说，他的复杂度就没有那么高，相对于客户端的消耗也比较少。而且 SSE 使用的是 http 协议（websocket 使用的是 ws 协议），也就是现有的服务端都支持 SSE，无需像 websocket 一样需要服务端提供额外的支持。

注意：IE 大魔王不支持 SSE

SSE 对于各大浏览器的兼容性↓

![](assets/2026-12-02%20-%20%E4%BD%A0%E8%BF%98%E5%9C%A8%E4%BD%BF%E7%94%A8%20WebSocket%20%E5%AE%9E%E7%8E%B0%E5%AE%9E%E6%97%B6%E6%B6%88%E6%81%AF%E6%8E%A8%E9%80%81%E5%90%97%EF%BC%9F/f7e68058602f4173c3a8932e06dfc13e_MD5.jpg)

SSE 浏览器兼容性注意哦，上图是 SSE 对于浏览器的兼容不是对于服务端的兼容。

## websocket 和 SSE 有什么区别？

### 轮询

对于当前计算机的发展来说，几乎很少出现同时不支持 websocket 和 sse 的情况，所以轮询是在极端情况下浏览器实在是不支持 websocket 和 sse 的下策。

### Websocket 和 SSE

我们一般的服务端和客户端的通讯基本上使用这两个方案。首先声明：这两个方案没有绝对的好坏，只有在不同的业务场景下更好的选择。

SSE 的官方对于 SSE 和 Websocket 的评价是：

- WebSocket 是全双工通道，可以双向通信，功能更强；SSE 是单向通道，只能服务器向浏览器端发送。
- WebSocket 是一个新的协议，需要服务器端支持；SSE 则是部署在 HTTP 协议之上的，现有的服务器软件都支持。
- SSE 是一个轻量级协议，相对简单；WebSocket 是一种较重的协议，相对复杂。
- SSE 默认支持断线重连，WebSocket 则需要额外部署。
- SSE 支持自定义发送的数据类型。

### Websocket 和 SSE 分别适用于什么业务场景？

对于 SSE 来说，它的优点就是轻，而且对于服务端的支持度要更好。换言之，可以使用 SSE 完成的功能需求，没有必要使用更重更复杂的 websocket。

比如：数据大屏的实时数据，消息中心的消息推送等一系列只需要服务端单方面推送而不需要客户端同时进行反馈的需求，SSE 就是不二之选。

对于 Websocket 来说，他的优点就是可以同时支持客户端和服务端的双向通讯。所适用的业务场景：最典型的就是聊天功能。这种服务端需要主动向客户端推送信息，并且客户端也有向服务端推送消息的需求时，Websocket 就是更好的选择。

[加入小哈的星球](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247566317&idx=1&sn=ede64496766addace122dd32f6cfbdcf&scene=21#wechat_redirect)，你将获得: **专属的项目实战（4个项目） / 1v1 提问 / 简历修改 / Java 学习路线 / **社群讨论 / **学习打卡 / 每月赠书**

- 《仿小红书（微服务架构 ）》 已完结，基于 Spring Cloud Alibaba + Spring Boot 3.x + JDK 17..., [点击查看项目介绍](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247538491&idx=1&sn=576995017721766d0fe15723fd135619&chksm=fd5787bdca200eab54d2fb8ca07fcc2bffdec3eaab4ab82ab5eaf949f0254c1683455e02010b&token=343952052&lang=zh_CN&scene=21#wechat_redirect) ； 演示地址： http://116.62.199.48:7070/
- 《 Spring AI 应用（RAG 智能客服） 》已完结, 基于 Spring AI + Spring Boot 3.x + JDK 21
- 《 秒杀系统设计 》正在更新中，单体到微服务高并发架构演进

- 《 前后端分离博客项目（全栈开发） 》 已完结,演示链接： http://116.62.199.48/
- 项目阅读地址： https://quanxiaoha.com/column

截止目前，**累计输出 120w+ 字，讲解图 4013+ 张，还在持续爆肝中..** [戳我加入学习，解锁全部项目，已有4500+小伙伴加入](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247566317&idx=1&sn=ede64496766addace122dd32f6cfbdcf&scene=21#wechat_redirect)

![](assets/2026-12-02%20-%20%E4%BD%A0%E8%BF%98%E5%9C%A8%E4%BD%BF%E7%94%A8%20WebSocket%20%E5%AE%9E%E7%8E%B0%E5%AE%9E%E6%97%B6%E6%B6%88%E6%81%AF%E6%8E%A8%E9%80%81%E5%90%97%EF%BC%9F/df95f03fcf108bf41e98f713f22df8c0_MD5.gif)

## SSE 有哪些主要的 API？

建立一个 SSE 链接： `var source = new EventSource(url);`

### SSE 连接状态

```
source.readyState
```

- 0，相当于常量 EventSource.CONNECTING，表示连接还未建立，或者连接断线。
- 1，相当于常量 EventSource.OPEN，表示连接已经建立，可以接受数据。
- 2，相当于常量 EventSource.CLOSED，表示连接已断，且不会重连。

### SSE 相关事件

- open 事件（连接一旦建立，就会触发 open 事件，可以定义相应的回调函数）
- message 事件（收到数据就会触发 message 事件）
- error 事件（如果发生通信错误（比如连接中断），就会触发 error 事件）

### 数据格式

```
Content-Type: text/event-stream  //文本返回格式
Cache-Control: no-cache          //不要缓存
Connection: keep-alive           //长链接标识
```

SSE 相关文档：https://www.w3cschool.cn/nwfchn/wpi3cozt.html

显然，如果直接看 api 介绍不论是看这里还是看官网，大部分同学都是比较懵圈的状态，那么我们写个 demo 来看一下。

我更建议您先把 Demo 跑起来，然后在看看上面这个 w3cschool 的 SSE 文档。两个配合一起看，会更方便理解些。

## 如何实操一个 SSE 链接？Demo↓

这里 Demo 前端使用的就是最基本的 html 静态页面连接，没有使用任何框架。

后端选用语言是 node，框架是 Express。

理论上，把这两段端代码复制过去跑起来就直接可以用了。

- 第一步，建立一个 index.html 文件，然后复制前端代码 Demo 到 index.html 文件中，打开文件
- 第二步，进入一个新的文件夹，建立一个 index.js 文件，然后将后端 Demo 代码复制进去，然后在该文件夹下执行

```
npm init          //初始化npm
npm i express     //下载node express框架
node index        //启动服务
```

![](assets/2026-12-02%20-%20%E4%BD%A0%E8%BF%98%E5%9C%A8%E4%BD%BF%E7%94%A8%20WebSocket%20%E5%AE%9E%E7%8E%B0%E5%AE%9E%E6%97%B6%E6%B6%88%E6%81%AF%E6%8E%A8%E9%80%81%E5%90%97%EF%BC%9F/761626a7842686d72dcb31fbba6d777e_MD5.jpg)

项目目录结构在这一层文件夹下执行命令。

完成以上操作就可以把项目跑起来了。

### 前端代码 Demo

```
<!DOCTYPE html>
<htmllang="en">
<head>
    <metacharset="UTF-8">
    <metahttp-equiv="X-UA-Compatible"content="IE=edge">
    <metaname="viewport"content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <ulid="ul">

    </ul>
</body>
<script>

//生成li元素
functioncreateLi(data){
    let li = document.createElement("li");
    li.innerHTML = String(data.message);
    return li;
}

//判断当前浏览器是否支持SSE
let source = ''
if (!!window.EventSource) {
    source = new EventSource('http://localhost:8088/sse/');
}else{
    thrownewError("当前浏览器不支持SSE")
}

//对于建立链接的监听
 source.onopen = function(event) {
   console.log(source.readyState);
   console.log("长连接打开");
 };

//对服务端消息的监听
 source.onmessage = function(event) {
   console.log(JSON.parse(event.data));
   console.log("收到长连接信息");
   let li = createLi(JSON.parse(event.data));
   document.getElementById("ul").appendChild(li)
 };

//对断开链接的监听
 source.onerror = function(event) {
   console.log(source.readyState);
   console.log("长连接中断");
 };

</script>
</html>
```

### 后端代码 Demo（node 的 express）

```
const express = require('express'); //引用框架
const app = express(); //创建服务
const port = 8088; //项目启动端口

//设置跨域访问
app.all("*", function(req, res, next) {
//设置允许跨域的域名，*代表允许任意域名跨域
 res.header("Access-Control-Allow-Origin", '*');
//允许的header类型
 res.header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Requested-With");
//跨域允许的请求方式
 res.header("Access-Control-Allow-Methods", "PUT,POST,GET,DELETE,OPTIONS");
// 可以带cookies
 res.header("Access-Control-Allow-Credentials", true);
if (req.method == 'OPTIONS') {
  res.sendStatus(200);
 } else {
  next();
 }
})

app.get("/sse",(req,res) => {
    res.set({
        'Content-Type': 'text/event-stream', //设定数据类型
        'Cache-Control': 'no-cache',// 长链接拒绝缓存
        'Connection': 'keep-alive'//设置长链接
      });

      console.log("进入到长连接了")
      //持续返回数据
      setInterval(() => {
        console.log("正在持续返回数据中ing")
        const data = {
          message: `Current time is ${newDate().toLocaleTimeString()}`
        };
        res.write(`data: ${JSON.stringify(data)}\n\n`);
      }, 1000);
})

//创建项目
app.listen(port, () => {
console.log(`项目启动成功-http://localhost:${port}`)
})
```

## 总结

- SSE 比 websocket 更轻
- SSE 是基于 http/https 协议的
- websocket 是一个新的协议，ws/wss 协议
- 如果只需要服务端向客户端推送消息，推荐使用 SSE
- 如果需要服务端和客户端双向推送，请选择 websocket
- 不论是 SSE 还是 websocket，对于浏览器的兼容性都不错
- 轮询是下策，很占用客户端资源，不建议使用。（不过偷懒的时候他确实方便）
- IE 不支持 SSE

对了，小程序不支持 SSE 哦

[加入小哈的星球](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247566317&idx=1&sn=ede64496766addace122dd32f6cfbdcf&scene=21#wechat_redirect)，你将获得: **专属的项目实战（4个项目） / 1v1 提问 / 简历修改 / Java 学习路线 / **社群讨论 / **学习打卡 / 每月赠书**

- 《仿小红书（微服务架构 ）》 已完结，基于 Spring Cloud Alibaba + Spring Boot 3.x + JDK 17..., [点击查看项目介绍](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247538491&idx=1&sn=576995017721766d0fe15723fd135619&chksm=fd5787bdca200eab54d2fb8ca07fcc2bffdec3eaab4ab82ab5eaf949f0254c1683455e02010b&token=343952052&lang=zh_CN&scene=21#wechat_redirect) ； 演示地址： http://116.62.199.48:7070/
- 《 Spring AI 应用（RAG 智能客服） 》已完结, 基于 Spring AI 2.x + Spring Boot 4.x + JDK 21
- 《 秒杀系统设计 》正在更新中，单体到微服务高并发架构演进

- 《 前后端分离博客项目（全栈开发） 》 已完结,演示链接： http://116.62.199.48/
- 项目阅读地址： https://quanxiaoha.com/column

截止目前，**累计输出 150w+ 字，讲解图 4013+ 张，还在持续爆肝中..** [戳我加入学习，解锁全部项目，已有4900+小伙伴加入](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247566317&idx=1&sn=ede64496766addace122dd32f6cfbdcf&scene=21#wechat_redirect)

![图片](assets/2026-12-02%20-%20%E4%BD%A0%E8%BF%98%E5%9C%A8%E4%BD%BF%E7%94%A8%20WebSocket%20%E5%AE%9E%E7%8E%B0%E5%AE%9E%E6%97%B6%E6%B6%88%E6%81%AF%E6%8E%A8%E9%80%81%E5%90%97%EF%BC%9F/f08b267459fe5c336a6eb80f550385c9_MD5.webp)

```
1. 我的私密学习小圈子，从0到1手撸企业实战项目~
2. CTO说MySQL单表行数不要超过2000w，为啥?
3. 微服务与领域驱动设计，架构实践总结
4. 有哪些小众的开源项目养活了一大批人?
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
原文链接：https://mp.weixin.qq.com/s/GYCzXdAV6JskaXNnUWGJBQ
