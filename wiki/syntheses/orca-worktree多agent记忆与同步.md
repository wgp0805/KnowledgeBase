---
title: "Orca 工作区、多 Agent 协作与移动端连接"
type: synthesis
tags: [Orca, Worktree, 多Agent, Codex, Claude, Git]
sources: [raw/09-archive/2026-09-25 - GitHub 6.7万 Star，一个多 Agent 协作、手机远程指挥的开源神器！.md, raw/09-archive/2026-11-01 - 终于有桌面版了！112k Star，Claude Codex Cursor一个窗口全搞定.md, raw/09-archive/GitHub标星120K+的开源多Agent编排处理神器，就用它了，嘎嘎强！！.md]
last_updated: 2026-12-09
---

# Orca 工作区、多 Agent 协作与移动端连接

## 结论

三个连环问题的答案：**① 选定 Codex 后仍可随时添加其他 Agent**（项目/worktree 与 Agent 是多对多关系，选定的只是默认项）；**② 新建的 worktree 会话之间不共享对话记忆**，只共享 git 对象库与仓库内已提交的指令文件；**③ worktree 里的变更要先 commit、再 merge 才会落到主项目路径**，未提交的改动永远留在那个 worktree 目录里。

## 一、选定 Codex 后还能不能加其他 Agent

- **能，且这是 Orca 的核心用法**。项目（workspace）/ worktree 与 Agent 是多对多关系：同一 worktree 里可起任意多个 Agent 会话，左侧会话列表逐个切换，每个 Agent 仍跑在自己的终端环境里。选定 Codex 只是设为该工作区新建会话时的默认项，不排斥其他 Agent。
- **两条接入路径**：
  - **新建 Agent 会话时选**——「创建工作树」对话框的「代理[可选]」栏可选 Claude / Codex 等；「创建更多」打开可一次开多个、各配一个 Agent。
  - **自定义 Agent 命令**——Orca 支持 `customAgentCommand`（填一条启动命令，prompt 走 argv 或 stdin），不在内置列表里的自研 CLI Agent 也能接。
- **本机核验（2026-12-09）**：`%APPDATA%\Orca\agent-hooks\` 下已装 `claude-hook.cmd`、`codex-hook.cmd`、`copilot-hook.cmd`、`qoder-cn-hook.cmd`；Orca 内置 agent 标识含 `claude`、`codex`、`qoder`、`qoder-cn`、`qwen-code`、`gemini`、`antigravity`、`opencode`、`opencode2`、`pi`、`mimo-code`、`droid`、`grok`、`devin`、`omp`、`prime-agent`、`copilot`、`cursor`、`kimi`、`muse`、`zcode`、`dsh`、`jcode`、`kiro`、`hermes` 等。
- **两个前提**：Agent 必须是本机已装好并已登录的命令行工具（终端里能跑才出现在列表）；Orca 不自带模型和额度，token 消耗走各家订阅/API Key。
- **成本提醒**：并行 N 个 Agent 就是 N 份 token 消耗，适合"同一需求多方案竞速"或"一个写、一个 review"，无脑全开只会烧钱。

## 二、worktree 会话之间共享什么（记忆边界）

| 层面 | 是否共享 | 说明 |
|---|---|---|
| 对话上下文 | ❌ | 各会话独立上下文窗口，聊天记录、粘贴内容互不可见；Orca 不做自动对话记忆同步 |
| 工作目录实时改动 | ❌ | 各 worktree 独立目录 + 独立分支，一边未提交的修改另一边看不到 |
| git 对象库与提交历史 | ✅ | 共享同一份对象库，一边已 commit 的提交另一边 `git log` 可见；这也是 worktree 多开不迅速膨胀磁盘的原因 |
| 仓库内指令文件 | ✅（需提交） | 根目录 `AGENTS.md` / `CLAUDE.md` 等已提交文件两边都会读；同一用户的机器级配置与 Skills 也共用 |
| 被 gitignore 的文件 | ❌ | `.env` 等不会自动出现在新 worktree，合并时也不会带回来，涉及就手动复制 |
| Orca 会话存档 | ⚠️ | 各自存档、可关键词搜索找回，但不会自动灌进另一个会话 |

**核心原则**：多 Agent 协作**不靠对话记忆，靠显式交接**——写进文件（`AGENTS.md`、`docs/`、交接 markdown）、用 Orca 的 diff 批注、`orca artifacts` 共享产物，或直接给对方 Agent 发消息（`@all` / `@worktree:<id>` 寻址）。一个 Agent 记住的东西，只有在另一个**去读**时才算共享。

## 三、worktree 里的变更如何同步回主项目路径

worktree 之间不直接"传文件"，同步靠 git，是**两段式**：

| Codex 变更状态 | 主项目路径能否看到 |
|---|---|
| 未 `git add` / `git commit` | ❌ 只存在于该 worktree 目录，删掉会话即丢失 |
| 已 commit 到 worktree 分支 | ⚠️ `git log` 已可见，但文件内容未变，需 merge 才落地 |
| 已 merge 进 main | ✅ 主项目路径文件正式更新 |

**方式一：Orca 界面**——worktree 跑完后在统一界面并排看 diff，挑一份最满意的合并；在该会话的 Diff 面板确认改动后用合并入口带回主分支（按钮随版本不同，以实际界面为准）。

**方式二：命令行（一定有效）**

```powershell
# 1. 进入该 worktree 目录，让 Agent 把改动提交
git add -A
git commit -m "codex: 描述这次改动"

