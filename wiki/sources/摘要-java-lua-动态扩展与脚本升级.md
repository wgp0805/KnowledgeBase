---
title: "摘要-java-lua-动态扩展与脚本升级"
type: source
tags: [来源, Java, Lua, 脚本引擎, 动态扩展, 互操作]
sources: [raw/01-articles/2026-12-05 - Java 和 Lua 的完美结合：实现 Java 程序的动态扩展和脚本自动升级.md]
last_updated: 2026-12-08
---

## 核心摘要

小哈学Java 2026-12-05 文章，介绍 Java 与 Lua 双向互操作的两种方案及其工程价值。Lua 轻量、常用于游戏与嵌入式，但不支持多线程与原生 GUI，需与 Java 结合互补。**在 Java 中使用 Lua** 借助 [[LuaJ]]（`org.luaj:luaj-jse:3.0.1`）——通过 JNI 绑定 Lua C 库，提供 `LuaValue`/`LuaFunction` 封装，可加载执行 Lua 代码、将 Lua 函数作为参数传入 Java 方法；**在 Lua 中使用 Java** 借助 [[LuaJava]]（`com.naef.jnlua:jnlua:0.9.0`）——用 `LuaState` 把 Java 对象与类压入 Lua 栈，在脚本中以冒号语法调用 Java 方法。文章据此给出两大工程能力：**动态扩展**（不停止或重编译 Java 程序，通过 `loadfile` 加载外部 Lua 脚本扩展功能、修改行为）与**脚本自动升级**（运行期循环检测新版本脚本并热加载，实现程序自动更新）。

## 关键要点
- **双向互操作分工**：LuaJ 负责 Java→Lua（`LuaValue`/`LuaFunction`），LuaJava 负责 Lua→Java（`LuaState`/`pushJavaObject`/`pushJavaClass`）
- **LuaJ 三件套**：Lua 语言编译器（编译为字节码而非 Java）、Lua 虚拟机（JNI 调 Lua C 库）、Java 桥梁类库
- **动态扩展**：`globals.loadfile("extension.lua").call()` 加载脚本 → `globals.get("函数名")` 取出 → Java 调用，无需重启
- **脚本自动升级**：循环检测 `hasNewScriptVersion()`，有新版本则重新 `loadfile` 执行，实现运行期热更新
- **互补价值**：把易变业务逻辑写成 Lua 脚本，核心逻辑留 Java，兼顾灵活性与稳定性

## 关联连接
- [[LuaJ]] — Java 侧调用 Lua 的解释器
- [[LuaJava]] — Lua 侧调用 Java 的接口库
- Lua — 被桥接的脚本语言
- [[Java]] — 宿主语言
- [[小哈]] — 作者
