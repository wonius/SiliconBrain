---
title: MultiDocDialog - Taxonomy-Driven Multi-Document Synthetic Dialog Generation
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/MultiDocDialog_multiturn_dialogue_2409.11500.txt]
links:
  - [[Multi-Turn-Dialogue]]
  - [[Synthetic-Data]]
  - [[RAG]]
tags: [摘要, 多文档, 合成对话, 分类学驱动, RAG]
---
# MultiDocDialog / 多文档多轮合成对话生成

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | MultiDocDialog_multiturn_dialogue_2409.11500.pdf |
| **类型 / Type** | 学术论文 / Academic Paper |
| **来源 / Origin** | arXiv |
| **作者 / Author** | Young-Suk Lee, Chulaka Gunasekara, Danish Contractor, Ramón Fernandez Astudillo, Radu Florian (IBM Research) |
| **发布日期 / Published Date** | 2024-09-17 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | `raw/papers/extracted/MultiDocDialog_multiturn_dialogue_2409.11500.txt` |

## 一句话总结 / One-Sentence Summary

提出基于分类学驱动的多文档多轮合成对话生成技术，通过模仿真实世界的检索器使用方式生成多样化、连贯且答案正确的合成数据。

MultiDocDialog proposes a taxonomy-driven multi-document multi-turn synthetic dialog generation technique that mimics real-world retriever usage patterns to produce diverse, coherent, and factually correct synthetic data.

## 核心观点 / Core Arguments

### 观点一 / Argument 1

生成真实多文档对话面临三大核心挑战：问题多样性（需确保生成的问题类型多样）、对话流畅性（自然流畅且超越简单问答）、答案忠实性（基于文档而非模型参数生成）。这些问题在真实世界的RAG部署场景中尤为突出，因为用户会进行比较性、聚合性和多跳性查询，而非简单的直接问答。

Generating real multi-document dialogs faces three core challenges: question diversity (ensuring diverse question types), conversation fluency (natural and beyond simple Q&A), and answer faithfulness (grounded in documents rather than model parameters). These challenges are particularly prominent in real-world RAG deployment scenarios where users make comparative, aggregative, and multi-hop queries rather than simple direct questions.

### 观点二 / Argument 2

MultiDocDialog提出三大技术创新来解决上述挑战：分类学驱动的查询生成使用CoT（思维链）提示生成符合分类的问题，将初始查询分为Direct、Comparative、Aggregate、Unanswerable类型，后续查询分为Follow-up、Clarification、Correction类型；检索增强的多文档支持模仿真实RAG部署场景，每轮对话后更新检索文档，支持单文档和多文档检索；LLM-as-a-Judge过滤通过自一致性检查和LLM判断答案正确性，逐轮过滤不正确答案。

MultiDocDialog proposes three technical innovations: taxonomy-driven query generation using CoT prompting to produce questions conforming to taxonomies (initial: Direct, Comparative, Aggregate, Unanswerable; follow-up: Follow-up, Clarification, Correction); retrieval-augmented multi-document support mimicking real RAG scenarios with per-turn document updating; and LLM-as-a-Judge filtering for self-consistency checks and answer correctness validation.

### 观点三 / Argument 3

MultiDocDialog的对话生成流程通过初始查询→单文档检索→答案生成→后续查询→多文档检索→答案过滤的管道，实现了合成数据的高质量生成。在294个对话、712个用户-智能体轮次的数据集上，人类评估表明数据具有diverse、coherent、correct answers的特点。使用MERLINITE-7B和LLAMA-2-13B-CHAT微调的模型在CoQA、MultiDoc2Dial、QuAC、OR-QuAC基准上超越人类生成数据训练的模型。