# 2. 回到主项目路径（仓库根目录）
git worktree list                 # 确认 worktree 对应的分支名
git merge <那个分支名>             # 把变更合并进 main

# 只看不合：
git log --oneline <分支名>
git diff main...<分支名>
```

**三个坑**

1. **未提交的改动不会同步**——worktree 各有独立目录，没 commit 的修改永远留在原处。
2. **被 gitignore 的文件不跟着走**——`.env`、本地配置不进新 worktree，反向合并也不带回，需手动处理。
3. **合并可能报冲突**——两边改同一处会出现 `<<<<<<<` 标记，按编辑文件 → `git add` → `git commit` 解决，搞砸用 `git merge --abort` 撤销；另注意 git 检不出的**语义冲突**（不同文件里的一致性契约被改得不一致，合并后运行才炸），合并前最好跑一遍测试。

## 四、新建项目后左侧为什么是两行（主分支入口 + 工作树）

Orca 导入一个新项目后，侧边栏会出现**两行**：一行是项目原有的主分支入口，一行是新建 Agent 时自动生成的 worktree。**只展示主分支 ≠ 又拉了一个新分支**，两行分工明确：

| 侧边栏行 | 实际对应 | 分支来源 | 干什么用 |
|---|---|---|---|
| `master` / `main`（带主页图标） | **原项目目录**（如 `D:\java\AIProject\allBox`） | 原本就在的主分支，未新建 | 看原项目全貌；本地未提交改动只在这里 |
| `claude工作区` 等（带 Agent 图标） | **Orca 自动创建的 worktree 目录**（如 `D:\java\OrcaWorkspaces\allBox\snapper`） | 从 `origin/<主分支>` 切出的新分支（如 `wgp0805/snapper`） | 给 Agent 隔离干活的独立目录+分支 |

### 本机实证（2026-12-09，allBox 项目）

- 原项目 `D:\java\AIProject\allBox` 停在 `master`，本地领先 `origin/master` 3 个提交、另有 **27 条未提交改动**——这些**只存在于原目录**，新工作树里看不到。
- 新工作树 `D:\java\OrcaWorkspaces\allBox\snapper` 挂分支 `wgp0805/snapper`，`merge-base` 与 `origin/master` 完全一致（`5934a24`），即**从远端主分支干净切出**，目录内 0 条未提交改动。
- 两行是「一主一工作树」的正常形态，**不会再自动创建第二个分支**；只有再次点「创建工作树 / 新建 Agent」（或打开「创建更多」）才会再拉新的 worktree 分支。
- 容器目录 `D:\java\OrcaWorkspaces\<项目名>\` 只是 worktree 的收纳夹，它本身**不是 git 仓库**（在该目录执行 `git status` 会报 `not a git repository`），要进到里面的子目录才是仓库。

### 三个易混点

1. **主分支行不是新拉的**——它就是你原来那个项目目录，Orca 只是把它展示出来。
2. **工作树行才是新分支**——从 `origin/<主分支>` 切出，不继承原目录的未提交改动（未提交改动天然留在原处，这也是第二节「实时改动不共享」的体现）。
3. **`.orca-preparing` 是临时态**——`D:\java\OrcaWorkspaces\.orca-preparing\` 下出现的 `locked` + `detached HEAD` 条目是 Orca 建区过程中的中间状态，属正常现象，不要手动动它。

## 五、顶部 Chat 标签页 vs 左侧项目工作区

顶部 `Claude Chat` 这类标签页**不是**“在当前分支新开一个裸对话框”，它可以在底部绑定一个**已有工作区/工作树**。截图中的底部绑定为：

```
知识库-codex工作区 · 工作树  wgp0805/知识库
```

这说明该 Chat 会话挂在这个工作树及其分支上，可以引用、检查、修改该目录里的文件。

| 维度 | 顶部 Chat 标签页 | 左侧项目「新建工作树 / 新建 Agent」 |
|---|---|---|
| 是否绑定项目/目录 | ✅ 可绑定**已有**工作区/工作树 | ✅ 绑定新建的工作树目录 |
| 是否创建新分支 | ❌ 不创建，复用所选工作树的分支 | ✅ 从 `origin/<主分支>` 切新分支 |
| 会话形态 | 聊天界面（可切换模型/绑定工作区） | 启动一个 CLI Agent 会话（终端/结构化会话） |
| 适合做什么 | 在已选代码上下文里问答、检查、解释、让 Agent 改 | 为某个任务开独立隔离环境并派 Agent |

**术语纠正**：Orca 的“工作区（workspace）”**约等于**「项目目录 + 分支 + 会话上下文」，但**不等于** git 分支本身——分支只是工作区的一个属性。图中底部把“工作区名”和“工作树分支”分开显示，正好说明这一点。

## 六、同一个窗口里能不能给不同 Agent 派活

取决于“同一个窗口”指哪一种：

| 形态 | 能否同窗派给多个 Agent | 说明 |
|---|---|---|
| 普通 `Claude Chat` 标签页 | ❌ | 一次只对当前 Agent/模型说话；输入框里的 `@` 是**引用文件**，不是给多个 Agent 派活 |
| 同一工作区里的多个 Agent 会话 | ⚠️ 能派，但不是同窗 | 每个 Agent 各有独立终端/上下文，需要切换会话 |
| Bot 群组 / 多 Agent 群聊 | ✅ | 同一群里可定向派活，统筹 Bot 拆任务、派发、回收 |

Bot 群组/多 Agent 消息层的寻址方式（本机 `app.asar` 核验）：

- `@all` — 群里所有 Agent
- `@idle` — 当前空闲的 Agent
- `@worktree:<工作树ID>` — 指定工作树里的 Agent
- 按 Agent 身份寻址：`@claude`、`@codex`、`@opencode`、`@mimo`、`@gemini`、`@droid`、`@grok`、`@cursor` 等

**并发提醒**：多个 Agent 同时改同一个工作树的同一批文件会互相覆盖或产生冲突；更稳的做法是**各自独立 worktree**，或按文件/读写角色分工（一个写、一个只读 review）。

## 七、移动端不在同一 WiFi 能不能连

**能。** Orca 移动端与桌面端的连接不要求同一 WiFi，主要有两条路：

| 方式 | 适用 | 说明 |
|---|---|---|
| **Orca Relay 中继** | 不同 WiFi / 4G / 5G | 通过官方中继建立配对连接，端到端加密 |
| **Tailscale / 同局域网** | 同一 WiFi 或已组虚拟局域网 | 直连本机，延迟更低；程序在 Relay 失败时也会提示改用这条路 |

本机核验（2026-12-09）：

- `%APPDATA%\Orca\orca-relay-region-preference.json` 显示中继地址 `https://relay.onorca.dev`，区域 `asia-east2`，测得延迟约 **174ms**。
- `%APPDATA%\Orca\orca-e2ee-keypair.json` 存在，说明配对链路使用端到端加密密钥对。
- 程序内对 Relay 失败的提示原文为：`Use LAN (Tailscale or same Wi‑Fi) or retry Relay.`——即同 WiFi 只是 LAN 方案之一，不是唯一条件。

