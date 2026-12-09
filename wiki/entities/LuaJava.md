---
title: "LuaJava"
type: entity
tags: [Java, Lua, 互操作, 接口库]
sources: [raw/01-articles/2026-12-05 - Java 和 Lua 的完美结合：实现 Java 程序的动态扩展和脚本自动升级.md]
last_updated: 2026-12-08
---

## 定义

LuaJava（jnlua）是一个 Java 实现的 Lua 接口库，允许在 Lua 脚本中访问 Java 对象、类与方法，是 Java 与 Lua 双向互操作中「Lua 调用 Java」一侧的实现。

## 关键信息

- **Maven 引入**：`com.naef.jnlua:jnlua:0.9.0`
- **核心对象**：`LuaState`，通过 `JNLuaUtil.newState()` 创建，`openLibs()` 打开标准库
- **访问 Java 对象**：`luaState.pushJavaObject(obj)` 将 Java 对象压入 Lua 栈 → `setGlobal` 绑定为全局变量 → Lua 中用冒号语法 `obj:method(args)` 调用
- **访问 Java 类**：`luaState.pushJavaClass(Hello.class)` 将类压栈 → 绑定全局变量 → Lua 中调用静态方法 `Hello.sayHello('World')`
- **与 LuaJ 的分工**：LuaJ 负责「Java 中调用 Lua」（`LuaValue`/`LuaFunction`），LuaJava 负责「Lua 中调用 Java」（`LuaState`/`pushJavaObject`），两者互补，配合实现完整的双向互操作
- **适用场景**：把 Java 的成熟生态（IO、网络、数据库）暴露给 Lua 脚本，让脚本复用 Java 能力，弥补 Lua 在系统级能力上的不足

## 关联连接
- [[LuaJ]] — Java 侧调用 Lua 的对应方案
- Lua — 被桥接的脚本语言
- [[Java]] — 被调用的宿主语言
- [[摘要-java-lua-动态扩展与脚本升级]] — 来源
- [[小哈]] — 来源作者
