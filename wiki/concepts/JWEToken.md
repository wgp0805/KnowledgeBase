---
title: "JWEToken"
type: concept
tags: [安全, 加密令牌, JWT, 金融级]
sources: [raw/09-archive/微服务Token鉴权的7种方案.md]
last_updated: 2026-12-03
---

# JWE Token（JSON Web Encryption）

## 定义
JWE（JSON Web Encryption）是基于加密的 Token 形态，与常见的 JWT（JWS，仅签名不加密）核心区别在于对 Payload 本身加密，可防止 Token 内容被读取，达到金融级安全。适用于支付凭证、身份证号、医疗健康等敏感数据传输场景。详见 [[摘要-微服务token鉴权7种方案]]。

## 关键信息
- **与 JWT 差异**：JWT 只签名（内容可被 Base64 解码查看），JWE 对载荷加密（敏感字段不可读）
- **生成示例**：`JWEHeader` 用 `JWEAlgorithm.A256GCMKW` + `EncryptionMethod.A256GCM`；敏感字段（如 ssn）先单独加密再放 Payload；`JWEObject.encrypt(new AESEncrypter(SECRET_KEY))` 后 `serialize()`
- **适用场景**：支付凭证、身份证号传输、医疗健康数据
- **代价**：加解密开销大，压测平均延时 45ms、CPU 60%（七方案中最高之一），安全等级 ★★★★☆

## 关联连接
- [[Token鉴权]] — 所属体系
- [[JWT]] — 非加密签名 Token 的对照
- [[摘要-微服务token鉴权7种方案]] — 来源
