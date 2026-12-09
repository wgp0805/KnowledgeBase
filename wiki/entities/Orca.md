---
title: "Orca"
type: entity
tags: [开源项目, ADE, 多Agent, 开发环境, 多模型]
sources: [raw/09-archive/2026-09-25 - GitHub 6.7万 Star，一个多 Agent 协作、手机远程指挥的开源神器！.md, raw/09-archive/2026-11-01 - 终于有桌面版了！112k Star，Claude Codex Cursor一个窗口全搞定.md, raw/09-archive/GitHub标星120K+的开源多Agent编排处理神器，就用它了，嘎嘎强！！.md]
sources: [raw/09-archive/2026-09-25 - GitHub 6.7万 Star，一个多 Agent 协作、手机远程指挥的开源神器！.md, raw/09-archive/2026-11-01 - 终于有桌面版了！112k Star，Claude Codex Cursor一个窗口全搞定.md, raw/09-archive/GitHub标星120K+的开源多Agent编排处理神器，就用它了，嘎嘎强！！.md, raw/01-articles/又一个 Agent 工作台火了：统一管理 Antigravity、Codex，DeepSeek Harness 也能接入。.md]
last_updated: 2026-12-09
---

## 定义

Orca 是 Stably AI（YC 孵化）开源的 ADE（Agent Development Environment，智能体开发环境）与多模型代码工作台（GitHub `stablyai/orca`，2026-11 达 112k Star）。定位与传统 IDE 相反：AI 不是插件，干活的主力是 Agent，人负责派任务、看进度、跑完挑结果。同时它也是**代码专用的多模型调度桌面客户端**：把 Claude、OpenAI Codex、Cursor 配套模型、本地 Ollama 代码模型塞进同一个窗口，统一会话、统一文件上传、统一 API 管理。**不自带模型权重**，所有推理走用户自己的 API Key，流量不经过第三方中转服务器。

## 关键信息

### 不含模型，复用已有 Agent

无需注册 Orca 账号，直接复用本地已登录的命令行 Agent；官方具名近 30 种（Claude Code、Codex、OpenCode、Grok、Cursor CLI、GitHub Copilot CLI、Kimi、Qwen Code、MiMo Code 等）——只要能在终端跑，就能放进 Orca。

### 设置 → 代理（Agents）页与 Agent 候选来源（2026-12-09 本机核验）

中文界面的「代理」不是网络代理，而是 Agents/智能体管理页。候选列表由三层决定：Orca 内置 Agent 目录（固定 ID / 显示名 / 检测命令 / 启动命令）、当前执行主机（本机 / SSH / WSL）对 CLI 命令的检测结果，以及本地设置 `defaultTuiAgent`、`disabledTuiAgents`、`agentCmdOverrides`。停用的 Agent 仍显示但变灰，不会作为默认 Agent 启动；想让它从“已安装”消失必须卸载 CLI 或调整 PATH，而不是关开关。

本机 `profile-state.db` 核验：`defaultTuiAgent=claude`、`disabledTuiAgents=["qoder-cn"]`，所以 `Qoder CLI China` 是**已停用未卸载**，国际版 `Qoder CLI` 仍启用；默认 Agent 是 Claude。若要移除 Qoder，先把默认 Agent 改成 Codex/Claude，再在设置页关掉 `Qoder CLI` 与 `Qoder CLI China` 开关；彻底删除才处理 `C:\Users\w1217\.qoder` 与 `C:\Users\w1217\.qoder-cn`，不要在 Orca 运行时直接改数据库。

`OpenCode` 与 `OpenCode 2` 是两个 Agent 条目：前者检测 `opencode`，后者检测 `opencode2` 并以 `opencode2 --standalone` 启动。本机两个命令都指向 `D:\java\npm-global\node_modules\@opencode\cli\bin\opencode.exe`，`--version` 均为 `opencode v2.5.0`，因此实际是一个 CLI 的两个入口，不是两个独立程序。详见 [[orca-worktree多agent记忆与同步]] 第八节。

