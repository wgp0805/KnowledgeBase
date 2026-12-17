---
title: "Ongrid"
type: entity
tags: [AIOps, 运维Agent, 开源, 可观测性]
sources: ["raw/09-archive/2026-12-12 - 又一个GitHub开源AI Agent项目火了：可以自己排查生产环境问题，太强了！！.md"]
last_updated: 2026-12-17
---

## 定义
Ongrid 是面向生产环境排障的开源 AI 运维 Agent：告警触发后自动串联服务拓扑、指标、日志、链路与代码仓库，把根因定位到具体服务、文件、行号和配置，并把结论推送到 IM。

## 关键信息
- **排障链路**：先展开服务拓扑看上下游，再用 PromQL 查异常指标、用 LogQL 查日志、用 TraceQL 查链路，最后读代码仓定位到具体代码位置；官方示例把支付服务 5xx 定位到 `payments/circuit_breaker.go` 第 42 行的熔断阈值配置。
- **edge 架构**：每台被监控主机装轻量 edge，管理端跑在自己的服务器并执行模型推理；edge 只主动向外拨一条隧道，主机不需要开放 22/80/443 入站端口，数据面与控制面分离。
- **安全边界**：提供 26+ 只读巡检工具和一个 bash 沙箱，`rm`、`sed -i`、`systemctl restart` 等写操作默认拒绝；真要改生产环境需走审批门，每次工具调用留审计记录。
- **内置可观测性**：Prometheus、Loki、Tempo、Grafana 已接好，Agent 自己写 PromQL/LogQL/TraceQL；面板嵌在页面内，日志可实时 tail。
- **模型与 IM**：不绑定模型厂商，支持 DeepSeek、Kimi、智谱 GLM 与任意 OpenAI 兼容接口，也可接 vLLM/Ollama；不同任务可分给不同模型以平衡成本与质量；支持 Slack、Telegram、飞书、钉钉、企业微信双向对话。
- **部署**：Linux（Ubuntu 22.04/Debian 12/RHEL 9），4G 内存起步、建议 8G，装 Docker 后三条命令安装；`install.sh` 用 docker compose 拉起整套服务，管理员密码只显示一次。
- **边界**：项目仍年轻（0.10.x），根因质量取决于监控数据完整度；审批门只保证“AI 不擅自动手”，不保证判断正确，最终确认仍需人。

## 关联连接
- [[摘要-ongrid-ai运维agent]] — 来源
- [[AIOps根因定位]] — 核心方法论
- [[可观测性]] — 数据基础
- [[审批设计]] — 写操作权限边界
- [[多级AI监控]] — 监控体系对照
- [[冰河]] — 来源作者
