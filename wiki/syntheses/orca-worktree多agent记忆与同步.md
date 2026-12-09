---
title: "Orca worktree 多 Agent 接入、记忆边界与变更同步"
type: synthesis
tags: [Orca, Worktree, 多Agent, Codex, Claude, Git]
sources: [raw/09-archive/2026-09-25 - GitHub 6.7万 Star，一个多 Agent 协作、手机远程指挥的开源神器！.md, raw/09-archive/2026-11-01 - 终于有桌面版了！112k Star，Claude Codex Cursor一个窗口全搞定.md, raw/09-archive/GitHub标星120K+的开源多Agent编排处理神器，就用它了，嘎嘎强！！.md]
last_updated: 2026-12-09
---

# Orca worktree 多 Agent 接入、记忆边界与变更同步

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

## 关键事实核对表

| 说法 | 验证结论 |
|---|---|
| 项目选定 Codex 后不能再加别的 Agent | ❌ 错误，选定的只是默认项，可随时新建其他 Agent 会话 |
| 新建的 worktree 会话共享对话记忆 | ❌ 错误，只共享 git 状态与已提交的仓库文件 |
| Codex 改完主项目路径立刻就变 | ❌ 错误，必须 commit + merge 两步才落地 |
| worktree 多开会占满磁盘 | ❌ 不准确，共享 git 对象库，增量很小 |

## 关联连接
- [[Orca]] — 本页讨论的 ADE / 会话编排层
- [[Worktree]] — 隔离与合并的底层机制
- [[agent-development-environment]] — 所属品类概念
- [[multi-agent-collaboration]] — 不靠对话记忆、靠文件显式交接的协作方法论
- [[多Agent共享记忆]] — 对照方案（统一上下文数据库式共享，Orca 不属此类）
- [[合并冲突]] — merge 冲突的解决流程
- [[Git]] — commit / merge 底层命令
- [[Codex]]、[[ClaudeCode]] — 可接入的 Agent
- [[摘要-orca-ade多agent协作]]、[[摘要-orca-多模型桌面工作台]]、[[摘要-orca多agent编排桌面应用]] — 三篇来源