### 多模型一键切换

同一对话窗口，上一句用 Claude 读大仓库架构，下一句直接切 Codex 做函数补全，再切别的模型做 review。对话历史、粘贴的代码、上传的文件全部保留。原生针对代码场景优化：支持一次性批量上传多个源码文件/文件夹，自动识别代码语言，不会把代码当成普通文本乱压缩。

### 原生代码库导入

直接选择本地项目文件夹导入，自动过滤 `.git`、`node_modules`、`dist`、编译产物；可手动勾选参与对话的文件（如只选 controller、service 层），精准控制上下文。

### 代码会话管理（workspace 工作区）

按项目分组保存对话、上传文件、模型配置，换项目直接切工作区，不用手动清理历史。

### 输出侧代码块优化

支持一键复制单块代码、一键复制全部代码；可单独选中某段代码追问（优化、加注释、找 bug、改成异步版本）。

### 并行 Worktree（ADE 核心特性）

同一需求派给多个 Agent，各自独立目录 + 独立分支，跑完并排看 diff 挑一份合并，其余丢弃。

### 其他功能

- WebGL 无限分屏终端（重启保留回滚记录、完成通知）
- Design Mode（内置 Chromium，点选页面元素把 HTML/CSS/截图一起发给 Agent）
- Diff 行级批注
- GitHub 与 Linear 集成（从任务一键开 worktree）
- SSH 远程 Worktree（断线重连 + 端口转发）
- 多账号用量与限流重置时间管理
- 手机端：iOS/Android App 与桌面配对，Agent 完成后推送通知

### Orca CLI

建 worktree、打快照、点界面均可脚本化，Agent 可反向驱动 Orca 接入自动化。

### 成本提示

Orca 本身免费，但 token 消耗按 Agent 数量算，5 个 Agent 并行就是 5 份消耗；模型调用费用仍是各服务商账单。

### 短板

- 没有自动写入本地文件的能力，所有代码输出都要手动复制
- 没有内置 diff 预览，改完代码只能自己对比
- 对超大仓库（几十万行）导入后手动筛选文件仍耗时，没有智能自动摘要筛选
- 社区更新节奏不算爆炸，新功能迭代偏慢

### 与 Cursor 的关系

互补而非替代——Cursor 深度嵌入 IDE、自动读取当前打开文件；Orca 是独立桌面工作台，适合批量喂文件做架构分析与大规模重构。

### 安装

```bash
brew install --cask stablyai/orca/orca   # Mac
# Windows/Linux 走 onorca.dev 或 GitHub Releases
# 或源码：git clone + pnpm install + pnpm dev，打包 pnpm build
```

技术栈：Tauri + 前端，内存占用低于开一堆浏览器标签。Key 保存在本地配置文件，不上传 Orca 服务器。

### 适用场景

✅ 一次性读整个仓库梳理架构 / 批量重构一批文件 / 对比不同模型输出 / 接入本地 Ollama 离线跑代码任务

❌ 替代 IDE 内实时补全 / 实时联动 IDE 自动改文件 / 追求完全免费

