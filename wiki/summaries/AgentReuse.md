---
title: AgentReuse - Plan Reuse Mechanism for LLM-Driven Agents
type: summary
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]]'
links:
- '[[LLM-Agent-Planning]]'
- '[[Task-Decomposition]]'
- '[[Memory-Augmented-Planning]]'
tags:
- summary
- planning
- latency-reduction
- plan-reuse
- semantic-cache
---
# AgentReuse: Plan Reuse Mechanism for LLM-Driven Agents 摘要

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | PlanReuse_planning_2512.21309.pdf |
| **类型 / Type** | 论文 / Journal Paper (计算机研究与发展) |
| **来源 / Origin** | arXiv:2512.21309v2 [cs.MA] 25 Dec 2025 |
| **作者 / Author** | Guopeng Li, Ruiqi Wu, Haisheng Tan (University of Science and Technology of China) |
| **发布日期 / Published Date** | 2025-12-25 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | [[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]] |

## 一句话总结 / One-Sentence Summary

AgentReuse 通过意图分类和关键参数识别实现 LLM 驱动的智能体计划复用，在真实数据集上达到 93% 有效复用率、F1 0.9718、准确率 0.9459，将延迟降低 93.12%。

AgentReuse achieves 93% effective plan reuse rate, F1 0.9718, accuracy 0.9459 through intent classification and key parameter identification for LLM-driven agents, reducing latency by 93.12%.

## 核心观点 / Core Arguments

### 观点一 / Argument 1

LLM 驱动智能体在处理用户请求时，计划生成延迟可达到数十秒，严重影响用户体验。真实数据集分析表明，LLM 驱动智能体接收的请求中约 30% 是相同或相似的。通过复用先前生成的计划来减少延迟是有效方法，但准确界定请求文本之间的相似性存在困难。

When LLM-driven agents process user requests, plan generation latency can reach tens of seconds, significantly degrading user experience. Analysis of real-world datasets shows that approximately 30% of requests received by LLM-driven agents are identical or similar. Reducing latency by reusing previously generated plans is an effective method, but accurately defining similarity between request texts is challenging.

### 观点二 / Argument 2

AgentReuse 面临三个主要挑战：如何定义请求相似性（关键参数不同但任务类型相同时应判定为相似）、如何识别关键参数（需要语义感知的参数识别而非字符串匹配）、如何正确有效地复用计划（将非结构化文本计划转换为结构化执行计划）。

AgentReuse faces three main challenges: how to define request similarity (when key parameters differ but task types are the same, they should be judged as similar), how to identify key parameters (requiring semantic-aware parameter identification rather than string matching), and how to correctly and effectively reuse plans (converting unstructured text plans to structured execution plans).

### 观点三 / Argument 3

AgentReuse 利用语义相似性和差异来评估请求相似性并实现计划复用：通过意图分类将请求分类到不同类别，在类别内进行参数提取和相似性定义；移除关键参数后计算相似度；使用结构化格式存储计划，支持参数替换和复用。在 SMP 数据集（2664 个任务请求）上的实验表明，该方法达到 93% 有效复用率。

AgentReuse evaluates request similarity and enables plan reuse by leveraging semantic similarity and differences: classifying requests into different categories through intent classification, performing parameter extraction and similarity definition within categories; calculating similarity after removing key parameters; storing plans in structured format to support parameter replacement and reuse. Experiments on the SMP dataset (2664 task requests) show the method achieves 93% effective reuse rate.

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| AgentReuse 达到 93% 有效计划复用率，F1 分数 0.9718，准确率 0.9459 | 高 | SMP 数据集实验结果 |
| 与无复用相比，AgentReuse 降低延迟 93.12%；与 GPTCache 相比降低 60.61% | 高 | 性能对比实验 |
| 额外开销可控：约 100 MB VRAM、每请求 <1 MB 内存、<10 ms 延迟 | 中 | 成本分析实验 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Plan-Reuse]] | concept | 新增 | LLM 智能体计划复用机制 |
| [[Semantic-Cache]] | concept | 新增 | 基于语义相似性的缓存方法 |
| [[Intent-Based-Retrieval]] | concept | 新增 | 基于意图分类的检索方法 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[SMP-Dataset]] | entity | 新增 | 中文人机对话技术评测数据集 |
| [[GPTCache]] | entity | 新增 | LLM 响应缓存开源工具 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[LLM-Agent-Planning]] 的延迟优化方面
- **丰富了** [[Memory-Augmented-Planning]] 的缓存和复用策略

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[LLM-Agent-Planning]] | 提出计划复用优化延迟的具体方法 |
| 支持 / Supports | [[Memory-Augmented-Planning]] | 通过缓存实现记忆增强 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了 3 个概念（Plan-Reuse, Semantic-Cache, Intent-Based-Retrieval） |
| 新增实体 / New Entities | 新增了 2 个实体（SMP-Dataset, GPTCache） |
| 深化理解 / Deepened Understanding | 补充了 LLM 智能体延迟优化的具体技术方案 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **多意图分类**：用户单句包含多个任务时（如"降低右前车窗、播放音乐"）如何处理？
2. **无服务器架构**：在容器化执行环境中如何实现更准确的结构化计划复用？
3. **跨语言扩展**：如何将方法从中文扩展到其他语言？

## 摘录原文 / Notable Quotes

> "About 30% of task requests in LLM-driven agents are semantically identical or similar."
> — AgentReuse Paper

> "AgentReuse achieves effective plan reuse rate of 93%, F1 score of 0.9718, and accuracy of 0.9459."
> — AgentReuse Paper

## 来源依据 / Sources

- [[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]] - 主要来源

## 相关页面 / Related Pages

- [[LLM-Agent-Planning]] - LLM 智能体规划概念
- [[Task-Decomposition]] - 任务分解概念
- [[Memory-Augmented-Planning]] - 记忆增强规划

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
