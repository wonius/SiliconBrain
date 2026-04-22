---
title: HiAttention - Pichay Demand Paging for LLM Context Windows
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/HiAttention_context_modeling_2603.09023.txt]
links:
  - [[上下文管理]]
  - [[LongContext]]
  - [[Memory-Augmented-Planning]]
tags: [摘要, 上下文窗口, 请求分页, 虚拟内存, 内存层级]
---
# HiAttention 内存层级摘要 / HiAttention Summary

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | HiAttention_context_modeling_2603.09023.pdf |
| **类型 / Type** | 论文 / Paper (Systems) |
| **来源 / Origin** | arXiv:2603.09023v1 [cs.OS] |
| **作者 / Author** | Tony Mason (University of British Columbia, Georgia Institute of Technology) |
| **发布日期 / Published Date** | 2026-03-09 |
| **处理日期 / Processed Date** | 2026-04-21 |
| **原始路径 / Raw Path** | `raw/papers/extracted/HiAttention_context_modeling_2603.09023.txt` |

## 一句话总结 / One-Sentence Summary

The paper argues that LLM context windows are akin to L1 cache, not memory, and presents Pichay—a demand paging system for LLM context windows that reduces context consumption by up to 93% through virtual memory-style eviction and fault-driven page pinning.

本文认为 LLM 上下文窗口类似于 L1 缓存而非内存，并提出 Pichay——一种用于 LLM 上下文窗口的请求分页系统，通过虚拟内存风格的驱逐和故障驱动的页面固定将上下文消耗减少高达 93%。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

The context window is not memory but L1 cache. Across 857 production sessions and 4.45 billion effective input tokens, 21.8% of tokens are structural waste: unused tool schemas (11.0%), duplicated content (2.2%), and stale tool results (8.7%) reprocessed at 84.4x median amplification. The field's response to context limits—making L1 bigger—is analogous to building more physical RAM instead of inventing virtual memory.

上下文窗口不是内存而是 L1 缓存。在 857 个生产会话和 44.5 亿有效输入 token 中，21.8% 是结构性浪费：未使用的工具模式（11.0%）、重复内容（2.2%）和过时的工具结果（8.7%），以 84.4 倍的中位放大率重新处理。该领域对上下文限制的回应——让 L1 更大——类似于建造更多物理 RAM 而不是发明虚拟内存。

### 观点二 / Argument 2

Pichay implements demand paging for LLM context windows as a transparent proxy between client and inference API. It distinguishes garbage collection (removing ephemeral tool output) from paging (evicting addressable content that can be faulted back in), detects page faults when the model re-requests evicted content, and pins working-set pages identified by fault history.

Pichay 实现了 LLM 上下文窗口的请求分页，作为客户端和推理 API 之间的透明代理。它区分垃圾收集（删除临时工具输出）和分页（驱逐可故障恢复的可寻址内容），在模型重新请求被驱逐内容时检测页面故障，并固定由故障历史识别的 工作集页面。

### 观点三 / Argument 3

The paper proposes a full four-level memory hierarchy for LLM systems: L1 (generation window), L2 (working set, demand-paged and pinned), L3 (session history, compressed with declared losses), and L4 (cross-session persistent memory). In production deployment over 681 turns, Pichay reduces context consumption by up to 93% (5,038KB to 339KB) while maintaining a 0.0254% fault rate.

本文为 LLM 系统提出了完整的四级内存层级：L1（生成窗口）、L2（工作集，需求分页和固定）、L3（会话历史，压缩并声明损失）、L4（跨会话持久内存）。在 681 回合的生产部署中，Pichay 将上下文消耗减少高达 93%（从 5,038KB 降至 339KB），同时保持 0.0254% 的故障率。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 21.8% 上下文 token 是结构性浪费 | 高 | 857 个生产会话的实证分析 |
| Pichay 将上下文消耗减少高达 93% | 高 | 生产部署结果 |
| 0.0254% 故障率（离线重放） | 高 | 140 万次模拟驱逐测试 |
| 极端压力下系统仍可运行但出现颠簸 | 中 | 681 回合会话的极端案例 |
| 四级内存层级架构可行 | 高 | L1-L3 已部署 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Context-Window-L1-Cache]] | concept | 新增 | 上下文窗口作为 L1 缓存的类比 |
| [[Demand-Paging]] | concept | 新增 | 虚拟内存风格的请求分页 |
| [[ Pichay]] | concept | 新增 | LLM 上下文分页系统 |
| [[Fault-Driven-Pinning]] | concept | 新增 | 基于故障的页面固定策略 |
| [[LLM-Memory-Hierarchy]] | concept | 新增 | LLM 系统的四级内存层级 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[ Pichay]] | entity | 新增 | 请求分页系统本身 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[LongContext]] 关于长上下文训练的内存效率研究
- **补充了** [[Faithfulness-context]] 关于外部记忆和上下文管理的讨论
- **补充了** [[ConRepTransfer]] 关于工作记忆限制的研究

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[LongContext]] | 从训练扩展到推理的上下文管理 |
| 互补 / Complements | [[Faithfulness-context]] | 记忆系统的工程实现 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | Pichay 系统、需求分页、故障驱动固定、四级内存层级 |
| 实证数据 / Empirical Data | 21.8% 结构性浪费、93% 上下文减少 |
| 深化理解 / Deepened Understanding | LLM 上下文管理与传统 OS 虚拟内存的类比 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **L4 跨会话记忆**：如何实现持久化跨会话内存的检索和管理？
2. **协作清理机制**：如何让模型主动释放冷页面和请求缓存故障？
3. **注意力成本优化**：四级层级如何影响注意力计算的二次成本？
4. **评估标准**：如何衡量不同上下文管理策略的长期效果？

## 摘录原文 / Notable Quotes

> "The context window is not memory. It is L1 cache—a small, fast, expensive resource that the field treats as the entire memory system."
> — HiAttention Paper

> "21.8% of tokens are structural waste from three sources: unused tool schemas (11.0%), duplicated content (2.2%), and stale tool results (8.7%)"
> — HiAttention Paper

> "The key observation is that the problems the field faces—context limits, attention degradation, cost scaling, lost state across sessions—are virtual memory problems wearing different clothes."
> — HiAttention Paper

## 来源依据 / Sources

- [[raw/papers/extracted/HiAttention_context_modeling_2603.09023.txt]] - 主要来源

## 相关页面 / Related Pages

- [[LongContext]] - 长上下文训练
- [[Faithfulness-context]] - LLM 记忆综合框架
- [[ConRepTransfer]] - 工作记忆限制

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