**前提与限制**：

- 桌面端 Orca 必须保持运行并联网，Agent 实际仍在桌面机器上执行。
- 手机端需完成配对（配对码/邀请），Relay 方式要求两端都能访问 `relay.onorca.dev`。
- 企业网络/防火墙可能拦截中继；此时改用 Tailscale 组网或回到同一局域网。
- 中继区域会影响延迟，可在设置里切换区域；桌面端重启或会话中断后可能需要重新配对/恢复。

## 八、设置 → 代理（Agents）页：候选来源、Qoder 停用与 OpenCode 双条目

中文界面左侧的「代理」= Orca 的 **Agents / 智能体管理页**，不是网络代理设置。这个页面决定“有哪些 Agent 可启动、默认用哪个、每个 Agent 怎么启动”。

### 1. Agent 选项由三层共同决定

| 层级 | 作用 | 说明 |
|---|---|---|
| Orca 内置 Agent 目录 | 决定“支持哪些 Agent” | 每个 Agent 有固定 ID、显示名、检测命令、启动命令、提示词注入方式。例：`claude`→`claude`、`codex`→`codex`、`qoder`→`qodercli`/`qoder`、`qoder-cn`→`qoderclicn`/`qodercn`、`opencode`→`opencode`、`opencode2`→`opencode2`（启动 `opencode2 --standalone`） |
| 当前执行主机检测 | 决定“已安装 / 可安装” | Orca 在所选主机（本机 / SSH / WSL）检查命令是否在 PATH；检测到进 `Installed`，否则进 `Available to install`。右侧 `Refresh` 重新读取 shell PATH |
| 本地设置过滤 | 决定“是否启用、默认是谁” | `disabledTuiAgents` 关闭的 Agent 变灰且不参与默认下拉；`defaultTuiAgent` 指定默认；`agentCmdOverrides` 可覆盖可执行文件路径；每个 Agent 还能配参数与环境变量 |