### 编排层定位与风险（2026-11-19 冰河测评，详见 [[摘要-orca多agent编排桌面应用]]）
- **定位再确认**：不是 IDE 也不是项目管理工具，而是"**Agent 会话编排层**"——不生产模型、不替代惯用 Agent，把多个编码 Agent（Claude Code、Codex CLI、OpenCode、Cursor CLI 等）的会话、工作目录和审查动作收进一个桌面应用；GitHub 标星 120K+，创始团队有 Chrome 和 Uber 背景
- **自动 worktree 是多 Agent 并行的前提**：新建 Agent 自动创建独立 git worktree、删除 Agent 自动清理，把"并行"从手工维护操作变成新建会话的默认行为；激进用法——同一提示交给 5 个 Agent 各自在独立 worktree 跑，结果并排比较选最优合并；worktree 共享 git 对象库，磁盘不会因多开迅速膨胀
- **review 揉进同一界面**：diff 旁直接高亮、写意见、发送给 Agent（减少"看 diff→切聊天窗→等改完→再看 diff"的切换）；Markdown 编辑器实时预览 + 文档批注，多处修改意见打包发 Agent 统一处理
- **会话可找回**：所有 Agent 会话存档（对话/diff/改过的文件）支持关键词搜索，旧会话拖回终端继续聊；终端重启后滚动缓冲保留（翻过的报错不用重跑命令复现）
- **移动端协作闭环**：iOS "Orca IDE" / Android APK 连本机 Agent，通勤路上 review diff、标两处要改的发回去、approve、给下一步指令——到家第二轮可能已完成
- **零碎但实用**：内嵌 Chromium（Agent 跑交互测试/抓 DOM/端到端）；每个 worktree 可挂 iOS/Android 模拟器；Claude Code 限流一键切账号不断上下文（需自备多账号）；SSH 远程跑 Agent（自动重连 + 端口转发）；应用内开 GitHub/Linear 的 PR/Issue；Orca CLI 命令（`orca worktree create`/`snapshot`/`click`/`fill`）可写进脚本
- **诚实的风险提示**：仓库开放 issue 达 **4.6K 条**——功能迭代快但坑不少，应视为快速演进中的工具而非稳定基础设施；只偶发用 Agent 的人没必要装

### Bot 群组：多 Agent 同群调度（2026-12-07，沉默王二，详见 [[摘要-orca-bot群组工作台]]）
在既有「单 Agent 会话编排」之上，Orca 新增 **Bot 群组** 协作形态：把多个 Bot 拉进同一群组，共享会话与任务面板，由统筹 Bot 自行拆解任务、派发、回收，看板实时展示进度。
- **群组协作**：多 Bot 共享会话与任务面板，统筹 Bot 拆解派发、各 Bot 各司其职；看板分"需要你/等待中/已关闭"三区，顶部"暂无事项需要你"即表示流程自动推进
- **多 Agent 跨工具混跑**：实测视频创作群组里统筹/生图/写稿/生成视频/出片五个 Bot 分别跑在 Antigravity、Codex、Pi 三种不同 Agent 工具上，同群协调
- **统一接入**：主流 Agent 用 dialect 适配器拿结构化信息（消息/工具调用/子代理进度/审批），小众/SSH/WSL 工具用 node-pty 伪终端兜底；Bot 人设存 `SOUL.md`、记忆存 `MEMORY.md`，群组聊天记录与派发记录存本地 SQLite
- **交互增强**：GUI 与终端互切、Diff 卡片、Steer 插话、Rewind 重发、`/fork` `/btw` 支线、内置浏览器 Design Mode（点选页面元素填 HTML/CSS 发 Agent）；底部状态栏显示各 Agent 订阅剩余额度与重置倒计时
- **定位再确认**：Orca 只做调度这一件事，复用用户现有 Agent 订阅，把多 Agent 协作放进一个工作台，无需在多个 Agent 间来回切换

### 会话记录存储位置与查看方式（2026-12-09 本机核验）

Orca 的会话记录**主要存在本地**，不在云端（当前本机环境变量 `ORCA_USER_DATA_PATH` 指向本地用户数据目录）。应用本身是"会话编排层"，底层仍复用 Claude Code / Codex CLI 的原始日志，再把会话、消息与 diff 统一呈现出来。

