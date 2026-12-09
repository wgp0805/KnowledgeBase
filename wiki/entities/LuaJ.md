---
title: "LuaJ"
type: entity
tags: [Java, Lua, 脚本引擎, 解释器, 互操作]
sources: [raw/01-articles/2026-12-05 - Java 和 Lua 的完美结合：实现 Java 程序的动态扩展和脚本自动升级.md]
last_updated: 2026-12-08
---

## 定义

LuaJ 是一个 Java 实现的 Lua 解释器，提供 Java 与 Lua 之间的互操作桥梁。它通过 JNI 技术将 Java 和 Lua 绑定，并封装了对 Lua 数据类型与函数的访问接口，使 Java 程序能够嵌入并执行 Lua 脚本。

## 关键信息

- **实现原理**：基于 JNI 将 Java 与 Lua C 库绑定，包含三部分——Lua 语言编译器（将 Lua 代码编译为 Lua 字节码，而非翻译成 Java 代码）、Lua 虚拟机（执行字节码，通过 JNI 调用 Lua C 库）、Java 与 Lua 的桥梁类库
- **核心类**：`LuaValue`（表示 Lua 值，涵盖 nil/boolean/number/string 等基本类型与 table/function/userdata 等复杂类型）、`LuaFunction`（抽象类，封装 Lua 函数调用）
- **Maven 引入**：`org.luaj:luaj-jse:3.0.1`
- **基础用法**：`JsePlatform.standardGlobals()` 获取全局环境 → `globals.load("代码")` 编译为函数 → `call()` 执行
- **函数互传**：可将 Lua 函数作为 `LuaValue` 参数传给 Java 方法，在 Java 中调用 `luaFunction.call(...)`；也可在 Lua 全局环境注册 Java 方法供 Lua 调用，形成双向调用
- **动态扩展**：通过 `globals.loadfile("extension.lua").call()` 加载外部 Lua 脚本，在不停止或重编译 Java 程序的前提下扩展功能、修改行为；用 `globals.get("函数名")` 取出 Lua 函数并由 Java 调用
- **脚本自动升级**：在运行期循环检测新版本脚本（如比对远程服务器版本），有新版本时重新 `loadfile` 并执行，实现运行期热更新
- **设计价值**：Lua 轻量、不支持多线程与原生 GUI，与 Java 互补；把易变的业务逻辑写成 Lua 脚本，核心逻辑留在 Java，兼顾灵活性与稳定性

## 关联连接
- [[LuaJava]] — Lua 侧调用 Java 的对应方案
- Lua — 被桥接的脚本语言
- [[Java]] — 宿主语言
- [[摘要-java-lua-动态扩展与脚本升级]] — 来源
- [[小哈]] — 来源作者