默认 Agent 下拉框通常有 `Auto`、`Blank Terminal`、已安装且未停用的 Agent。若保存的默认 Agent 未安装、被停用或当前版本不认识，Orca 按内置优先级回退，顺序开头为 `claude → claude-agent-teams → openclaude → codex → antigravity → grok → copilot → ... → qoder → qoder-cn → ...`。

界面控件含义：

- `聊天`：用 Orca 原生聊天界面启动该 Agent。
- `CLI`：用该 Agent 自己的终端 CLI 启动。
- 开关：启用/停用，**不是卸载**。
- `...`：更多操作（文档、历史或相关配置）。
- 右箭头：展开命令、参数、权限、环境变量等设置。

### 2. Qoder：默认状态、停用与彻底移除

本机核验（2026-12-09）：`%APPDATA%\Orca\profiles\local-default\profile-state.db` 中 `settings` 文档为：

```text
defaultTuiAgent   = "claude"
disabledTuiAgents = ["qoder-cn"]
agentCmdOverrides = {}
agentDefaultSurface = "chat"
```

因此：**Qoder 并不是全局默认 Agent**；`Qoder CLI China`（`qoder-cn`）已停用，`Qoder CLI`（国际版 `qoder`）仍启用。截图中 `Qoder CLI 中国版` 显示为灰色，是 `disabledTuiAgents` 生效，不是卸载。

Orca 设置页操作步骤：

1. 打开 `Settings` → `Agents`（中文界面「代理」）。
2. 在 `New agents` 区域把 `Default agent` 改成 `Codex` 或 `Claude`，避免默认 Agent 被停用后回退。
3. 在 `Installed` 列表找到 `Qoder CLI` 与 `Qoder CLI China`，把两个开关都关掉。
4. 已打开的 Qoder 标签页不会自动切换，需要关掉重开，或在该标签页手动改 Agent。

若要**彻底移除**，Orca 内没有卸载入口，需要处理 CLI 本体：本机安装/入口位置为 `C:\Users\w1217\.qoder\entry\qoder.cmd`（国际版）与 `C:\Users\w1217\.qoder-cn\entry\qoder-cn.cmd`（中国版）。这些目录可能含登录凭据与项目历史，删除前需确认不再保留。不要直接改运行中的 `profile-state.db`（存在 WAL，容易设置不同步），优先走设置页。

### 3. GitHub Copilot 为什么出现在“已安装”

