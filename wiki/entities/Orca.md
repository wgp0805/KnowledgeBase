---
title: "Orca"
type: entity
tags: [开源项目, ADE, 多Agent, 开发环境, 多模型]
sources: [raw/09-archive/2026-09-25 - GitHub 6.7万 Star，一个多 Agent 协作、手机远程指挥的开源神器！.md, raw/09-archive/2026-11-01 - 终于有桌面版了！112k Star，Claude Codex Cursor一个窗口全搞定.md, raw/09-archive/GitHub标星120K+的开源多Agent编排处理神器，就用它了，嘎嘎强！！.md, raw/01-articles/又一个 Agent 工作台火了：统一管理 Antigravity、Codex，DeepSeek Harness 也能接入。.md]
last_updated: 2026-12-08
---

## 定义

Orca 是 Stably AI（YC 孵化）开源的 ADE（Agent Development Environment，智能体开发环境）与多模型代码工作台（GitHub `stablyai/orca`，2026-11 达 112k Star）。定位与传统 IDE 相反：AI 不是插件，干活的主力是 Agent，人负责派任务、看进度、跑完挑结果。同时它也是**代码专用的多模型调度桌面客户端**：把 Claude、OpenAI Codex、Cursor 配套模型、本地 Ollama 代码模型塞进同一个窗口，统一会话、统一文件上传、统一 API 管理。**不自带模型权重**，所有推理走用户自己的 API Key，流量不经过第三方中转服务器。

## 关键信息

### 不含模型，复用已有 Agent

无需注册 Orca 账号，直接复用本地已登录的命令行 Agent；官方具名近 30 种（Claude Code、Codex、OpenCode、Grok、Cursor CLI、GitHub Copilot CLI、Kimi、Qwen Code、MiMo Code 等）——只要能在终端跑，就能放进 Orca。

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
- [[orca-worktree多agent记忆与同步]] — 本页场景的实操综合：追加 Agent / 记忆共享边界 / worktree 变更合并回主路径
- [[程序员追风]] — 早期来源作者
- [[我是程序汪]] — 最新来源作者
- [[冰河]] — 2026-11-19 来源作者
