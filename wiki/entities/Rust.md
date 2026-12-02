---
title: "Rust"
type: entity
tags: [编程语言, 系统编程, 内存安全, 零成本抽象, 编译型]
sources: [raw/09-archive/SpringBoot3.2 + jdk21 + GraalVM上手体验.md, raw/09-archive/2026-10-28 - Cloudflare正式开源Nginx替代品：Pingora.md]
last_updated: 2026-12-01
---

## 定义

Rust 是一门系统编程语言，以零成本抽象和内存安全（所有权机制）为核心特性，无需垃圾回收即可保证内存安全，性能极高。定位是"C/C++ 的性能 + Java 级别的安全性"：编译成原生机器码、无虚拟机、无 GC、无运行时。

## 关键信息

- **内存安全**：通过所有权（Ownership）和借用检查器在编译期保证内存安全，无需 GC
- **零成本抽象**：高层抽象不带来运行时开销，但代价是编译时间极长
- **Web 性能**：使用 [[ActixWeb]] 框架，空闲内存约 3MB，压测约 6MB，吞吐约 9163 req/s
- **编译时间**：编译速度慢是主要痛点（实际项目编译可达数分钟）
- **对比 [[Java]] / [[Golang]]**：性能最高、内存最低，但学习曲线陡峭、编译慢
- **生态**：Web 框架有 Actix-web、Axum、Rocket；包管理器为 cargo

### 核心概念（Java 开发者视角）

- **所有权（Ownership）**：每个值同时只有一个 owner，owner 离开作用域即释放内存（类似 C++ RAII 但由编译器强制），取代 GC
- **借用与生命周期（Borrowing / Lifetime）**：`&x` 只读借用、`&mut x` 可写借用；同一时刻「多个只读」或「单个可写」二选一，从语言层面消灭数据竞争，因此有 "Fearless Concurrency"
- **无 null、无异常**：`Option<T>` 表达可空（≈ Java `Optional`，但强制处理）、`Result<T, E>` 表达错误（≈ 受检异常，但强制处理），`NullPointerException` 被语言层面堵死
- **trait**：≈ Java interface，但可为零成本分发做单态化；泛型编译期展开，不像 Java 泛型擦除
- **学习成本**：语法近 Java/C++，真正的门槛是借用检查器——第一次写代码就会被编译器拦下几十次

### 基础设施案例：Pingora（来源：[[摘要-cloudflare开源pingora]]）
- [[Cloudflare]] 用 Rust 写了异步多线程代理框架 [[Pingora]]，2022 年起替代 [[Nginx]]，每秒处理超 4000 万请求
- 能提供的特性高度依赖 Rust 语言能力：**零停机优雅重启**、filters/callbacks 深度定制、可观测性集成
- 官方对 Rust 的定位值得注意：内存安全的价值不只是"防 Bug"，而是**为高风险的动态能力提供执行边界**——用类 Wireshark 的过滤语言写防火墙规则、让数百万用户跑任意 JavaScript、即时重写 HTML 响应
- 反面视角：[[章亦春]] 认为用 Rust 写解释型网关是退步（抽象层次之争，非性能之争）

### AI 时代的基础设施语言（2026-12 归纳）

AI 工具共同体几乎集体选了 Rust，原因是三者叠加：**启动快（无 VM 预热）、内存小（无 GC 抖动）、能长跑不出事（编译期内存安全）**——正好对应"CLI 工具被 Agent 反复秒级拉起"的使用方式。

| 领域 | 代表项目（知识库页面） | Rust 带来的价值 |
|---|---|---|
| Python 工具链 | [[uv]]、[[Ruff]]（均为 [[Astral]] 出品） | 让 pip/lint 从"等几分钟"变成"秒级"，Python 生态最大痛点 |
| 搜索 | [[Ripgrep]] | SIMD 加速，数万文件全文搜索约 200ms，是 [[ClaudeCode]] Grep 的底层 |
| 网络基础设施 | [[Pingora]] | 替代 [[Nginx]]，每秒 4000 万请求，零停机重启 |
| 存储 | [[RustFS]] | 无 GC 对象存储，[[MinIO]] 的国产替代 |
| 终端与 CLI | [[WezTerm]]、[[Yazi]]、[[Kaku]] | 终端/文件管理器的性能与渲染下限由 Rust 保证 |
| 桌面应用 | [[Tauri]]（[[marka]] 基于它） | 用系统 WebView + Rust 壳，体积比 Electron 小几十倍 |
| AI 中间件 | [[DeepSeekRecipe]]、[[oh-my-pi]] | API 协议互转与高性能编解码 |

### 学习建议

- 不为用 AI 工具而学：[[uv]]、[[Ripgrep]]、[[Tauri]] 应用直接当黑盒用即可
- 真要学，从官方书《The Rust Programming Language》所有权与借用两章开始，别一上手写项目
- 心智对照：`try-with-resources` ≈ `Drop`、`Optional` ≈ `Option`、`@ThreadSafe` 注解 ≈ `Send`/`Sync` trait

## 关联连接

- [[ActixWeb]]
- [[Pingora]] — Rust 异步多线程代理框架（Cloudflare 生产案例）
- [[Nginx]] — Pingora 的替代对象
- [[Cloudflare]] — Pingora 出品方
- [[Golang]]
- [[Java]]
- [[GraalVM]]
- [[摘要-springboot3.2-graalvm上手]]
- [[marka]] — 使用 Rust 构建的 Markdown 编辑器
- [[摘要-cloudflare开源pingora]] — 来源（Pingora 案例）
- [[uv]] / [[Ruff]] / [[Astral]] — Rust 重写 Python 工具链的代表
- [[Ripgrep]] — Rust 写的搜索工具
- [[RustFS]] / [[Tauri]] / [[WezTerm]] / [[Yazi]] — Rust 生态应用案例
- [[摘要-kaku-ai-terminal]] / [[摘要-markamd-rust-markdown-ai]] / [[摘要-rustfs-ga正式版]] — 应用来源
