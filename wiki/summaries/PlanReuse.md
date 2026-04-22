---
title: PlanReuse - Plan Reuse Mechanism for LLM-Driven Agent
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/PlanReuse_planning_2512.21309.txt]
links:
  - [[Plan-Reuse]]
  - [[LLM-Agent]]
  - [[Latency-Optimization]]
tags: [摘要, 计划复用, LLM智能体, 语义缓存, 延迟优化]
---

# PlanReuse / LLM驱动智能体的计划复用机制

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | PlanReuse_planning_2512.21309.pdf |
| **类型 / Type** | 学术论文 / Academic Paper |
| **来源 / Origin** | arXiv cs.MA |
| **作者 / Author** | Guopeng Li, Ruiqi Wu, Haisheng Tan (USTC) |
| **发布日期 / Published Date** | 2025-12-25 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | `raw/papers/extracted/PlanReuse_planning_2512.21309.txt` |

## 一句话总结 / One-Sentence Summary

AgentReuse通过意图分类和参数识别，在~30%请求可复用的场景下实现93%有效计划复用率，将延迟降低93.12%。

AgentReuse achieves 93% effective plan reuse rate and reduces latency by 93.12% through intent classification and parameter identification, leveraging that ~30% of requests are reusable.

## 核心观点 / Core Arguments

### 观点一 / Argument 1

LLM驱动智能体面临计划生成的高延迟问题：使用GPT-4生成"预订后天合肥到北京机票"计划的延迟约25秒，消耗2015 tokens，成本$0.073。实际数据分析显示约30%的用户请求在语义上相同或相似，理论上可通过复用已生成的计划来减少延迟。然而，由于自然语言表达多样性、计划文本非结构化，以及关键参数差异（如时间、地点），直接复用响应会导致错误结果。

LLM-driven agents face high latency in plan generation: generating a plan for "book a ticket from Hefei to Beijing for the day after tomorrow" using GPT-4 incurs ~25s latency, consuming 2015 tokens at $0.073. Analysis shows ~30% of user requests are semantically identical or similar, theoretically allowing plan reuse. However, natural language diversity, unstructured plan text, and key parameter differences (time, location) mean directly reusing responses causes errors.

### 观点二 / Argument 2

AgentReuse提出三个核心挑战及解决方案：第一，通过意图分类（Intent Classification）在同一意图类别内检索，实现请求相似性定义；第二，利用语义差异识别关键参数（如"后天"vs"明天"、"合肥"vs"长沙"），实现参数提取和替换；第三，通过结构化计划表示，将非结构化计划文本转换为可执行的步骤结构（Step, Description, Container, Input, Dependency, Output），支持有效复用。

AgentReuse proposes solutions for three core challenges: (1) Intent classification to retrieve within the same intent category for request similarity definition; (2) Using semantic differences to identify key parameters (e.g., "day after tomorrow" vs "tomorrow", "Hefei" vs "Changsha") for parameter extraction and replacement; (3) Structured plan representation converting unstructured text into executable steps (Step, Description, Container, Input, Dependency, Output) for effective reuse.

### 观点三 / Argument 3

实验结果表明AgentReuse在SMP数据集（2664个任务请求，23个意图类别）上实现93%有效计划复用率，F1分数0.9718，准确率0.9459。相比不使用复用机制，延迟降低93.12%；相比GPTCache，延迟降低60.61%。额外开销仅为约500MB VRAM、每请求<1MB内存、<10ms延迟（其中9.206ms为意图分类模型开销，因为个人助手已有该模型）。