| 层面 | 路径 / 表 | 内容与作用 |
|---|---|---|
| 用户数据目录 | `C:\Users\w1217\AppData\Roaming\orca`（`ORCA_USER_DATA_PATH`） | Orca 会话与临时数据主目录 |
| 会话与消息库 | `agent-session-domain.db` | `agent_session_records`（会话元数据：sessionId、工作区路径、provider 等）+ `journal_items`（消息正文：`message` user/assistant/reasoning、`tool-call`、`turn`、`diff`、`status`；正文在 `payload_json` 的 `body.blocks[].text`） |
| 多 Bot 调度库 | `orchestration.db` | 多 bot / 远程调度相关的消息与任务记录 |
| 临时草稿 | `chat-scratch\<会话目录>\` | 当前会话的临时草稿，本次核验时 4 个目录均为空 |
| 恢复元数据 | `agent-session-recovery.json` / `agent-session-recovery-automatic.json` | 会话恢复配置条目，本次核验时为空 |
| hook 配置 | `C:\Users\w1217\.orca\agent-hooks\` | 各 Agent 的 hook 脚本（见上节"自定义 Agent 命令"） |
| Codex 原始日志 | `C:\Users\w1217\.codex\sessions\` | provider = codex 的会话原始 JSONL（Orca 读取这些日志再呈现） |
| Claude 原始日志 | `C:\Users\w1217\.claude\projects\` | provider = claude 的会话原始日志 |

本次核验：`agent_session_records` 共 **15 条会话**，`journal_items` 共 **389 条条目**（涉及 4 个会话），其中 `message/assistant` 93 条、`message/user` 18 条、`message/reasoning` 100 条。

**三种查看方式**

1. **应用内（最常用）**：打开 Orca 左侧会话列表，历史对话按**工作区**分组，点进去即可查看；侧边栏的会话行绑定具体工作区（目录 + 分支 + 会话上下文），可复用已有 worktree。
2. **SQLite 客户端**：用 DB Browser for SQLite 等打开 `agent-session-domain.db`，查询 `journal_items`；注意同目录的 `-wal` 文件，读取时会自动合并最新内容。
3. **命令行只读查询**：Python `sqlite3` 以 `file:...?mode=ro` 打开数据库，直接从 `payload_json` 的 `body.blocks[].text` 提取正文（可按 session_id 过滤），适合导出为 Markdown / 文本。

> 关键区分：Orca 自己的 `agent-session-domain.db` 存**统一呈现层**的会话/消息；Codex / Claude 各自的 `~/.codex/sessions/` 与 `~/.claude/projects/` 才是**底层 CLI 原始日志**。要找"之前那段对话"，优先在 Orca 应用内按工作区找；要程序化导出，再查数据库。

## 关联连接
- [[agent-development-environment]] — 所属品类概念
- [[Worktree]] — 并行协作的隔离机制
- [[multi-agent-collaboration]] — 多 Agent 协作模式
- [[ClaudeCode]] — 可接入的 Agent
- [[Codex]] — 可接入的 Agent
- [[Cursor]] — 互补的 IDE 内嵌工具
- [[Ollama]] — 本地模型接入
- [[Tauri]] — 桌面端技术栈（待建）
- [[摘要-orca-ade多agent协作]] — 早期来源
- [[摘要-orca-多模型桌面工作台]] — 最新来源
- [[摘要-orca多agent编排桌面应用]] — 2026-11-19 来源（编排层定位 / 自动 worktree / diff 批注 / 会话存档 / 4.6K issue 风险提示）
- [[摘要-orca-bot群组工作台]] — 2026-12-07 来源（Bot 群组多 Agent 同群调度 / 跨工具混跑 / 统一接入）
- [[AgentTeams]] — Bot 群组协作与任务板机制相关概念
- [[orca-worktree多agent记忆与同步]] — 本页场景的实操综合：追加 Agent / 记忆共享边界 / worktree 变更合并 / Chat 与工作区绑定 / 同窗多 Agent 派活 / 移动端异地连接 / 代理页与 Agent 候选机制
- [[多Agent共享记忆]] — 对照：Orca 的会话存档是"各自存档、可搜索找回"，不会自动灌进另一个 Agent 的上下文
- [[程序员追风]] — 早期来源作者
- [[我是程序汪]] — 最新来源作者
- [[冰河]] — 2026-11-19 来源作者