The dialog generation pipeline (initial query → single-doc retrieval → answer generation → follow-up query → multi-doc retrieval → answer filtering) achieves high-quality synthetic data generation. On 294 dialogs with 712 user-agent turns, human evaluation confirms diversity, coherence, and answer correctness. Models fine-tuned with MERLINITE-7B and LLAMA-2-13B-CHAT outperform human-generated data on CoQA, MultiDoc2Dial, QuAC, and OR-QuAC benchmarks.

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 分类学驱动的查询生成显著提升问题多样性 | 高 | 论文实验显示基于分类学的生成问题类型分布更均匀 |
| 检索增强确保答案基于真实文档而非幻觉 | 高 | 通过模仿真实RAG场景，每轮更新检索文档保证答案忠实性 |
| 合成数据训练的模型超越人类生成数据训练的模型 | 高 | 在CoQA、MultiDoc2Dial、QuAC、OR-QuAC四个基准上验证 |
| LLM-as-a-Judge有效过滤不正确答案 | 中 | 逐轮过滤机制确保最终数据集质量 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Synthetic-Data]] | concept | 更新 | 补充了多文档对话场景下的合成数据生成方法 |
| [[Multi-Turn-Dialogue]] | concept | 更新 | 新增分类学驱动的多轮对话质量控制方法 |
| [[Document-Grounded]] | concept | 新增 | 文档接地对话的生成与评估框架 |
| [[LLM-as-a-Judge]] | concept | 新增 | 使用LLM评估合成数据质量的方法 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[MultiDocDialog]] | entity | 新增 | IBM Research提出的多文档多轮合成对话生成系统 |
| [[MERLINITE-7B]] | entity | 新增 | 用于微调的7B参数模型 |
| [[LLAMA-2-13B-CHAT]] | entity | 新增 | 用于微调的13B参数对话模型 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[Synthetic-Data]] 在多文档RAG场景下的合成数据生成方法
- **丰富了** [[Multi-Turn-Dialogue]] 关于如何确保对话多样性和答案正确性的技术细节
- **扩展了** [[RAG]] 系统中合成训练数据的生成范式

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[Synthetic-Data]] | 将合成数据生成扩展到多文档多轮对话场景 |
| 扩展 / Extends | [[RAG]] | 模拟真实RAG部署场景生成训练数据 |
| 支持 / Supports | [[Multi-Turn-Dialogue]] | 提供高质量多轮对话数据的生成方法 |
| 互补 / Complements | [[LLM-as-a-Judge]] | 使用LLM评估方法确保数据质量 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了Document-Grounded、LLM-as-a-Judge等4个概念 |
| 新增实体 / New Entities | 新增了MultiDocDialog、MERLINITE-7B、LLAMA-2-13B-CHAT等实体 |
| 深化理解 / Deepened Understanding | 补充了多文档场景下合成数据生成的三大挑战与解决方案 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **如何将MultiDocDialog的方法扩展到多模态文档场景？**：当前方法主要针对文本文档，如何处理包含表格、图表、图片的多文档场景？
2. **LLM-as-a-Judge的评估偏差问题**：使用LLM判断答案正确性可能引入偏好偏差，如何设计更鲁棒的过滤机制？
3. **合成数据与真实数据的最优混合比例**：在训练时如何平衡合成数据与人类标注数据的比例以获得最佳性能？

## 摘录原文 / Notable Quotes

> "The key challenge in generating multi-document dialogs is ensuring that the generated questions are diverse, the conversations are natural and beyond simple QA, and the answers are faithful to the source documents rather than to the model's parametric knowledge."
> — MultiDocDialog Paper, Section 1

> "We propose taxonomy-driven query generation using chain-of-thought prompting to produce questions conforming to predefined taxonomies. Initial queries are classified as Direct, Comparative, Aggregate, or Unanswerable, while follow-up queries are classified as Follow-up, Clarification, or Correction."
> — MultiDocDialog Paper, Section 3.1

> "Human evaluation indicates that the generated data is diverse, coherent, and contains correct answers. Models fine-tuned on our synthetic data outperform models trained on human-generated data on CoQA, MultiDoc2Dial, QuAC, and OR-QuAC benchmarks."
> — MultiDocDialog Paper, Section 5

## 来源依据 / Sources

- [[raw/papers/extracted/MultiDocDialog_multiturn_dialogue_2409.11500.txt]] - 主要来源

## 相关页面 / Related Pages

- [[Synthetic-Data]] - 合成数据生成的相关概念
- [[Multi-Turn-Dialogue]] - 多轮对话系统相关概念
- [[RAG]] - 检索增强生成相关技术
- [[Document-Grounded]] - 文档接地对话相关概念
- [[LLM-as-a-Judge]] - LLM评估方法相关概念

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