截图中 `GitHub Copilot` 出现在 `Installed`，是因为本机检测到了 `copilot` CLI；页面显示的 `copilot --yolo` 是它的启动参数。它和 `Codex`、`Claude` 一样都是复用的外部 CLI，Orca 不自带该 Agent 的模型或额度。

### 4. OpenCode 与 OpenCode 2：两个条目，本机指向同一程序

| 条目 | Orca 内部 ID | 检测命令 | 启动方式 | 定位 |
|---|---|---|---|---|
| OpenCode | `opencode` | `opencode` | 默认 CLI 入口 | 兼容/标准入口 |
| OpenCode 2 | `opencode2` | `opencode2` | `opencode2 --standalone` | 新版独立运行模式 |

本机核验（2026-12-09）：

- `Get-Command opencode,opencode2 -All` 找到两套入口：`D:\java\npm-global\opencode(.cmd/.ps1)` 与 `D:\java\npm-global\opencode2(.cmd/.ps1)`。
- 两个 `.cmd` 都指向同一个二进制：`D:\java\npm-global\node_modules\@opencode\cli\bin\opencode.exe`。
- 两个命令执行 `--version` 都返回 `opencode v2.5.0`。

结论：**本机实际安装的是一个 OpenCode CLI v2.5.0，只是有两个命令别名；Orca 因此显示两个“已安装”条目**。这不是两个独立 Agent 实现。

取舍建议：

- 想用普通兼容入口：保留 `OpenCode`，关掉 `OpenCode 2` 开关。
- 想用新版独立模式：保留 `OpenCode 2`，关掉 `OpenCode` 开关。
- 想从列表彻底消失：卸载/删除对应命令或调整 PATH，仅关开关只会停用不会消失。

## 关键事实核对表

| 说法 | 验证结论 |
|---|---|
| 项目选定 Codex 后不能再加别的 Agent | ❌ 错误，选定的只是默认项，可随时新建其他 Agent 会话 |
| 新建的 worktree 会话共享对话记忆 | ❌ 错误，只共享 git 状态与已提交的仓库文件 |
| Codex 改完主项目路径立刻就变 | ❌ 错误，必须 commit + merge 两步才落地 |
| worktree 多开会占满磁盘 | ❌ 不准确，共享 git 对象库，增量很小 |
| 新建项目会自动再拉一个新分支 | ❌ 不准确，展示的 `master`/`main` 是原项目目录；只有新建 Agent 工作区时才从 `origin/<主分支>` 切新分支 |
| 顶部 Chat 标签页等于新建了一个分支 | ❌ 错误，它绑定**已有**工作区/工作树，不创建分支 |
| 同一个普通 Chat 标签页能同时给多个 Agent 派活 | ❌ 错误，普通 Chat 只对当前 Agent；多 Agent 派活要用 Bot 群组 |
| 移动端必须和桌面在同一个 WiFi 才能连 | ❌ 错误，可走 Orca Relay 中继，或用 Tailscale/局域网 |
| 设置里的「代理」是网络代理设置 | ❌ 错误，中文界面的「代理」对应 Agents/智能体管理页 |
| Qoder CLI 中国版显示为灰色表示已卸载 | ❌ 错误，表示已停用（`disabledTuiAgents=["qoder-cn"]`），CLI 本体仍在 |
| OpenCode 与 OpenCode 2 一定是两个不同程序 | ❌ 本机不是；两个命令都指向同一个 `@opencode\cli\bin\opencode.exe`，版本均为 v2.5.0 |

## 关联连接
- [[Orca]] — 本页讨论的 ADE / 会话编排层
- [[Worktree]] — 隔离与合并的底层机制
- [[agent-development-environment]] — 所属品类概念
- [[multi-agent-collaboration]] — 不靠对话记忆、靠文件显式交接的协作方法论
- [[多Agent共享记忆]] — 对照方案（统一上下文数据库式共享，Orca 不属此类）
- [[合并冲突]] — merge 冲突的解决流程
- [[Git]] — commit / merge 底层命令
- [[Codex]]、[[ClaudeCode]] — 可接入的 Agent
- [[OpenCode]] — 第八节对照的编码 Agent；本机 `opencode` / `opencode2` 双入口均指向该 CLI
- [[摘要-orca-ade多agent协作]]、[[摘要-orca-多模型桌面工作台]]、[[摘要-orca多agent编排桌面应用]] — 三篇来源
