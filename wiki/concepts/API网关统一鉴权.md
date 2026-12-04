---
title: "API网关统一鉴权"
type: concept
tags: [微服务, 网关, 鉴权, 安全]
sources: [raw/09-archive/微服务Token鉴权的7种方案.md]
last_updated: 2026-12-03
---

# API 网关统一鉴权

## 定义
API 网关统一鉴权是微服务架构的标配做法：把 Token 校验、权限判断集中在 API 网关层统一处理，下游微服务不再各自重复鉴权。在 Spring Cloud Gateway 中通过 `GlobalFilter` 的 `filter()` 方法提取 Token、响应式调用鉴权服务（`reactiveAuthService.validateToken`），无效则返回 401 终止，有效则 `chain.filter` 放行。详见 [[摘要-微服务token鉴权7种方案]]。

## 关键信息
- **实现要点**：响应式（WebFlux）鉴权，避免阻塞；`extractToken` 提取 + `flatMap` 判定 + 未通过 `setComplete` 返回 401
- **性能优化**：Caffeine 本地缓存验证结果、聚合 10ms 内请求批量统一鉴权、热点 Token 特殊处理
- **定位**：适合多语言混合架构（网关统一拦截，下游不限语言）；压测平均延时 8ms、CPU 25%、安全等级 ★★★☆
- **与 Sa-Token 结合**：Sa-Token 提供 `SaReactorFilter` 在网关做全局拦截 + 路由匹配权限（见 [[Sa-Token]]）

## 关联连接
- [[Token鉴权]] — 所属体系（第四种方案）
- [[Sa-Token]] — 可落地的网关拦截框架
- [[microservices]] — 微服务架构
- [[摘要-微服务token鉴权7种方案]] — 来源
