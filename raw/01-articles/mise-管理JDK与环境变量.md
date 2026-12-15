# mise 管理 JDK 与环境变量（JAVA_HOME）配置指南

> 环境：Windows 11 / mise 2026.10.12 windows-x64 / Temurin JDK 8、17、21
>
> 本文回答三个问题：
> 1. 配置完环境变量要不要重启电脑？
> 2. 用 mise 管理 JDK 后，再手动配环境变量会不会冲突？
> 3. 怎样让系统 `JAVA_HOME` 跟着 mise 的版本切换自动走？

---

## 目录

- [1. 结论先行](#1-结论先行)
- [2. 改完环境变量要重启电脑吗](#2-改完环境变量要重启电脑吗)
- [3. mise 与手动环境变量会冲突吗](#3-mise-与手动环境变量会冲突吗)
- [4. 诊断：三组值必须一致](#4-诊断三组值必须一致)
- [5. mise 目录结构详解](#5-mise-目录结构详解)
- [6. shims（路由）与 global（指针）的关系](#6-shims路由与-global指针的关系)
- [7. 推荐配置：JAVA_HOME 指向 global](#7-推荐配置java_home-指向-global)
- [8. 全局切换 vs 项目切换（-g 的用法）](#8-全局切换-vs-项目切换-g-的用法)
- [9. 常见坑](#9-常见坑)
- [10. 速查表](#10-速查表)

---

## 1. 结论先行

| 问题 | 结论 |
|---|---|
| 改完环境变量要重启电脑吗 | **不用**，重开终端 / IDE 即可；极端情况注销重登录 |
| mise 与手动环境变量冲突吗 | **不会互相破坏**，但会产生“`java` 是 A 版本、`JAVA_HOME` 是 B 版本”的隐性不一致 |
| 怎样让 JAVA_HOME 跟随 mise 切换 | 把 `JAVA_HOME` 指向 mise 自动维护的 `installs\<tool>\global` Junction |

核心一句话：

> **`JAVA_HOME` 指向 `global`，`mise use -g` 一动，指针跟着动，环境变量就跟着动。**

---

## 2. 改完环境变量要重启电脑吗

环境变量在**进程启动时**被复制进进程环境块，之后不会自动更新。所以：

- 已经打开的终端、IDE、资源管理器，仍然使用旧环境；
- 新启动的进程才会读到新值。

| 操作 | 适用场景 |
|---|---|
| 关掉并重新打开终端（cmd / PowerShell / Git Bash） | 通常就够了 |
| 重启 IDE（VS Code、IDEA） | IDE 内的终端和构建工具要重开 |
| 重启 explorer.exe，或注销重登录 | 新开终端仍读不到旧值（从 explorer 继承了旧环境） |
| 重启电脑 | 基本不需要 |

几个要点：

- **GUI 修改**（系统属性 → 环境变量）不会通知已运行的程序；
- **`setx` 命令**会广播 `WM_SETTINGCHANGE`，但同样只影响之后启动的进程；
- **用户变量覆盖系统变量**：同名时用户级优先；
- **验证**：新开 cmd 执行 `echo %JAVA_HOME%`，PowerShell 用 `$env:JAVA_HOME`。

---

## 3. mise 与手动环境变量会冲突吗

不会“互相破坏”，但有两个变量会打架：

| 变量 | 谁说了算 | 冲突表现 |
|---|---|---|
| `PATH` | 谁排在前面谁赢 | mise 没生效，`java -version` 还是系统那个 |
| `JAVA_HOME` | 系统环境变量写死 | `java` 是 21，Maven/Gradle/IDE 却用 17 |

mise 的工作方式是**在 shell 层动态修改 PATH**：

- **shims 模式**：PATH 里放 `shims` 目录，`java.exe` 是一个转发器，运行时按当前目录的配置选版本；
- **activate 模式**：shell hook 在每次提示符刷新时重算 PATH，把对应版本的 `bin` 插到最前面。

mise **不会自动改 `JAVA_HOME`**，除非插件带 `exec-env`（asdf 系 java 插件会输出 `JAVA_HOME`，且只在 activate / `mise exec` 时生效）。所以：

- shims 模式：`JAVA_HOME` 完全依赖系统变量；
- activate 模式：shell 内 `JAVA_HOME` 会被 mise 覆盖成真实路径，但 GUI 程序仍读系统变量。

### 最典型的冲突场景

```
系统 JAVA_HOME = ...\installs\java\17
项目 mise.toml 里 java = "21"

在项目目录：
  java -version     → 21   （shims 按项目配置解析）
  mvn -version      → 17   （Maven 读 JAVA_HOME）
```

---

## 4. 诊断：三组值必须一致

```powershell
# 1. mise 是否健康、java 装没装
mise doctor
mise ls java

# 2. 三组值对比
mise which java            # mise 认为的 java 可执行文件
(Get-Command java).Source  # shell 实际命中的 java
mise where java            # mise 的 JDK 根目录
$env:JAVA_HOME             # 当前 shell 的 JAVA_HOME

# 3. 看 PATH 里谁在前
$env:PATH -split ';' | Select-String -Pattern 'java|mise'
```

判断标准：

- `mise which java` ≠ `(Get-Command java).Source` → **PATH 顺序被系统变量抢了**；
- `mise where java` ≠ `$env:JAVA_HOME` → **JAVA_HOME 不一致**，Maven/Gradle 会用错版本。

---

## 5. mise 目录结构详解

以本机 `D:\java\mise-software`（`MISE_DATA_DIR`）为例：

```text
D:\java\mise-software\                 ← data 目录：mise 的“仓库”
├── downloads\                         ← 下载的安装包缓存（可清）
├── installs\                          ← 所有工具的真实安装位置
│   ├── java\
│   │   ├── 17.0.20+101\               ← 真实 JDK 目录（精确版本）
│   │   ├── 21.0.5+11.0.LTS\           ← 真实 JDK 目录
│   │   ├── temurin-8.0.422+5\         ← 真实 JDK 目录
│   │   ├── 17        → 17.0.20+101    ← 大版本别名（固定）
│   │   ├── 17.0      → 17.0.20+101    ← 大版本别名（固定）
│   │   ├── 21        → 21.0.5+11.0.LTS
│   │   ├── 21.0      → 21.0.5+11.0.LTS
│   │   ├── temurin-8 → temurin-8.0.422+5
│   │   ├── global    → 17.0.20+101    ← 当前全局版本（mise 自动维护）
│   │   └── latest    → 21.0.5+11.0.LTS← 最新安装的版本（≠ 当前使用）
│   ├── maven\
│   ├── node\
│   ├── python\
│   └── rust\
├── plugins\                           ← asdf/vfox 插件源码
└── shims\                             ← 命令转发器（java.exe、mvn.exe…）

%USERPROFILE%\.config\mise\
└── config.toml                        ← 全局配置：java="17"、maven="3.8.8"…

%USERPROFILE%\.local\state\mise\        ← 内部状态（版本检查时间戳、锁）
```

| 路径 | 一句话记忆 | 关键点 |
|---|---|---|
| `data\` | **仓库根** | 所有东西都装在这，`mise doctor` 的 `dirs.data` |
| `installs\<tool>\<精确版本>\` | **真实文件** | 如 `17.0.20+101`，是货真价实的 JDK 目录，不是链接 |
| `installs\<tool>\17`、`21` | **大版本别名** | 指向该大版本的具体版本；**切版本时不会变**（`17` 永远是 17） |
| `installs\<tool>\global` | **当前全局指针** | `mise use -g` 时由 mise 自动更新，所以 `JAVA_HOME` 指它就能跟随 |
| `installs\<tool>\latest` | **最新安装** | `mise install` 新版本时更新，**和“当前用哪个”无关**，别当 current 用 |
| `shims\` | **路由层** | 每个命令一个小 exe，执行时问 mise“当前目录该用哪个版本”，再转发到真实文件 |
| `config\config.toml` | **全局声明** | 写 `java = "17"`，决定默认版本 |
| `state\`、`downloads\` | **内部/缓存** | 不用管，可清理 |

### 为什么 PATH 里放的是 shims 而不是 installs 路径

因为 shims 是**动态路由**：同一台机器上，项目 A 用 17、项目 B 用 21，`java` 命令会按当前目录的 `mise.toml` 自动选版本。如果 PATH 直接写死 `installs\java\17\bin`，就锁死 17 了。

---

## 6. shims（路由）与 global（指针）的关系

一句话：**两者是两条互不依赖的链路，只是最终指向同一个真实目录，靠 `mise use -g` 这条命令同时更新两者来保持同步。**

```text
【命令链路】你输入 java
        │
        ▼
PATH 命中  shims\java.exe            ← 路由（固定转发器）
        │  运行时问 mise：当前目录该用哪个版本？
        ▼
mise 读 config.toml / mise.toml       ← 解析依据是“配置”，不是 global
        │  解析出 17.0.20+101
        ▼
installs\java\17.0.20+101\bin\java.exe   ← 真实文件

【环境变量链路】某个程序读 JAVA_HOME
        │
        ▼
JAVA_HOME = installs\java\global      ← 指针（Junction）
        │  文件系统直接解析
        ▼
installs\java\17.0.20+101             ← 同一个真实目录
```

注意：**shims 解析时根本不看 `global`**；`global` 也不参与 `java` 命令的查找。它们是平行的。

| 维度 | shims（路由） | global（指针） |
|---|---|---|
| 解决什么 | 命令名 → 可执行文件 | 环境变量 → JDK 根目录 |
| 谁在用 | shell / 命令行 | `JAVA_HOME`、Maven、Gradle、IDE |
| 解析依据 | mise 配置（`config.toml` / `mise.toml`） | `mise use -g` 写入的 Junction |
| 在 PATH 里吗 | **是** | **否** |
| 切版本时 | shim 本身**不变**，运行时动态查 | Junction **被 mise 改写** |
| 粒度 | 目录级（项目可覆盖） | 全局级（只有一个） |
| 最终指向 | `installs\java\<版本>\bin\java.exe` | `installs\java\<精确版本>` |

### 为什么必须有两个

- **只有 shims**：`java` 命令能按项目切，但 `JAVA_HOME` 没有稳定路径可指——shims 目录里只有转发器，没有 `lib/`、`include/`，不是合法 JDK 根；
- **只有 global**：`JAVA_HOME` 稳定了，但 PATH 里放 `global\bin` 就把版本锁死成全局那个，项目级切换失效；
- **两个一起**：shims 负责“命令的动态性”，global 负责“环境变量的稳定性”，互补。

### 记忆点

> **shims 看配置，global 看 `use -g`；两者不互相读，靠同一条命令同步。**

由此推出两个坑：

1. **手动改 `config.toml` 而不跑 `mise use -g`**：shims 按新配置解析（命令变了），但 `global` 没更新（`JAVA_HOME` 没变）→ 不一致；
2. **手动改 `global` Junction**：`JAVA_HOME` 变了，但 shims 仍按配置解析 → 也不一致。

正确姿势只有一个：**切版本永远用 `mise use -g`**。

---

## 7. 推荐配置：JAVA_HOME 指向 global

### 设置

```powershell
# 用户级（不需要管理员，推荐）
setx JAVA_HOME "D:\java\mise-software\installs\java\global"

# 机器级（需要管理员；服务/SYSTEM 账户也要跟随才需要）
setx /M JAVA_HOME "D:\java\mise-software\installs\java\global"
```

> 用户级会覆盖机器级同名变量，所以普通开发场景只设用户级即可。

### 验证

```powershell
# 切到 21
mise use -g java@21

# 通过 JAVA_HOME 执行，应输出 21
& "$env:JAVA_HOME\bin\java.exe" -version

# 切回 17
mise use -g java@17
& "$env:JAVA_HOME\bin\java.exe" -version
```

实测结果：

| 操作 | `global` 指向 | `JAVA_HOME\bin\java.exe` |
|---|---|---|
| `mise use -g java@21` | `21.0.5+11.0.LTS` | **21.0.5** |
| `mise use -g java@17` | `17.0.20+101` | **17.0.20.1** |

### 为什么不用 latest

`latest` 指向“最新安装的版本”，不是“当前使用的版本”。切到 17 时 `latest` 仍然是 21，`JAVA_HOME` 指向它就会错。

---

## 8. 全局切换 vs 项目切换（-g 的用法）

| 命令 | 写到哪里 | 生效范围 | 更新 `global`？ | `JAVA_HOME` 跟随？ |
|---|---|---|---|---|
| `mise use java@21` | 当前目录的 `mise.toml` | 当前目录及子目录 | ❌ 否 | ❌ 否 |
| `mise use -g java@21` | `%USERPROFILE%\.config\mise\config.toml` | 全局 | ✅ 是 | ✅ 是 |

### 关键差异

项目级 `mise use java@21` **不会**改 `JAVA_HOME`：

```text
在项目目录里：
  java -version        → 21   （shims 按项目 mise.toml 解析）
  echo %JAVA_HOME%     → 仍是 global → 17
  mvn -version         → 用 17  （Maven 读 JAVA_HOME）
```

### 项目内需要不同 JDK 时的正确做法

1. **全局切**：`mise use -g java@21`（简单，但牺牲项目隔离）；
2. **项目内显式指定 JDK**（推荐）：
   - Maven：项目下建 `.mvn/jvm.config`，或设 `MAVEN_OPTS` 指向目标 JDK；
   - Gradle：`gradle.properties` 里写 `org.gradle.java.home=D:/java/mise-software/installs/java/21`；
   - IDE：Project Structure 里单独选 SDK。

### 口诀

> **`-g` = 全局 = 连 `JAVA_HOME` 一起动；不带 `-g` = 只动当前目录的 `java` 命令，`JAVA_HOME` 不动。**

---

## 9. 常见坑

| 坑 | 现象 | 解决 |
|---|---|---|
| 把 `latest` 当 current | 切到 17 后 `JAVA_HOME` 还是 21 | 用 `global`，不用 `latest` |
| 项目级切换后 JAVA_HOME 不一致 | `java` 21、Maven 17 | 全局切，或项目内显式指定 JDK |
| 手动改 `config.toml` | 命令变了，`JAVA_HOME` 没变 | 用 `mise use -g`，别手改 |
| 已开终端不生效 | `echo %JAVA_HOME%` 还是旧值 | 重开终端 / IDE |
| PATH 同时有 `%JAVA_HOME%\bin` 和 shims | 版本命中顺序不确定 | 只保留 shims，删掉 `%JAVA_HOME%\bin` |
| 用 `mise which` 当 `JAVA_HOME` | 拿到的是 `bin\java.exe` 不是根目录 | `JAVA_HOME` 用 `mise where` 的结果或 `global` |
| 服务/SYSTEM 读不到用户变量 | 服务里 `JAVA_HOME` 为空 | 设机器级 `setx /M` |

---

## 10. 速查表

### 命令

| 命令 | 作用 |
|---|---|
| `mise ls java` | 列出已安装版本 + 来源配置 |
| `mise current java` | 当前目录生效的版本 |
| `mise which java` | 当前生效的可执行文件路径 |
| `mise where java` | 当前生效版本的安装根目录 |
| `mise use java@21` | 项目级切换（写当前目录 `mise.toml`） |
| `mise use -g java@21` | 全局切换（写全局配置，更新 `global`） |
| `mise install java@21` | 只安装，不切换 |
| `mise doctor` | 健康检查 |

### 路径

| 路径 | 含义 |
|---|---|
| `installs\<tool>\<精确版本>` | 真实安装目录 |
| `installs\<tool>\17`、`21` | 大版本别名（固定） |
| `installs\<tool>\global` | 当前全局指针（自动更新）→ `JAVA_HOME` 指它 |
| `installs\<tool>\latest` | 最新安装版本（≠ 当前使用） |
| `shims\` | 命令转发器（PATH 里放它） |
| `config\config.toml` | 全局版本声明 |

### 口诀

> **installs 是仓库，shims 是路由，global 是当前指针，latest 是最新货，17/21 是固定别名。**
>
> **shims 看配置，global 看 `use -g`；切版本永远用 `mise use -g`。**

---

*文档基于实际环境验证整理：mise 2026.10.12 windows-x64，Temurin JDK 17.0.20+101 / 21.0.5+11.0.LTS。*
