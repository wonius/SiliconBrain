---
title: Claude Code和Codex的Harness设计哲学 - 摘要
type: summary
created: 2026-04-19
updated: 2026-04-20
sources:
  - "[[raw/books/Claude Code和Codex的Harness设计哲学.pdf]]"
  - "[[raw/books/extracted_books/Claude Code和Codex的Harness设计哲学/Claude Code和Codex的Harness设计哲学.txt]]"
links:
  - "[[Harness-Engineering]]"
  - "[[Claude-Code]]"
  - "[[Codex]]"
  - "[[显式控制面]]"
  - "[[上下文管理]]"
  - "[[Agent主循环]]"
  - "[[恢复路径]]"
  - "[[验证机制]]"
  - "[[Skill]]"
  - "[[Harness-Engineering-Claude-Code设计指南]]"
tags:
  - 摘要
  - 书籍
  - Harness
  - Agent工程
  - 比较分析
---

# Claude Code和Codex的Harness设计哲学 摘要 / Summary

## 一句话总结

本书将 Claude Code 与 Codex 对照为两种 harness 政体：**Claude Code 偏向运行时共和制**（秩序住在运行时，靠主循环维持），**Codex 偏向控制面立宪制**（秩序住在 typed substrate 上，靠显式模块边界治理）。两者殊途同归（都以"模型不可信"为前提），各表一枝（起笔位置与权力安放不同）。

> 源：「Claude Code 与 Codex 的共同点，不在于它们都很会调用工具，而在于它们都不肯把模型当作一个可以放任自流的部件。」——序言

---

## 核心机制对比 / Core Mechanism Comparison

### 1. 起笔位置：从哪里开始写"秩序"

**Claude Code 的起笔位置**（第1章）：
> 「模型已经在循环里了。我们怎样保证它这一轮不会把下一轮弄坏？」

Claude Code 首先面对的是"会话怎么断，工具怎么串，compact 怎么救，用户怎么插话，子代理怎么收尸"。它的精华发生在"这轮怎么接下一轮"这个问题上。关键词：`query loop`、`compact`、`tool orchestration`、`interrupt`、`permission ask/allow/deny`、`forked agent lifecycle`。

**Codex 的起笔位置**（第1章）：
> 「模型会接触很多控制信息。我们怎样把这些信息做成显式、可组合、可策略化的结构？」

Codex 首先面对的是"指令来源、工具契约、审批边界、线程状态这些信息如何被结构化持有"。关键词：`instruction fragment`、`approval policy`、`tool schema`、`thread`、`rollout`、`state`。

**机制总结**：前者强调流转，后者强调分层。前者把秩序安在 runtime heartbeat 上，后者把秩序安在 typed substrate 上。

---

### 2. 控制面：动态装配线 vs 带编号的公文系统

**Claude Code 的控制面是动态装配线**（第2章）：
- `constants/prompts.ts`：`getSystemPrompt()` 返回分段数组
- `utils/systemPrompt.ts:28` 的 `buildEffectiveSystemPrompt()` 按优先级链式拼接（默认 prompt → 自定义 prompt → agent prompt → append prompt）
- `src/constants/prompts.ts:444` 把静态部分和动态部分用 boundary 显式分开
- `constants/systemPromptSections.ts:16` 区分可缓存的 `systemPromptSection` 和打破缓存的 `DANGEROUS_uncachedSystemPromptSection`
- Prompt 会随着当前任务、memory、工具能力和团队注入发生变化

**Codex 的控制面是带编号的公文系统**（第2章）：
- `instructions/src/fragment.rs`：`ContextualUserFragmentDefinition` 把 AGENTS.md 和 skill 指令做成带 marker 的 contextual fragment
- `AGENTS_MD_START_MARKER` / `AGENTS_MD_END_MARKER` / `SKILL_OPEN_TAG` / `SKILL_CLOSE_TAG` 定成常量
- `ContextualUserFragmentDefinition::wrap()` 和 `into_message()` 把内容包装成 `ResponseItem::Message`
- `user_instructions.rs`：把目录名序列化进 `# AGENTS.md instructions for ...` 这一行；`SkillInstructions` 额外带上 `<name>` 和 `<path>`
- 连"这段规则来自哪个目录、哪个 skill 文件"都不让模型自己猜

