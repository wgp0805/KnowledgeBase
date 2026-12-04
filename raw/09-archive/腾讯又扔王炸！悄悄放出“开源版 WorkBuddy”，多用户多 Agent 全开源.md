---
title: "腾讯又扔王炸！悄悄放出“开源版 WorkBuddy”，多用户多 Agent 全开源"
source: "https://mp.weixin.qq.com/s/Isw758jOsMNaAUF0_a33Ig"
author:
  - "[[程序汪]]"
published:
created: 2026-12-02
description:
tags:
  - "clippings"
---
程序汪 我是程序汪 *2026年12月2日 09:51*

![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/6b2e66e6ab5432e6761f66193ccd2b53_MD5.png)

大家好，我是程序汪。

> 这两年各家 AI 助手不少，但要么是闭源 SaaS，数据要传别人服务器；要么只能单人单 Agent，家里几个人、团队几个成员没法各用各的。腾讯云在 GitHub 上放了个 Octop，自部署、多用户、多 Agent，Web 控制台、命令行、IM 机器人、定时任务全在一个进程里，协议还是 MIT。我把仓库和界面都过了一遍，下面是实际情况。

目录

一、仓库底细

二、多用户和专家体系

三、一个入口接所有 IM

四、终端、浏览器和远程桌面

五、技术架构

六、部署方式

七、短板和注意事项

---

## 一、仓库底细

仓库 TencentCloud/Octop，Python 写的，MIT 协议，2026 年 7 月建仓，到现在 1.2 万多 Star、1800 多个 fork，提交记录一直没断，我看的时候当天还有推送。当前版本号还带 beta 标记，说明功能在快速加，接口和界面后面可能还会变。

第一次打开是登录页，账号体系走 JWT，初始化向导会建第一个管理员。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/bdaff96b3b5f4581bc70f68ec38c483d_MD5.png)

Octop 登录页，用户名密码登录

---

## 二、多用户和专家体系

这是它和普通单机 AI 工具差别最大的地方。一个管理员可以给全家或整个团队开账号，每个用户有自己的专家，工作区、模型渠道、定时任务互相隔离。

专家就是带独立人设和工作区的 Agent。内置专家库启动时扫描，截图里能看到通用助手、基层临床医师、系统医生、集群医生、热点记者、办公自动化、运维工程师、育儿管家、证券观察员等模板，一键新建，也能在同一部署内共享专家。另外有 16 种 MBTI 人格模板和测试问卷，给每个 Agent 配不同性格；AgentTeams 还在 beta，由一个协调者调度多个专家处理多步骤任务。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/2e4dacc4b950b56f8fbfcdf63c7d4b29_MD5.png)

专家列表页，十个内置专家模板和各自职责说明

聊天主界面左侧是完整导航，常用的聊天、专家、连接器、技能、通道、终端 AI+、浏览器 AI+、远程桌面、ACP、记忆都在这里，输入框上方还挂着飞猪、百度地图、QQ 音乐这类连接器标签。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/f7707d7d0f61c0992a1de80220bc627d_MD5.png)

聊天主界面，左侧导航和快捷开始卡片

---

## 三、一个入口接所有 IM

Octop 内置 IM 通道，微信、QQ、企业微信、飞书、钉钉、Telegram、Discord、Slack、WhatsApp 等都能接，配置开关在通道页统一管理，消息进入同一个处理流程，不用为每个平台单独写机器人。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/28e95b94a5051238f0e0abfceb965943_MD5.png)

通道管理页，微信、QQ、飞书、钉钉、Telegram 等渠道开关

定时任务用自然语言或 Cron 表达式配置，比如每天早上九点推送新闻、下午两点提醒喝水，到点由对应专家执行。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/773011e4e88ecd5a92d11ecb6d058a09_MD5.png)

定时任务创建页，执行频率、时区和任务内容配置

---

## 四、终端、浏览器和远程桌面

除了聊天，它还带三个偏实操的能力：

