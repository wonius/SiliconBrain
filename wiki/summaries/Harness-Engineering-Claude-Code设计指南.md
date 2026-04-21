---
title: Harness Engineering：Claude Code设计指南 - 摘要
type: summary
created: 2026-04-19
updated: 2026-04-20
sources:
  - "[[raw/books/Harness Engineering：Claude Code设计指南.pdf]]"
  - "[[raw/books/extracted_books/Harness Engineering：Claude Code设计指南/Harness Engineering：Claude Code设计指南.txt]]"
links:
  - "[[Harness-Engineering]]"
  - "[[Claude-Code]]"
  - "[[恢复路径]]"
  - "[[验证机制]]"
  - "[[Agent编排]]"
  - "[[上下文管理]]"
  - "[[Agent-Loop]]"
  - "[[Plan-and-Execute]]"
tags:
  - 摘要
  - 书籍
  - Harness
  - Claude-Code
---

# Harness Engineering：Claude Code设计指南 摘要 / Summary

## 一句话总结

本书以 Claude Code 源码为样本，提炼出一套将不稳定的模型接入真实工程环境所需的 **Harness Engineering 九条结构判断 + 十条设计原则**，核心论断是：Prompt 决定它怎么说话，Harness 决定它怎么做事。

> 源：「一个系统是否可靠，不在它会不会说，而在它出了岔子以后，谁来收拾残局。」—— 封面引言

---

## 机制链路 / Mechanism Chains

### 1. Prompt 是控制平面，不是人格文本

**机制**：`src/constants/prompts.ts:175` 定义身份和总任务；`:186` 补上工具/权限/压缩规则；`:199` 补工程约束。`src/utils/systemPrompt.ts:28` 的 `buildEffectiveSystemPrompt()` 把默认 prompt、自定义 prompt、agent prompt、append prompt 按优先级链式拼接。`src/constants/prompts.ts:444` 的 `getSystemPrompt()` 返回分段数组而非完整字符串。

**关键设计**：prompt section 分成可缓存的 `systemPromptSection` 和会打破缓存的 `DANGEROUS_uncachedSystemPromptSection`（`systemPromptSections.ts:16`），说明 Claude Code 从一开始就把 prompt 当成运行时配置系统，而非静态文案。

**SOP**：删除某段 prompt 后，若系统行为出现**结构性变化**，说明它真在控制面；若只是语气变化，说明它只是装饰。

**失败模式**：prompt 各层互相覆盖和语义稀释（`prompts.ts:444` 装配线设计就是为了对抗这一点）。

### 2. Query Loop 是代理心跳，不是模型调用

**机制**：`src/query.ts:219` 的 `query()` 加上 `:241` 的 `queryLoop()`，构成核心执行循环。QueryEngine owns the query lifecycle（`src/QueryEngine.ts:176`）。

**Query Loop 的 8 个状态字段**（`src/query.ts:252-268`）：
1. `messages` — 消息序列
2. `toolUseContext` — 工具调用上下文
3. `autoCompactTracking` — 自动压缩跟踪
4. `maxOutputTokensRecoveryCount` — 输出截断恢复计数
5. `hasAttemptedReactiveCompact` — 是否已尝试响应式压缩
6. `pendingToolUseSummary` — 待处理的工具调用摘要
7. `stopHookActive` — stop hook 是否激活
8. `turnCount` — 轮次计数
9. `transition` — 状态转移原因

这些状态在 `query.ts:268` 被整体装配成 State 对象，在后续各个 continue 分支整体更新。

**输入治理先于模型调用**（`src/query.ts:297-453`）：
1. 启动相关 memory 预取（`:297`）
2. 预取 skill discovery（`:323`）
3. 截取 compact boundary 之后有效消息（`:365`）
4. 应用 tool result budget（`:369`）
5. history snip（`:396`）
6. microcompact（`:412`）
7. context collapse（`:428`）
8. 最后才尝试 autocompact（`:453`）

这串顺序本身是架构声明：**运行时先完成治理，再把更干净的输入交给模型**。

**流式消费**：`src/query.ts:652` 进入 `for await` 流式消费模型输出，输出是事件流（包含 assistant 文本、tool_use block、usage 更新、stop reason、API 错误），而非同步完整结果。`src/query.ts:826` 边流边把工具送给 StreamingToolExecutor。

**失败模式**：
- prompt too long 是必然周期（不是偶发异常）
- max output tokens 需要续写而非 recap
- hook 死循环：`错误 → hook blocking → retry → 错误 → hook blocking`（`src/query.ts:1065-1166`）
- 恢复逻辑本身失手：连续失败 compact 浪费大量 API calls

### 3. 工具是受管执行接口，不是模型能力延伸

