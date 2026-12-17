---
title: "摘要-ongrid-ai运维agent"
type: source
tags: [来源, 原始文件, AIOps, 运维, Ongrid]
sources: ["raw/09-archive/2026-12-12 - 又一个GitHub开源AI Agent项目火了：可以自己排查生产环境问题，太强了！！.md"]
last_updated: 2026-12-17
---

## 核心摘要
冰河介绍开源运维 Agent [[Ongrid]]：告警触发后自动串联服务拓扑、Prometheus 指标、Loki 日志、Tempo 链路与代码仓库，把结论定位到具体文件、行号和配置，再推送到飞书、钉钉、Slack 等 IM。部署采用“每台主机一个 edge、管理端跑模型”的结构，edge 只主动向外拨一条隧道，不开 22/80/443 入站端口，数据面与控制面分离。安全上提供 26+ 只读巡检工具、bash 沙箱与写操作审批门，所有工具调用留审计记录。平台内置 Prometheus/Loki/Tempo/Grafana、工作流编排和知识库，支持 DeepSeek、Kimi、GLM 及任意 OpenAI 兼容模型。文章也提示项目仅 0.10.x、根因质量取决于监控数据完整度，审批门不等于判断正确。

## 关联连接
- [[Ongrid]] — 核心项目
- [[AIOps根因定位]] — 核心能力
- [[可观测性]] — 数据基础
- [[审批设计]] — 写操作权限边界
- [[冰河]] — 来源作者
