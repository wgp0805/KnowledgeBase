---
title: "Token鉴权"
type: concept
tags: [微服务, 安全, 认证鉴权, Token]
sources: [raw/09-archive/微服务Token鉴权的7种方案.md]
last_updated: 2026-12-03
---

# Token鉴权

## 定义
Token 鉴权是微服务架构中替代传统 Session 的认证方案：客户端持有服务端签发的 Token，每次请求携带，服务端据此校验身份与权限。相比 Session，Token 便于多服务共享、避免重复认证拖垮性能。常见落地有 JWT+Redis、OAuth2.0、Sa-Token、API 网关统一鉴权、Token 中继、JWE 加密令牌、双向 TLS 等多种形态，需按业务阶段选型。详见 [[摘要-微服务token鉴权7种方案]]。

## 关键信息
- **为何必须**：传统 Session 多服务无法共享、重复认证拖性能；Token 一旦被窃（如 XSS）且不绑设备指纹、敏感操作无二次认证、无异常检测，将造成大规模损失（案例：2 小时盗 5 万用户余额）
- **七种方案定位**：①基础 JWT+Redis（初创，需 Redis 双重校验防注销后仍通过）②OAuth2.0（第三方接入，PKCE 防授权码截持）③Sa-Token（国产轻量，一行登录，QPS 12000）④API 网关统一鉴权（微服务标配，Caffeine 缓存+批量聚合）⑤Token 中继（服务链 Feign 透传，JWT 嵌套加密防内部泄露）⑥JWE 加密令牌（金融级，加密 Payload）⑦双向 TLS（零信任，mTLS）
- **四类攻击与防御**：Token 窃取→设备指纹绑定；重放→Nonce+时间戳；越权→动态权限校验；破解→定期轮换签名密钥
- **审计要素**：审计日志需含 tokenId / userId / operation / resource / clientIp / deviceInfo / 时间
- **选型演进**：初创期 JWT+Redis → 发展期 OAuth2.0+网关 → 成熟期 JWE+mTLS → 高级期零信任+AI 风控

## 关联连接
- [[JWT]] — 基础 Token 形态
- [[Sa-Token]] — 国产轻量框架
- [[OAuth2]] — 授权框架
- [[JWEToken]] — 加密令牌
- [[双向TLS]] — 零信任认证
- [[API网关统一鉴权]] — 网关方案
- [[摘要-微服务token鉴权7种方案]] — 来源