**机制总结**：
- Claude Code 问的是"怎样让 agent 在这里干活更像本地人"——灵活但不够显式
- Codex 问的是"怎样让本地规则进入一套可管理的制度框架"——清楚但啰嗦

---

### 3. 连续性：Query Loop vs Thread / Rollout / State

**Claude Code 的连续性住在 query loop**（第3章）：
- 8 个状态字段维护跨轮执行：messages / toolUseContext / autoCompactTracking / maxOutputTokensRecoveryCount / hasAttemptedReactiveCompact / pendingToolUseSummary / stopHookActive / turnCount / transition
- 运行时先完成输入治理（memory 预取 / skill discovery / history snip / microcompact / context collapse / autocompact），再交给模型
- 中断后补齐 synthetic tool_result，保持执行因果链
- 恢复路径：reactive compact / max output tokens 续写 / circuit breaker

**Codex 的连续性住在 typed substrate**（第3章）：
- 7 个 typed substrate 模块：`instructions / skills / sandboxing / exec_policy / rollout / state_db_bridge / thread_manager`（`core/src/lib.rs`）
- `sdk/typescript/src/thread.ts`：`Thread` 是一级概念，持有 id，可 `runStreamed()` 或 `run()`
- `runStreamedInternal()` 先做 `normalizeInput()` 把文本和本地图像分开，再调用 `createOutputSchemaFile()` 为本轮准备输出 schema 文件
- `rollout` 负责回放、索引、持久化和会话外可见性
- `core/src/lib.rs` 在根模块附近显式导出 `ThreadManager / RolloutRecorder / state_db_bridge / message_history` 相关模块

**机制总结**：
- Claude Code 更接近现场救火队：离现场近，擅长在 loop 内部发现和修复问题
- Codex 更接近带档案系统的调度中心：更擅长说清楚运行是如何被维持的

---

### 4. 工具与权限：运行时编排 vs 策略语言

**Claude Code 偏运行时审批链**（第4章）：
- `src/services/tools/toolOrchestration.ts:19`：`runTools()` 先分批再执行
- `src/hooks/useCanUseTool.tsx`：`hasPermissionsToUseTool()` 返回 allow/deny/ask
- `src/services/tools/StreamingToolExecutor.ts`：`interruptBehavior` 决定 cancel 还是 block；生成 synthetic error message
- `src/tools/BashTool/bashPermissions.ts`：对 Bash 特殊高压治理，`:95` 为 subcommand 数量设上限
- 适合与具体工具调用现场紧密耦合，根据上下文、工具类型、用户动作和会话状态动态决定

**Codex 偏策略语言与参数化审批**（第4章）：
- `tools/src/local_tool.rs`：每个工具显式拥有 schema：`cmd / workdir / shell / tty / yield_time_ms / max_output_tokens / login / approval 相关参数`
- shell 和 shell_command 的描述里直接写"尽量不要用 cd，应当设置 workdir"
- `execpolicy/src/lib.rs`：把 Policy / Rule / Evaluation / Decision / parser 做成单独 crate
- `blocking_append_allow_prefix_rule` / `blocking_append_network_rule` 作为修正规则的 helper
- `tools/src/agent_tool.rs`：spawn_agent / send_input（interrupt=true 立即打断）/ wait_agent（default/min/max timeout）/ close_agent（连 open descendants 一起关闭）都有单独 schema

**机制总结**：
- Claude Code 更接近"值班经理现场拍板"：灵敏但规则更容易藏在 runtime 逻辑里
- Codex 更接近"公司先写好制度，再看这单是否合规"：规则可读性和可迁移性更强，但系统会显得更重

---

### 5. 本地治理：现场记忆 vs 结构化注入 + 事件系统

