---
title: "摘要-微服务token鉴权7种方案"
type: source
tags: [来源, 微服务, 安全, Token鉴权, 认证鉴权]
sources: [raw/09-archive/微服务Token鉴权的7种方案.md]
last_updated: 2026-12-03
---

## 核心摘要
苏三（苏三说技术）2026-12-02 系统梳理微服务 Token 鉴权的 7 种方案。开篇以传统 Session 缺陷（多服务无法共享、重复认证拖性能）与 2023 年某电商平台 Token 被 XSS 窃取 2 小时内盗取 5 万用户余额的案例（暴露三大漏洞：Token 未绑定 IP/设备指纹、敏感操作无二次认证、无异常行为检测）说明为何必须做 Token 鉴权。

七种方案与定位：①**基础 JWT+Redis**（初创系统，需结合 Redis 双重校验签名有效且未注销，否则注销后仍能解析通过，适用用户量 <100 万）；②**OAuth2.0**（第三方接入首选，四种授权模式，必须用 PKCE 扩展防授权码截持）；③**Sa-Token**（国产轻量级，StpUtil.login 一行登录 / @SaCheckPermission 鉴权 / kickout 踢人，网关 SaReactorFilter 集成，QPS 实测 12000）；④**API 网关统一鉴权**（微服务标配，GlobalFilter 响应式鉴权，Caffeine 本地缓存 + 批量聚合 + 热点 Token 优化）；⑤**Token 中继模式**（服务链调用，Feign 原样透传 Token，用 JWT 嵌套加密防内部泄露）；⑥**JWE 加密令牌**（金融级，A256GCMKW 加密 Payload 敏感信息，适用支付凭证/身份证/医疗数据）；⑦**双向 TLS（mTLS）**（零信任，client-auth:need + 信任库，适用服务网格/银行核心/政府机密）。给出性能压测对比表（平均延时/CPU/安全等级）。安全攻防四手段：Token 窃取→设备指纹绑定、重放→Nonce+时间戳、越权→动态权限校验、破解→定期轮换密钥；并列出审计日志必备字段。选型建议：初创期 JWT+Redis、发展期 OAuth2.0+网关、成熟期 JWE+mTLS、高级期零信任+AI 风控。

## 关联连接
- [[JWT]] — 方案 1 基础承载
- [[Sa-Token]] — 方案 3 国产框架
- [[OAuth2]] — 方案 2 授权框架
- [[Token鉴权]] — 本篇归纳的概念（新建）
- [[JWEToken]] — 方案 6 加密令牌（新建）
- [[双向TLS]] — 方案 7 零信任认证（新建）
- [[API网关统一鉴权]] — 方案 4（新建）
- [[苏三]] — 来源作者