**调度机制**：`src/services/tools/toolOrchestration.ts:19` 的 `runTools()` 先经过 `partitionToolCalls()` 分组（`:91`），调用 `isConcurrencySafe()` 判断并发安全，并发路径里 context modifier 先缓存再按原始 block 顺序回放（`:31-:63`）。并发可以提高吞吐，但不能破坏因果秩序。

**工具执行包裹层**（`src/services/tools/toolExecution.ts:30`）：前置校验 + 执行中事件 + 执行后修正 + 失败补偿。

**权限语义**：`src/hooks/useCanUseTool.tsx:27` 的 `CanUseToolFn` 先做 `hasPermissionsToUseTool()` 判定（`:37`），返回 allow/deny/ask 三种结果。`src/utils/permissions/PermissionResult.ts:23` 为权限结果准备了描述函数（allow/deny/ask），说明权限不只是内部布尔值，而是有独立语义的运行时对象。

**StreamingToolExecutor 中断语义**（`src/services/tools/StreamingToolExecutor.ts:34`）：允许在 streaming fallback 时整体 discard；根据不同原因生成 synthetic error message（sibling error / user interrupted / streaming fallback）；区分因并行工具出错取消 / 用户 interrupt 取消 / fallback 放弃当前批次；`interruptBehavior` 决定被用户插话时是 cancel 还是 block。

**Bash 特殊高压治理**（`src/tools/BashTool/prompt.ts:42`）：git/PR/危险命令/hook/force push/interactive flags 大量明确规则。`src/tools/BashTool/bashPermissions.ts` 处理 shell 语义/命令前缀/重定向/安全环境变量，`:95` 为防止复合命令导致检查失控，专门给 subcommand 数量设了上限。

**失败模式**：并发不受约束会扩大事故半径；Bash 是风险放大器（过于通用）；工具结果失序会导致上下文污染。

### 4. 上下文是工作内存，不是垃圾桶

**CLAUDE.md 分层加载**（`src/utils/claudemd.ts:1153`）：
- managed memory：`/etc/claude-code/CLAUDE.md`
- user memory：`~/.claude/CLAUDE.md`
- project memory：项目根目录的 CLAUDE.md、`.claude/CLAUDE.md`、`.claude/rules/*.md`
- local memory：`CLAUDE.local.md`
- 优先级：离当前工作目录越近的 project 规则优先级越高，越偏向本地越靠近注意力前沿

**MEMORY.md 作为索引而非正文**（`src/memdir/memdir.ts:1556`）：`MAX_ENTRYPOINT_LINES = 200`、`MAX_ENTRYPOINT_BYTES = 25_000`，超过后 `truncateEntrypointContent()` 并追加明确警告。入口文件必须短，否则整套记忆系统退化成摆设。

**Session Memory 结构化连续性**（`src/services/SessionMemory/prompts.ts`）：
- 固定模板栏目：Current State / Task specification / Files and Functions / Workflow / Errors & Corrections / Codebase and System Documentation / Learnings / Key results / Worklog
- `MAX_SECTION_LENGTH = 2000`；`MAX_TOTAL_SESSION_MEMORY_TOKENS = 12000`
- 超过预算必须 aggressively condense，优先保留 Current State 和 Errors & Corrections

**Auto Compact 预算制度**（`src/services/compact/autoCompact.ts`）：
- `getEffectiveContextWindowSize()`：context window 减去 summary 输出预算，`MAX_OUTPUT_TOKENS_FOR_SUMMARY = 20_000` tokens
- `getAutoCompactThreshold()`：有效窗口再扣 `AUTOCOMPACT_BUFFER_TOKENS = 13_000`
- `MAX_CONSECUTIVE_AUTOCOMPACT_FAILURES = 3` 后触发 circuit breaker
- 原文注释：全球每天曾浪费大量 API calls 在连续失败的 autocompact 上

**Compact 目标不是摘要，是重建工作语义**（`src/services/compact/compact.ts:1262`）：
- 压缩后恢复：readFileState 清空再重生成 post-compact attachments、plan/plan mode/invoked skills/deferred tools/MCP instructions delta attachments 全部补回
- 摘要失败时的 last-resort escape hatch：`truncateHeadForPTLRetry()` 把更早的 API round 成组从头部剥掉再重试
- `per-skill truncation beats dropping`：裁剪时优先保住 skill 开头最关键指令，而非整个扔掉

**失败模式**：上下文越多系统越容易产生"信息越多越聪明"的低级幻觉；把上下文当仓库而非预算；compact 后失去工具状态、计划状态、附件状态。

### 5. 错误路径是主路径，不是偶发例外

