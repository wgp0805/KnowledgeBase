---
title: "T3Code"
type: entity
tags: [工具, CLI, 桌面应用, 安装配置]
sources: []
last_updated: 2026-12-09
---

## 定义
T3 Code（Beta）是 T3 团队推出的 AI 编码桌面应用，基于 Electron，内置 CLI Agent 运行时（`.t3/runtime`），支持本地项目协作、多 Agent 编排与浏览器预览。形态类似 [[AionUi]]、[[Orca]] 等统一多 Agent 桌面工具，但更聚焦于单一 T3 CLI 后端的深度集成。

## 安装目录结构（Windows，2026-12-09 实测）
双击安装后默认落在 C 盘用户目录，分为四块：

| 用途 | 默认路径 | 说明 |
| --- | --- | --- |
| 程序本体 | `C:\Users\<用户>\AppData\Local\Programs\t3code\` | Electron 安装包主体（约 320 MB+，含 `resources.pak`、`server.asar` 等） |
| 主数据目录 | `C:\Users\<用户>\.t3\` | 含 `userdata/`（配置、密钥、会话 SQLite）、`caches/`、`worktrees/`、`bin/` 等 |
| Electron 缓存 | `C:\Users\<用户>\AppData\Roaming\t3code-v2\` | Chromium 标准 Cache/GPUCache/IndexedDB 等，体积很小 |
| 更新器缓存 | `C:\Users\<用户>\AppData\Local\t3code-updater\` | 存放 `installer.exe`，可达约 390 MB，更新完成后可清理 |

## 数据目录迁移（官方支持）
程序内置配置明确支持 `T3CODE_HOME` 环境变量：
> `getOrElse(normalizeConfiguredBaseDir(input.t3Home), () => input.joinPath(input.homeDirectory, ".t3"))`

即：设置该变量则以变量值为数据根目录，未设置才回退到 `$HOME/.t3`。默认主目录为 `~/.t3`。

**迁移步骤：**
1. 完全退出 T3 Code
2. 把 `C:\Users\<用户>\.t3` 整个目录**移动**到目标位置（如 `D:\T3Code\.t3`）
3. 新增 Windows 用户环境变量（系统属性 → 环境变量 → 用户变量）：
   - 变量名：`T3CODE_HOME`
   - 变量值：`D:\T3Code\.t3`
4. 重新打开 T3 Code，配置、会话、密钥等从新位置读取

注意：程序本体位置（Electron 的 per-user 安装目录）**无官方环境变量可改**，移动 exe 目录后更新器可能写回默认路径；占空间最大的更新器缓存属于临时文件，可直接删除释放空间。

## 相关环境变量（从 app.asar 提取）
- `T3CODE_HOME` — 主数据根目录（等同 CLI 的 `--base-dir`）
- `T3CODE_INSTALL_DIR` — 安装目录（内部使用）
- `T3CODE_CLI_PATH`、`T3CODE_DESKTOP_CLI_LAUNCHER` — CLI 入口路径
- `T3CODE_DISABLE_AUTO_UPDATE` — 禁用自动更新
- `T3CODE_NO_BROWSER` — 禁用内置浏览器
- `T3CODE_PORT`、`T3CODE_HOST` — 服务监听配置

## 关联连接
- [[ClaudeCode]] — 同类 CLI 编码 Agent，平台定位对照
- [[Codex]] — 同类 CLI 编码 Agent
- [[OpenCode]] — 开源编码 Agent 对照
- [[AionUi]] — 统一多 Agent 桌面 UI，同为桌面形态
- [[WorkBuddy]] — 同类桌面 AI 工作台
- [[摘要-多agent统一UI工具]] — 多 Agent 桌面工具来源页