- \*\*终端 AI+\*\*：浏览器里开交互式 shell，AI 辅助执行命令和排查问题；
- \*\*浏览器 AI+\*\*：基于 Chromium 的无头会话，能做网页自动化、截图、远程浏览，还支持把操作过程录制成技能；
- **远程桌面** ：在控制台直接看主机屏幕并输入，Linux、Windows、macOS 都支持，无头 Linux 上还能一键起隔离桌面。
![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/73b2840d9204e78fced8028b9c118b61_MD5.png)

浏览器 AI+ 页面，内置 Chromium 多标签页和 AI 助手按钮

![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/33f220808683c0285cfd35a99492d4c3_MD5.png)

远程桌面页，本机桌面就绪后可连接并实时操控

知识库支持对私有文档做 RAG，语料可在部署内共享；连接器走 OAuth 和 MCP 网关，腾讯文档、腾讯会议等套件和第三方服务都能接；ACP 是双向的，既能让外部 IDE 调用你的 Octop 专家，也能把编码任务委派给 OpenCode、Claude Code 这类工具，权限由闸门控制。插件系统和市场也已经上线。

应用设置页集中管理环境变量、模型、语音、备份恢复和 HTTPS，管理区还有用户、存储、审计日志和安全防护。

![图片](assets/%E8%85%BE%E8%AE%AF%E5%8F%88%E6%89%94%E7%8E%8B%E7%82%B8%EF%BC%81%E6%82%84%E6%82%84%E6%94%BE%E5%87%BA%E2%80%9C%E5%BC%80%E6%BA%90%E7%89%88%20WorkBuddy%E2%80%9D%EF%BC%8C%E5%A4%9A%E7%94%A8%E6%88%B7%E5%A4%9A%20Agent%20%E5%85%A8%E5%BC%80%E6%BA%90/f368f0153717487b59723c377aa79d10_MD5.png)

应用设置页，环境变量、模型、备份和安全防护入口

---

## 五、技术架构

后端是 Python 3.12 加 FastAPI，前端 React 18 + TypeScript + Vite + Ant Design，控制面数据库默认 SQLite（WAL 模式），也可以换 PostgreSQL。Agent 运行时、IM 网关、分层记忆、浏览器自动化分别拆成 octop-harness、octop-gateway、octop-memory、octop-browser 几个独立组件，再组合进一个进程。

它没有引入外部消息队列，Web、IM、定时任务都走进程内同一个处理器，重启后状态从数据库重建。专家文件的工作区后端可插拔，本地磁盘、Docker 沙箱、PostgreSQL、COS/S3 都支持，和控制面数据库分开。

---

## 六、部署方式

macOS 和 Linux 一行脚本安装，uv 会在 `~/.octop/` 下准备隔离环境，不需要预装 Python：

```
# 安装后执行 octop init 建管理员，再 octop run 启动，默认端口 8088
curl -fsSL 
            https://download.octop.cloud/octop/scripts/install.sh
           | bash
```

生产环境推荐 Docker Compose，仓库里同时提供国内镜像版 compose 文件；多人使用还可以用 Helm Chart 接 PostgreSQL 起多副本。不想碰命令行的话，GitHub Releases 里有 Windows、macOS、Linux 的桌面客户端，以及 NAS 的 FnOS 安装包。

---

## 七、短板和注意事项

- **还在 beta 阶段** ，600 多个 open issue，AgentTeams、移动端、托管专家都没完全转正，生产用要留容错；
- 项目本身免费，但调用大模型的 Token 费用自己出，本地模型可以接 Ollama，想省这笔钱得有相应硬件；
- 远程桌面和 shell 能力权限很大，虽然有工具审批、命令护栏和 PII 脱敏，暴露到公网前仍要先做好网络访问控制；
- 单进程架构部署简单，但高并发场景下多副本要靠外部数据库和 Helm，不是开箱即集群。

项目仓库：/TencentCloud/Octop