**Claude Code 把局部制度做成现场记忆**（第5章）：
- `CLAUDE.md` / `skill` / `hook` / `session memory` 组合
- 规则非常贴近任务现场，让 agent 在当前上下文里迅速学会"这里怎么办事"
- 适合多项目、多目录、多种局部约束并存的环境
- 坏处：知识容易以"现场补丁"的形式扩张

**Codex 把局部制度做成结构化注入和事件系统**（第5章）：

**Skill 资产化**（`skills/src/lib.rs`）：
- 内置 system skills 安装到 `CODEX_HOME/skills/.system`
- 对 skill 资产做 hash/fingerprint：`install_system_skills()` 先算 embedded skills 的 fingerprint，marker 不匹配时才删掉旧目录重新写入
- 连"什么时候需要重装 skill"都想好了

**AGENTS.md 作用域体系**（`docs/agents_md.md`）：
- `child_agents_md` 功能开启时，系统会追加关于作用域与优先级的说明，即便当前并没有 AGENTS.md
- 说明 Codex 不仅在乎"有没有规则"，还在乎"规则的适用范围和继承关系"

**Hook 事件系统**（`hooks/src/engine/mod.rs`）：
- 明确拆成：`session_start / pre_tool_use / post_tool_use / user_prompt_submit / stop`
- 每个 handler 有 `event_name / matcher / timeout / status message / source path / display order` 等结构
- 区分 `preview_*` 和 `run_*` 两套路径，先预览哪些 handler 会命中，再决定真正执行
- Windows 上因能力不完整而明确关闭 `codex_hooks` 并返回 warning

**机制总结**：
- Claude Code 像一个熟悉现场、懂得看气氛的老员工——偏经验收编
- Codex 像一个新来但制度意识极强的项目经理——偏制度挂载

---

### 6. 多代理与验证：运行时职责分区 vs 工具化委派

**Claude Code 的多代理服务于运行时职责分区**（第6章）：
- explore / execute / synthesis / verification 各自独立
- verification 必须是独立纪律，而非礼貌性结尾动作
- `forkedAgent.ts` 把 cache-safe 参数、usage tracking 与状态隔离放在第一位

**Codex 的多代理服务于显式工具化协作**（第6章）：
- `tools/src/agent_tool.rs`：agent 委派是正式工具能力
- spawn_agent / send_input / wait_agent / close_agent 都有单独 schema
- send_input 明确区分 `interrupt=true` 的立即打断和默认排队
- wait_agent 有 `default/min/max timeout` 选项
- close_agent 会连同 open descendants 一起关闭
- 多代理进入 thread/rollout/state 基础设施，可被记录、审计和组合

**机制总结**：
- Claude Code 更靠角色分离和验证纪律
- Codex 更靠显式接口、线程状态和协作记录

---

## 对后来者的启发（第8章）

**三种常见团队与起手方向**：

| 团队类型 | 主要问题 | 起手方向 |
|----------|----------|----------|
| 已有 agent 原型，但长会话经常失控 | 上下文越来越乱、工具调用链断裂、中断后状态说不清 | 先学 Claude Code：把 runtime heartbeat 做扎实 |
| 已有不少规则，但规则来源过散、权限边界不清 | 约束四处散落、审批逻辑混在代码里、扩展边界模糊 | 先学 Codex：把控制层显式化 |
| 还没有成型系统 | 最危险：容易同时羡慕两边优点，然后把自己搞成折中失败品 | 先选一个主矛盾，围绕主矛盾设计主骨架 |

**两种路线的取舍标准**：

| 怕什么 | 优先学谁 |
|--------|----------|
| 怕长会话里指令失真、现场变化太快 | Claude Code 的动态装配 |
| 怕规则来源不清、作用域模糊、无法系统化治理 | Codex 的 fragment 化写法 |
| 怕现场失控 | 先把 runtime heartbeat 做扎实 |
| 怕制度失真 | 先把 instruction/tool/policy/state 显式化 |

**值得警惕的第三条路线**：
很多系统既没有把运行时纪律做扎实，也没有把控制层显式化到位，而是走向第三种更容易上手、也更容易失控的路线：把越来越多的 bootstrap 文件、角色设定、技能说明和工作区文本堆进 prompt，试图靠"信息更全"弥补骨架不足。这类系统 token 烧得快，工作语义又不够稳。

