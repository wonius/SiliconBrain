---
title: ConvSearch-R1 - Self-Driven Reasoning-Enhanced Query Reformulation
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/ConvSearch-R1_conversational_search_2505.15776.txt]
links:
  - [[Conversational-Search]]
  - [[Query-Reformulation]]
  - [[Self-Distillation]]
  - [[Reasoning-Enhanced]]
tags: [摘要, 会话搜索, 查询改写, 强化学习, 自驱动]
---

# ConvSearch-R1 - Self-Driven Reasoning-Enhanced Query Reformulation 摘要

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | ConvSearch-R1_conversational_search_2505.15776.pdf |
| **类型 / Type** | 论文 / Academic Paper |
| **来源 / Origin** | arXiv:2505.15776v2 (cs.CL), 2025-09-14 |
| **作者 / Author** | (Alibaba Tongyi Lab) |
| **发布日期 / Published Date** | 2025-09-14 |
| **处理日期 / Processed Date** | 2026-04-21 |
| **原始路径 / Raw Path** | `raw/papers/extracted/ConvSearch-R1_conversational_search_2505.15776.txt` |

## 一句话总结 / One-Sentence Summary

ConvSearch-R1 是首个自驱动会话查询改写框架，完全消除对外部 rewrite supervision 的依赖，在 TopiOCQA 上使用 3B 模型超越 SOTA 超过 10%。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

**现有 CQR 方法受限于两个关键约束：高成本外部标注依赖 + rewrite 模型与 retriever 的对齐不足。** 现有方法需要人工标注或从大模型蒸馏的显式 rewrite 监督，以及外部标注数据的初始化，导致对标注质量的不稳定依赖和改写模型与下游 retriever 之间的对齐不足。

### 观点二 / Argument 2

**ConvSearch-R1 通过自驱动框架和两阶段对齐机制解决这两个问题。** (1) Self-Driven Policy Warm-Up (SDPWU)：利用模型的 few-shot 推理能力结合检索排序信号，自蒸馏高质量改写数据，无需外部监督。(2) Retrieval-Guided RL (GRPO)：通过 Group Relative Policy Optimization 进一步对齐改写模型与 retriever。

### 观点三 / Argument 3

**自驱动 + 强化学习使小模型能够超越大模型。** 使用 3B 参数模型（LLaMA3.2-3B 和 Qwen2.5-3B）在 TopiOCQA 上超越使用 7B 模型的前 SOTA，不仅更成本高效，性能也更好。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| **首个自驱动会话查询改写框架** | 高 | 原文："first conversational query rewriting approach that completely eliminates dependency on external rewrite supervision" |
| **TopiOCQA 超越 SOTA 10.3%/10.7%** | 高 | 原文："improves by 10.3% and 10.7% on average across all metrics" |
| **3B 模型超越 7B 模型** | 高 | 原文："more cost-efficient but also delivers even better performance" |
| **无需人工 rewrite 或外部蒸馏数据** | 中 | 原文："without human rewrites or external distilled data" |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Conversational-Search]] | concept | 更新 | 补充了自驱动推理增强改写方法 |
| [[Query-Reformulation]] | concept | 更新 | 补充了无需外部监督的自驱动范式 |
| [[Self-Distillation]] | concept | 更新 | 补充了检索信号引导的自蒸馏 |
| [[Reasoning-Enhanced]] | concept | 更新 | 补充了推理增强在查询改写的应用 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[ConvSearch-R1]] | entity | 更新 | 更新为 v2 格式，补充两阶段对齐机制 |
| [[TopiOCQA]] | entity | 新增 | 会话搜索评测基准 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** `[[Conversational-Search]]` 的具体技术路径——自驱动推理增强改写
- **丰富了** `[[Query-Reformulation]]` 在无需外部监督场景的实现

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 技术类比 | [[Self-Distillation]] | ConvSearch-R1 的 SDPWU 是检索信号引导的自蒸馏 |
| 互补 / Complements | [[IntentClass]] | 共享多轮对话理解的核心机制 |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 更新 4 个（Conversational-Search、Query-Reformulation、Self-Distillation、Reasoning-Enhanced） |
| 新增实体 / New Entities | 新增 1 个（TopiOCQA） |
| 深化理解 / Deepened Understanding | 补充了 2 个方面（自驱动范式、强化学习对齐） |

## 可进一步探索的问题 / Further Exploration Questions

1. **跨任务迁移**：自驱动框架能否迁移到其他任务（意图分类、实体链接）？
2. **长对话链**：推理增强方法在更长对话链上的效果如何？
3. **多语言泛化**：方法在不同语言上的泛化能力如何？

## 摘录原文 / Notable Quotes

> "ConvSearch-R1 is the first conversational query rewriting approach that completely eliminates dependency on external rewrite supervision."
> — ConvSearch-R1 Abstract

> "ConvSearch-R1, using Llama3.2-3B and Qwen2.5-3B as backbones, improves by 10.3% and 10.7% on average across all metrics...while using smaller language models and no external supervision."
> — ConvSearch-R1 Abstract

## 来源依据 / Sources

- `raw/papers/extracted/ConvSearch-R1_conversational_search_2505.15776.txt` - 主要来源（PyMuPDF 提取）

## 相关页面 / Related Pages

- [[Conversational-Search]] - 会话搜索
- [[Query-Reformulation]] - 查询改写
- [[Self-Distillation]] - 自蒸馏
- [[Reasoning-Enhanced]] - 推理增强

---

*摘要生成时间 / Summary Generated：2026-04-21*
*处理者 / Processed by：LLM (wiki-ingest v2)*