**prompt too long 恢复分层**（`src/query.ts`）：
1. 先 `recoverFromOverflow()` 排空已 staged 的 collapse（`:1086-:1116`）
2. 再进入 `reactiveCompact.tryReactiveCompact()`（`:1119-:1166`）
3. 恢复路径按成本和破坏性从低到高逐层尝试

**max_output_tokens 恢复**（`src/query.ts:1185`）：
1. 先提升 `maxOutputTokensOverride` 到更高 cap 重跑同一请求（无 meta message，无寒暄）
2. 还不够则生成 meta user message 要求直接继续：「直接继续，不要道歉，不要 recap，若中断发生在半句，就从半句接着写；剩余工作拆小一点」

**死循环防护**：
- `hasAttemptedReactiveCompact`：reactive compact 试过后不再重复
- stop hooks 在 prompt too long 无法恢复时直接 surface 错误并跳过（防止 `错误 → hook blocking → retry → 错误` 死循环）

**Auto Compact 熔断**（`autoCompact.ts`）：`consecutiveFailures` 超过阈值即跳过，`shouldAutoCompact` 无论判断"按理说该 compact"也不再执行。

**中断语义**：
- streaming abort 时先消费剩余结果，生成 synthetic tool_result（`src/query.ts:1011`）
- compact abort 时传给 forked agent 并处理 `APIUserAbortError`（`compact.ts`）
- 中断不只是"用户不想看了"，而是一次需要正确收尾的状态转移

**失败模式**：把恢复逻辑本身设计成死循环；把礼貌性收尾放在任务连续性之前；不会收手的恢复系统是最勤奋的起火点。

### 6. 多代理解决职责分区，不靠人海战术

**forked agent 优先级**（`src/utils/forkedAgent.ts`）：
1. **Cache-safe 参数**：`systemPrompt / userContext / systemContext / toolUseContext / forkContextMessages` 必须和父请求保持一致，否则 prompt cache 共享失效
2. **状态隔离**：`createSubagentContext()` 默认 clone readFileState / 生成 child abortController / 包装 getAppState 避免 permission prompt，只有显式 opt-in 才共享 callback（`shareSetAppState / shareSetResponseLength / shareAbortController`）

**协调者职责**（`src/coordinator/coordinatorMode.ts`）：帮用户达成目标 + 指挥 worker 做 research/implementation/verification + 综合结果 + 能直接回答的问题就直接回答。最关键：「Always synthesize」——worker 回报后协调者必须读懂并写出具体 prompt，不能说"based on your findings"。

**Verification 独立成阶段**：`coordinatorMode.ts` 把任务分成 research / synthesis / implementation / verification，并要求：
- run tests with the feature enabled
- investigate errors, don't dismiss as unrelated
- be skeptical
- test independently, don't rubber-stamp

**子代理生命周期**：
- `hooksConfigManager.ts:1751`：`SubagentStart` 和 `SubagentStop` 两类 hook，stop 时带 agent_transcript_path，exit code 2 可把 stderr 反馈给 subagent 继续跑
- `LocalAgentTask.tsx:1762`：`registerAsyncAgent()` 注册 cleanup handler，父 abort 自动传播给子 abortController，任务结束后 evict output、更新状态、解除 cleanup 注册

**失败模式**：子代理污染主线程状态；"我改了代码"和"代码因此正确"之间隔着宽河；verification 变成 implementation worker 顺手带一下的附属环节。

---

## 九条结构判断（序言提炼）

| # | 判断 | 源码依据 |
|---|------|----------|
| 1 | 错误路径要按主路径设计 | `src/query.ts` 的恢复分支、circuit breaker |
| 2 | 验证必须进入完成定义 | `coordinatorMode.ts` verification 独立阶段设计 |
| 3 | 权限是系统器官，不是附属功能 | `useCanUseTool.tsx` + `PermissionResult.ts` |
| 4 | 上下文是资源，不是垃圾桶 | `autoCompact.ts` 预算制度 + `compact.ts` 工作语义重建 |
| 5 | 多代理要靠角色分离，不靠人海战术 | `forkedAgent.ts` 状态隔离 + `coordinatorMode.ts` synthesis 责任 |
| 6 | 团队制度比个人技巧重要 | 第8章团队落地全章 |
| 7 | Prompt 决定说什么，Harness 决定做什么 | 序言核心论断 |
| 8 | 模型是最不稳定的部件 | 全文假设前提 |
| 9 | 把不稳定性做进 harness，不是寄托在模型身上 | 全文设计哲学 |

---

## 十条设计原则（第9章）

