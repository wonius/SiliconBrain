---
title: 从 OpenClaw 看 Agent 架构设计 - 摘要
type: summary
created: 2026-04-18
updated: 2026-04-20
sources:
- '[[raw/articles/从 OpenClaw 看 Agent 架构设计.md]]'
links:
- '[[上下文管理]]'
- '[[工具加载]]'
- '[[工具查找]]'
- '[[Agent主循环]]'
- '[[OpenClaw]]'
- '[[Claude-Code]]'
tags:
- 摘要
- Agent架构
- AI工程
---
# 从 OpenClaw 看 Agent 架构设计 摘要 / OpenClaw Agent Architecture Summary

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | 从 OpenClaw 看 Agent 架构设计.md |
| **类型 / Type** | 文章 |
| **来源 / Origin** | 腾讯技术工程 |
| **作者 / Author** | 互联网搜索团队-Wang Wenqian |
| **发布日期 / Published Date** | 2026-04-08 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | [[raw/articles/从 OpenClaw 看 Agent 架构设计.md]] |

## 一句话总结 / One-Sentence Summary

通过对 OpenClaw、[[Claude-Code]] 等主流 Agent 产品的实现细节拆解，总结 Agent 架构 4 个最容易“工程上翻车”的关键决策：[[上下文管理]]（追加/压缩/任务隔离）、[[工具加载]]（tools 字段 vs prompt 注入与缓存冲突）、[[工具查找]]（接口维度到功能维度的 Skill）、[[Agent主循环]]（对话驱动 vs 任务驱动）。

## 核心观点 / Core Arguments

### 观点一：上下文管理不是“压缩技巧”，而是“成本模型”

本文把 [[上下文管理]] 讲得很工程化：你选的不是“交互体验”，而是**成本增长曲线**。

- **追加式上下文**（OpenClaw 与 [[Claude-Code]]）：messages 只增不减；优势是实现简单、cache 前缀重叠高、单任务推理连贯。
- 但它的硬伤是：一旦话题混杂，**成本与当前请求复杂度脱钩**（“一句你好也要带 80K 历史”）。

对应的两类修补：
1) **压缩策略**：Claude Code 在上下文使用率约 **83.5%** 时触发压缩（优先裁剪工具输出，前置结构化摘要，保留最近几轮原文）。OpenClaw 更偏“多层策略”：先记忆落盘，再分阶段渐进压缩。
2) **任务隔离**：以任务为单位切开上下文，从源头消除话题混杂；代价是跨任务信息需要显式传递（例如共享摘要/记忆文件/引用链接）。

### 观点二：工具加载的核心矛盾 = “动态工具” vs “缓存稳定性”

这篇文章最有价值的点之一，是把 tool loading 的问题写成一个明确的结构性冲突：

- tools 是 API 顶层字段，模型对其做过专门训练，**可靠**。
- 但缓存前缀顺序通常是 system → tools → messages；tools 一变，后面所有 messages 缓存都失效。

OpenClaw 的工程取舍因此变得合理：**tools 列表保持不变**，换来约 **92%** 的缓存命中率（成本稳定），但牺牲了动态工具发现。

文章给了 3 条可执行的“中间解”：
1) **把工具描述移入 prompt/messages**：工具按需追加描述，避免破坏缓存前缀；代价是结构化可靠性下降，需要自己做解析/约束。
2) **本地能力用控制台 execute**：让“工具集”退化成永远只有一个工具（execute），模型直接写 shell/curl/psql；这与缓存完全兼容。
3) **远程复杂服务用 [[MCP]]**：需要鉴权、状态、持久连接时再用 MCP；两者组合覆盖绝大多数场景。

最终推荐的策略是“渐进式工具加载”：高频核心能力稳定在 tools 字段，低频工具通过 prompt 追加描述。

### 观点三：Skill 作为功能维度的工具组织

接口维度的工具查找（一个 API 一个工具）在规模增长时效率下降。**Skill 将多个工具的调用方法内聚在一起，按功能维度组织**：搜索空间从 N 个选项压缩到 3 个选项。Skill 也是工具调用知识的 Cache，避免每次都从头探索，可自我优化。

### 观点四：对话驱动 vs 任务驱动（主循环设计的“观测性”差异）

[[Agent主循环]] 的差异，本质是你把“什么当作一等公民”。

- **对话驱动**：聊天框既是容器又是输入输出；优点是门槛低、模型兼容性好。
- **任务驱动**：聊天框被降格为工具（只是一个事件源/输出通道）；Agent 的核心输出是**任务的思考链 + 行动轨迹**，因此可观测、可复盘、可自动验证。