---

## Codex 的 7 个 Typed Substrate 模块（源码位置）

| 模块 | 源码位置 | 功能 |
|------|----------|------|
| instructions | `instructions/src/lib.rs` | 指令结构化注入 |
| skills | `skills/src/lib.rs` | 可部署的技能资产管理 |
| sandboxing | `tools/src/lib.rs` | 沙箱隔离 |
| exec_policy | `execpolicy/src/lib.rs` | 审批策略语言（Policy/Rule/Evaluation/Decision/parser） |
| rollout | `core/src/rollout.rs` | 执行回放、索引、持久化 |
| state_db_bridge | `core/src/state_db_bridge.rs` | 状态数据库桥接 |
| thread_manager | `core/src/thread_manager.rs` | 线程生命周期管理 |

---

## Codex 第5章 核心源码位置

| 功能 | 源码位置 |
|------|----------|
| Instruction fragment 定义 | `instructions/src/fragment.rs` |
| User instructions 序列化 | `instructions/src/user_instructions.rs` |
| AGENTS.md 作用域讨论 | `docs/agents_md.md` |
| Skills 安装与 fingerprint | `skills/src/lib.rs` |
| Hook 事件引擎 | `hooks/src/engine/mod.rs` |
| Tool schema 定义 | `tools/src/lib.rs` |
| Local tool schema | `tools/src/local_tool.rs` |
| Agent tool schema | `tools/src/agent_tool.rs` |
| Exec policy crate | `execpolicy/src/lib.rs` |
| Thread SDK | `sdk/typescript/src/thread.ts` |
| Thread manager | `core/src/thread_manager.rs` |
| Rollout recorder | `core/src/rollout.rs` |
| State DB bridge | `core/src/state_db_bridge.rs` |
| Message history | `core/src/message_history.rs` |
| Codex core lib | `core/src/lib.rs` |

---

## 适用边界与 Tradeoffs

**共同前提**：两者都承认模型不可信，都在把模型从"天然可信的执行体"驯化成"可持续工作的工程秩序"。

**Claude Code 路线更适合**：
- 长会话失控、恢复路径很脆、验证总被跳过的问题优先
- 多项目、多目录、多种局部约束并存的敏捷团队
- 优先需要运行时连续性和现场治理能力

**Codex 路线更适合**：
- 规则来源太散、权限边界不清、工具契约不稳定的团队
- 需要把 agent 作为平台能力而非个人工具来维护
- 优先需要制度化、可审计、可迁移的治理能力

**两种路线共同的局限**：
- 都是为 AI coding agent 设计，不一定适用于其他 agent 类型
- 高密度显式控制带来的工程复杂度不容忽视

---

## 来源依据 / Sources

- [[raw/books/Claude Code和Codex的Harness设计哲学.pdf]] — 原始 PDF（来源 agentway.dev）
- [[raw/books/extracted_books/Claude Code和Codex的Harness设计哲学/Claude Code和Codex的Harness设计哲学.txt]] — 提取文本（~1706 行，约 32,067 字符）

---

## 相关页面 / Related Pages

- [[Harness-Engineering]] — 方法论主概念
- [[Claude-Code]] — 运行时纪律路线代表
- [[Codex]] — 显式控制层路线代表
- [[显式控制面]] — 将规则来源、作用域和边界结构化为可治理控制层
- [[上下文管理]] — Agent 上下文管理模式（对照 continuous 性治理）
- [[Agent主循环]] — 对照 query loop 作为心跳
- [[恢复路径]] — 对照 Claude Code 的恢复机制
- [[验证机制]] — 对照 verification 独立成阶段的两种实现
- [[Skill]] — 对照 Codex 的 skill 资产化 vs Claude Code 的 skill 现场注入
- [[Harness-Engineering-Claude-Code设计指南]] — Book 1，为本书提供 Claude Code 单体理论底座

---

*摘要生成时间 / Summary Generated：2026-04-20*
*处理方式 / Processing：Understand-first Gate（先提取证据后构建页面）*