1. **把模型当不稳定部件，不要当同事**：模型也许能像同事一样说话，但不会自动获得稳定性和责任感
2. **Prompt 是控制面的一部分**：和 runtime、tool schema、memory、hook 一起组成控制平面
3. **Query loop 才是代理系统的心跳**：没有 query loop 的系统也许能做 demo，但谈不上运行时
4. **工具是受管执行接口**：越危险的工具，越不能按普通能力对待
5. **上下文是工作内存**：compact 的目标是保住继续工作的语义底座
6. **错误路径就是主路径**：恢复、熔断、限次、防死循环必须在设计时就存在
7. **恢复的目标是继续工作**：截断之后最好的动作是续写，不是总结
8. **多代理的意义是把不确定性分区**：并行真正带来的价值不是更快，而是让职责边界更清楚
9. **验证必须独立，不能让系统自己给自己打分**
10. **团队制度比个人技巧重要**

---

## 核心源码位置速查

| 功能 | 文件位置 |
|------|----------|
| System prompt 分段定义 | `src/constants/prompts.ts:175/186/199/444` |
| Prompt 优先级装配 | `src/utils/systemPrompt.ts:28` |
| Query loop 核心 | `src/query.ts:219/241` |
| Query loop 状态定义 | `src/query.ts:252-268` |
| 输入治理链 | `src/query.ts:297-453` |
| 模型流式调用 | `src/query.ts:652` |
| 中断处理 | `src/query.ts:1011` |
| PTL/OT 恢复 | `src/query.ts:1065-1185` |
| QueryEngine 生命周期 | `src/QueryEngine.ts:176` |
| 工具调度分批 | `src/services/tools/toolOrchestration.ts:19/91` |
| 工具执行包裹层 | `src/services/tools/toolExecution.ts:30` |
| Streaming 中断 | `src/services/tools/StreamingToolExecutor.ts:34` |
| 权限判定 | `src/hooks/useCanUseTool.tsx:27` |
| 权限结果语义 | `src/utils/permissions/PermissionResult.ts:23` |
| Bash 特殊约束 | `src/tools/BashTool/prompt.ts:42` |
| Bash 权限规则 | `src/tools/BashTool/bashPermissions.ts` |
| CLAUDE.md 分层加载 | `src/utils/claudemd.ts:1153` |
| MEMORY.md 索引设计 | `src/memdir/memdir.ts:187` |
| Session memory | `src/services/SessionMemory/prompts.ts` |
| Auto compact 预算 | `src/services/compact/autoCompact.ts` |
| Compact 工作语义重建 | `src/services/compact/compact.ts:1262` |
| Forked agent 状态隔离 | `src/utils/forkedAgent.ts` |
| Coordinator synthesis | `src/coordinator/coordinatorMode.ts` |
| Subagent lifecycle hook | `src/utils/hooks/hooksConfigManager.ts:1751` |
| Async agent cleanup | `src/tasks/LocalAgentTask/LocalAgentTask.tsx:1762` |

---

## 适用边界与 Tradeoffs

**适用**：
- 需要在真实工程环境（终端/文件系统/Git/网络）持续运行的 agent 系统
- 长会话（>10 轮）场景的上下文治理
- 多角色分工（research/implementation/verification）协作流程
- 团队级 agent 部署（制度化沉淀而非个人技巧依赖）

**不适用 / 局限性**：
- 一次性问答场景（Harness 代价不划算）
- 单模型推理 benchmark 评估（系统本身的设计目标不是"让模型更强"，而是"让模型更可管理"）
- 高度动态的探索性任务（制度化约束可能拖慢响应速度）

**Tradeoffs**：
- Claude Code 方案偏向运行时经验治理，灵活但有时不够显式
- 高密度约束（Bash/权限/compact）换来的是更慢的启动和更高的工程复杂度
- 团队制度化需要前期投入，但长期收益是个人技巧无法覆盖的

---

## 来源依据 / Sources

- [[raw/books/Harness Engineering：Claude Code设计指南.pdf]] — 原始 PDF（来源 agentway.dev）
- [[raw/books/extracted_books/Harness Engineering：Claude Code设计指南/Harness Engineering：Claude Code设计指南.txt]] — 提取文本（~2761 行，约 54,106 字符）

---

## 相关页面 / Related Pages

- [[Harness-Engineering]] — 方法论主概念
- [[Claude-Code]] — 关键实体
- [[恢复路径]] — 面向中断/错误/超限的显式收口与重试机制
- [[验证机制]] — 执行与验收分离的验证纪律
- [[Agent编排]] — 协调者-执行者分离的子代理架构
- [[上下文管理]] — Agent 上下文管理模式
- [[Agent-Loop]] — While 循环驱动的 LLM 推理与工具调用
- [[Plan-and-Execute]] — 先计划后执行模式（对照 verification 独立设计）

---

*摘要生成时间 / Summary Generated：2026-04-20*
*处理方式 / Processing：Understand-first Gate（先提取证据后构建页面）*