文章也指出了现实阻力：当前模型主要按对话训练，RLHF 优化的是“回复满意度”，工具调用是后期能力，默认偏向直接回答而不是先调用工具。这意味着任务驱动往往要靠系统层护栏（强制 verify、强制工具调用、流程化 UI）来纠偏。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 追加式上下文是当前主流，缓存友好但天然引入“成本与任务脱钩”；压缩是缓解而非根治，任务隔离才是从源头解决话题混杂 | 高 | 追加式成本例子 + 83.5% 压缩阈值 + 任务隔离对比 |
| tools 字段的结构化可靠性与动态工具加载存在缓存冲突；一个务实的折中是：核心工具集稳定 + 低频工具 prompt 追加描述（渐进式加载） | 高 | tools 前缀失效机制 + 渐进式加载示意 |
| “本地 execute + 远程 MCP”是当前最实用的工具策略：execute 让工具集规模不再影响 cache，MCP 解决鉴权/状态/复杂协议 | 中 | 控制台 vs MCP 的分工论证 |
| 主循环选择决定系统可观测性：任务驱动把“思考链/轨迹/验证”变成一等公民，但需要对抗模型的对话训练倾向 | 中 | RLHF 倾向 + 任务驱动示意 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[上下文管理]] | concept | 新增 | 追加式上下文、压缩策略、任务隔离三种范式 |
| [[工具加载]] | concept | 新增 | tools 字段与 prompt 嵌入的缓存冲突及解决 |
| [[工具查找]] | concept | 新增 | 接口维度 vs 功能维度，Skill 的本质与作用 |
| [[Agent主循环]] | concept | 新增 | 对话驱动 vs 任务驱动的设计取舍 |
| [[OpenClaw]] | entity | 新增 | 互联网搜索团队的 Agent 参考架构分析对象 |
| [[Claude-Code]] | entity | 新增 | Anthropic 的 Agent 产品，追加式上下文代表 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[互联网搜索团队]] | entity | 新增 | 文章作者团队 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[Agent架构设计]] 的四个关键决策维度
- **丰富了** [[Claude-Code]] 的内部架构理解（上下文压缩、工具加载策略）

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 基础 / Foundation | [[AI Agent框架]] | 本文提供架构决策分析，框架实现参考另一篇文章 |
| 扩展 / Extends | [[上下文工程]] | 上下文管理是上下文工程的核心组成部分 |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增 4 个核心概念（上下文管理、工具加载、工具查找、主循环设计） |
| 新增实体 / New Entities | 新增 2 个实体（OpenClaw、Claude Code） |
| 深化理解 / Deepened Understanding | 拆解了主流 Agent 产品的架构决策，为实际设计提供参考 |

## 可进一步探索的问题 / Further Exploration Questions

1. **任务隔离的跨任务上下文关联**：如何设计有效的任务间信息传递机制？
2. **模型对话训练倾向的改进**：未来模型是否可能原生支持任务驱动模式？
3. **Skill 的自动化构建**：如何让 Agent 自动从成功经验中构建 Skill？

## 摘录原文 / Notable Quotes

> 构建 Agent 需要做一系列架构决策：上下文怎么管理？工具怎么加载？工具怎么查找？Agent 的主循环围绕什么来设计？这些决策没有标准答案，但每个选择都有明确的代价。
> — 从 OpenClaw 看 Agent 架构设计

> 任务隔离的优势是彻底消除了话题混杂问题，每个任务的上下文成本与其自身的复杂度成正比。代价是放弃了跨任务的上下文连贯性。
> — 从 OpenClaw 看 Agent 架构设计

> 工具描述从 tools 字段移入 prompt 后，格式可靠性取决于工具类型。本地能力用控制台，远程能力用 MCP，二者组合覆盖绝大部分场景。
> — 从 OpenClaw 看 Agent 架构设计

## 来源依据 / Sources

- [[raw/articles/从 OpenClaw 看 Agent 架构设计.md]] - 主要来源

## 相关页面 / Related Pages

- [[上下文管理]] - Agent 架构四大决策之一
- [[工具加载]] - Agent 架构四大决策之一
- [[工具查找]] - Agent 架构四大决策之一
- [[Agent主循环]] - Agent 架构四大决策之一
- [[AI Agent框架]] - 本文理论基础的姐妹篇
- [[Claude-Code]] - 文中分析的 Agent 产品之一

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
