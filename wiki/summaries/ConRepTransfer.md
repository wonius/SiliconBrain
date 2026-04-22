---
title: ConRepTransfer - Proactive Interference Reveals Working Memory Limits
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/ConRepTransfer_context_modeling_2506.08184.txt]
links:
  - [[LongContext]]
  - [[TaskMatters]]
  - [[EpisodicMemory]]
  - [[Faithfulness-context]]
tags: [摘要, 前摄干扰, 工作记忆, 上下文建模, LLM]
---
# ConRepTransfer 工作记忆摘要 / ConRepTransfer Summary

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | ConRepTransfer_context_modeling_2506.08184.pdf |
| **类型 / Type** | 论文 / Paper |
| **来源 / Origin** | arXiv:2506.08184v3 [cs.CL] |
| **作者 / Author** | Chupei Wang, Jiaqiu Vince Sun |
| **发布日期 / Published Date** | 2025-07-31 |
| **处理日期 / Processed Date** | 2026-04-21 |
| **原始路径 / Raw Path** | `raw/papers/extracted/ConRepTransfer_context_modeling_2506.08184.txt` |

## 一句话总结 / One-Sentence Summary

LLMs suffer from proactive interference similar to humans: retrieval accuracy declines log-linearly as semantically similar distractors accumulate, revealing a fundamental working memory bottleneck beyond mere context access.

LLM 遭受类似人类的前摄干扰：随着语义相似的干扰项累积，检索准确率呈对数线性下降，揭示了超越上下文访问的工作记忆瓶颈。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

The paper introduces the proactive interference (PI) paradigm from cognitive psychology to evaluate LLMs. By sequentially streaming semantically related key-value updates and querying only final values, they demonstrate that LLM retrieval accuracy declines log-linearly toward zero as interference accumulates - errors arise from retrieving previously overwritten values rather than search difficulty.

本文引入认知心理学中的前摄干扰（PI）范式来评估 LLM。通过顺序流式传输语义相关的键值更新并仅查询最终值，他们证明 LLM 检索准确率随干扰累积而呈对数线性下降至零——错误源于检索先前覆盖的值，而非搜索困难。

### 观点二 / Argument 2

Interference effects are independent of input length. Even when controlling for context length, increasing the number of interfering items produces the same log-linear decline in retrieval accuracy. This demonstrates that input length and interference are separate factors affecting retrieval, challenging the common conflation of "search difficulty" with "interference."

干扰效应独立于输入长度。即使在控制上下文长度的情况下，增加干扰项数量也会产生相同的检索准确率对数线性下降。这表明输入长度和干扰是影响检索的独立因素，挑战了将"搜索困难"与"干扰"混为一谈的常见做法。

### 观点三 / Argument 3

Prompt engineering attempts to mitigate interference (e.g., instructing models to ignore earlier input) yield limited success. Unlike humans who can actively suppress outdated associations, LLMs exhibit no meaningful capacity for selective modulation of retrieval processes under interference, suggesting a fundamental architectural limitation rather than a remediable processing strategy.

提示工程尝试减轻干扰（如指示模型忽略早期输入）效果有限。与能够主动抑制过时关联的人类不同，LLM 在干扰下对检索过程的选择性调节能力有限，表明这是基本的架构限制，而非可弥补的处理策略。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| LLM 检索准确率随干扰量增加呈对数线性下降 | 高 | 跨所有测试模型的统一模式 |
| 干扰效应与输入长度独立 | 高 | 控制条件实验验证 |
| 提示工程对减轻干扰效果有限 | 高 | 显式标记过时信息的实验 |
| 更大的模型（更高参数）具有更高的抗干扰能力 | 高 | IES（抗干扰耐受度分数）与模型规模相关 |
| 上下文窗口长度对抗干扰能力无显著影响 | 高 | 统计结果 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Proactive-Interference]] | concept | 新增 | 前摄干扰：先前信息干扰新信息检索的认知现象 |
| [[Interference-Endurance-Score]] | concept | 新增 | IES 指标：量化模型抗干扰能力 |
| [[Working-Memory-Bottleneck]] | concept | 新增 |超越上下文访问的工作记忆限制 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[PI-LLM]] | entity | 新增 | 前摄干扰 LLM 评估基准 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[LongContext]] 关于长上下文建模中干扰问题的研究
- **补充了** [[TaskMatters]] 关于上下文-记忆冲突的发现
- **扩展了** [[EpisodicMemory]] 关于人类启发的记忆机制在 LLM 中的局限性

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 支持 / Supports | [[LongContext]] | 两者都研究上下文长度对 LLM 的影响 |
| 矛盾 / Contradicts | - | 挑战了"更长上下文 = 更好检索"的假设 |
| 扩展 / Extends | [[TaskMatters]] | 提供更细粒度的干扰分析 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 前摄干扰范式、抗干扰耐受度分数、工作记忆瓶颈 |
| 新增实体 / New Entities | PI-LLM 评估基准 |
| 深化理解 / Deepened Understanding | LLM 记忆系统中干扰问题的系统性分析 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **如何增强 LLM 的抗干扰能力？** 需要探索新的架构修改或训练方法
2. **主动遗忘机制**：人类的工作记忆能够主动抑制过时关联，LLM 能否学习类似机制？
3. **架构设计**：Transformer 注意力机制是否本质上是干扰易感的？
4. **评估标准**：如何将 IES 整合到 LLM 能力评估标准中？

## 摘录原文 / Notable Quotes

> "Interfering information consistently and substantially degrades LLMs' retrieval performance. Errors are dominated by retrieving prior interfering values—even when the correct answer is clearly cued and appears near the end of the input."
> — ConRepTransfer Paper

> "LLMs cannot reliably suppress competing cues, suggesting a working memory bottleneck beyond mere context access."
> — ConRepTransfer Paper

> "Anti-interference capacity varies sharply across models, making it a useful discriminative trait."
> — ConRepTransfer Paper

## 来源依据 / Sources

- [[raw/papers/extracted/ConRepTransfer_context_modeling_2506.08184.txt]] - 主要来源

## 相关页面 / Related Pages

- [[LongContext]] - 长上下文高效训练
- [[TaskMatters]] - 上下文-记忆冲突
- [[EpisodicMemory]] - 情景记忆机制
- [[Faithfulness-context]] - LLM 记忆综合框架

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