Experimental results on SMP dataset (2664 requests, 23 intent categories) show AgentReuse achieves 93% effective plan reuse rate, F1 score 0.9718, accuracy 0.9459. Compared to no reuse: 93.12% latency reduction; compared to GPTCache: 60.61% latency reduction. Extra cost: ~500MB VRAM, <1MB memory per request, <10ms latency (9.206ms for intent classification, which is already used by personal assistants).

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 约30%用户请求在语义上可复用 | 高 | SMP数据集分析，AgentReuse论文 |
| 意图分类是高效计划复用的关键 | 高 | 在同一意图类别内检索显著提升准确率 |
| 关键参数识别使语义相似但参数不同的请求得以复用 | 高 | 参数提取后相似度从低提升到0.9718 F1 |
| 93%有效计划复用率，延迟降低93.12% | 高 | 实验数据：2664请求，180个非复用 |
| 额外开销可接受（<10ms延迟，约500MB VRAM） | 中 | 意图分类模型已被个人助手使用 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Plan-Reuse]] | concept | 新增 | LLM驱动智能体中复用已生成计划的技术 |
| [[Intent-Classification]] | concept | 新增 | 通过将请求分类到意图类别来识别可复用请求 |
| [[Semantic-Cache]] | concept | 更新 | 扩展语义缓存在计划复用中的应用 |
| [[Structured-Plan]] | concept | 新增 | 将非结构化计划文本转换为可执行步骤结构 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[AgentReuse]] | entity | 新增 | USTC提出的计划复用机制 |
| [[SMP]] | entity | 新增 | 中国中文人机对话技术评测数据集 |
| [[bert-base-chinese]] | entity | 新增 | 用于意图分类和参数识别的模型 |
| [[m3e-small]] | entity | 新增 | 用于文本向量化的模型（24M参数，512维） |
| [[FAISS]] | entity | 新增 | Facebook的向量相似度搜索库 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[LLM-Agent]] 关于如何减少计划生成延迟的方法
- **丰富了** [[Latency-Optimization]] 关于语义缓存和计划复用的技术
- **扩展了** [[Semantic-Cache]] 在LLM驱动智能体中的应用

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[LLM-Agent]] | 提出减少计划生成延迟的具体方法 |
| 支持 / Supports | [[Latency-Optimization]] | 实验验证93.12%延迟降低 |
| 扩展 / Extends | [[Semantic-Cache]] | 从响应缓存扩展到计划复用 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了计划复用、意图分类、结构化计划等4个概念 |
| 新增实体 / New Entities | 新增了AgentReuse、SMP等5个实体 |
| 深化理解 / Deepened Understanding | 首次系统研究LLM驱动智能体的计划复用问题 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **多意图分类**：当用户请求包含多个任务（如"降低右前窗、播放音乐"）时，如何进行并行计划复用？
2. **因果关系处理**：当句子存在因果关系（如"如果室温超过28度则开启空调"）时，如何保持计划复用的准确性？
3. **无服务器架构下的运行时环境**：在容器化环境中，如何利用容器追踪命令来构建更精确的结构化计划步骤？

## 摘录原文 / Notable Quotes

> "Analysis shows that about 30% of task requests in LLM-driven agents are semantically identical or similar. Therefore, caching the plans generated by the agent using the LLM and reusing previous plans when identical or similar requests arrive subsequently is an effective method to reduce response latency."
> — AgentReuse Paper, Section 1

> "AgentReuse achieves an effective plan reuse rate of 93%, F1 score of 0.9718, and accuracy of 0.9459 in evaluating request similarities, reducing latency by 93.12% compared to baselines without using the reuse mechanism."
> — AgentReuse Paper, Abstract

> "When there is no request similar to @_t in the cache, the LLM is called to generate a plan, which is then executed using tools to get response A_t, and ⟨emb(@_t), π_t, intent_t⟩ is stored in the cache."
> — AgentReuse Paper, Algorithm 1

## 来源依据 / Sources

- [[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]] - 主要来源

## 相关页面 / Related Pages

- [[Plan-Reuse]] - 计划复用相关概念
- [[LLM-Agent]] - LLM智能体相关概念
- [[Latency-Optimization]] - 延迟优化相关概念
- [[Semantic-Cache]] - 语义缓存相关概念
- [[AgentReuse]] - AgentReuse实体页

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*