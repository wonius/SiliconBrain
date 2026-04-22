---
title: CzechAnaphora - Prompt vs Fine-Tuning for Czech Anaphora Resolution
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/CzechAnaphora_anaphora_resolution_2506.18091.txt]
links:
  - [[Coreference-Resolution]]
  - [[Instruction-Tuning]]
  - [[Fine-Tuning]]
tags: [摘要, 回指消解, 捷克语, 形态丰富语言, 微调]
---
# CzechAnaphora 摘要 / CzechAnaphora Summary

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | CzechAnaphora_anaphora_resolution_2506.18091.pdf |
| **类型 / Type** | 论文 / Conference Paper |
| **来源 / Origin** | arXiv:2506.18091v1 [cs.CL] |
| **作者 / Author** | Patrik Stano, Aleš Horák (Masaryk University NLP Centre) |
| **发布日期 / Published Date** | 2025-06-22 |
| **处理日期 / Processed Date** | 2026-04-21 |
| **原始路径 / Raw Path** | `raw/papers/extracted/CzechAnaphora_anaphora_resolution_2506.18091.txt` |

## 一句话总结 / One-Sentence Summary

在捷克语（形态丰富语言）回指消解任务上，微调的小型模型（mT5-large, 88%）显著优于提示工程方法（最高74.5%），证明任务特定微调在低资源语言场景下更为有效。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

捷克语作为形态丰富语言，其语法属性（性、数、格）编码在词形中，回指消解需要综合句法、语义和复杂变形范式的理解。回指分为两类：语法性回指通过句法手段建立链接（如关系代词"která"），而文本性回指需要语义理解（如人称代词"ho"）。研究基于布拉格依存树bank（PDTBC 1.0）构建了包含56,207个句子的捷克语回指消解数据集，标注了回指类型、先行语距离和语料库来源等元信息。

### 观点二 / Argument 2

提示工程方法使用6种指令微调LLM（Mistral Large 2 123B、LLaMA 3.1 70B、Aya 23 35B等），测试三种提示策略（问答、Yes/No、标签生成）和三种设置（零样本、一样本、三样本）。最佳结果是Mistral Large 2在三样本设置下达74.5%准确率。然而，提示方法严重依赖模型大小、提示设计质量，且输出格式不稳定，小型模型表现极差。

### 观点三 / Argument 3

微调方法使用序列到序列格式训练mT5模型（small、base、large）和Mistral 0.2，结果远超提示方法。即使紧凑的mT5-base（580M）也优于所有提示模型，mT5-large（1.2B）达88%准确率。消融分析显示：语法性回指准确率（平均90.9%）普遍高于文本性回指（67.7%），因为后者需要语义理解且缺乏规则化模式。先行语距离对准确率无显著影响，但回指在先行语内的情况准确率最低（71.3%）。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| mT5-large微调模型（88%）显著优于最佳提示模型（74.5%） | 高 | 论文第4节实验结果 |
| 即使mT5-base（580M）也优于所有提示LLM | 高 | 论文第4.2节Table 5 |
| 语法性回指比文本性回指更容易处理 | 中 | 论文第4.2节Table 6，mT5-large平均0.880分为语法性0.917 vs 文本性0.829 |
| 先行语距离对准确率无显著影响 | 中 | 论文第4.2节Table 7，距离0-5达89.9%，21-30达87.4% |
| 提示方法性能高度依赖模型大小和提示设计 | 中 | 论文第3.2节和4.1节讨论 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Morphologically-Rich-Languages]] | concept | 新增 | 形态丰富语言，捷克语通过词形编码语法属性 |
| [[Grammatical-Anaphora]] | concept | 新增 | 语法性回指，通过句法手段建立链接 |
| [[Textual-Anaphora]] | concept | 新增 | 文本性回指，需要语义理解 |
| [[Prompt-Engineering]] | concept | 更新 | 提示工程在回指消解中的局限性与适用场景 |
| [[Fine-Tuning]] | concept | 更新 | 微调方法在低资源语言任务中的优势 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[Prague-Dependency-Treebank]] | entity | 新增 | 布拉格依存树库，捷克语NLP核心资源 |
| [[mT5]] | entity | 新增 | 多语言T5模型，论文中表现最佳的微调基底 |
| [[Patrik-Stano]] | entity | 新增 | 论文作者，Masaryk大学NLP研究员 |
| [[Aleš-Horák]] | entity | 新增 | 论文作者，Masaryk大学NLP研究员 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[Coreference-Resolution]] 在形态丰富语言上的对比研究数据
- **丰富了** [[Fine-Tuning]] vs [[Prompt-Engineering]] 在特定任务上的系统性比较
- **扩展了** 对低资源语言NLP方法选择的实践指导

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 支持 / Supports | [[Fine-Tuning]] | 微调在特定任务上优于提示工程 |
| 扩展 / Extends | [[Coreference-Resolution]] | 首次在捷克语上进行系统对比 |
| 矛盾 / Contradicts | [[LLM-Scaling]] | 小模型微调优于大模型提示，挑战规模至上论 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了3个概念（形态丰富语言、语法性/文本性回指） |
| 新增实体 / New Entities | 新增了4个实体（数据集、模型、作者） |
| 深化理解 / Deepened Understanding | 提供了提示工程vs微调的首次系统性对比数据，改变了"越大越好"的认知 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **跨语言泛化研究**：在中文、日语等其他形态丰富语言上验证该结论的普适性
2. **混合方法探索**：是否能结合提示的灵活性和微调的高性能，设计hybrid框架
3. **形态丰富语言的提示优化**：针对捷克语特点设计专用提示模板是否能缩小与微调的差距
4. **数据集发布**：基于PDTBC 1.0的数据集是否可应用于其他回指消解研究

## 摘录原文 / Notable Quotes

> "While prompting yields promising few-shot results (up to 74.5% accuracy), the fine-tuned models, particularly mT5-large, outperform them significantly, achieving up to 88% accuracy while requiring fewer computational resources."
> — Stano & Horák, CzechAnaphora (2025)

> "These findings highlight a key trade-off between flexibility and performance. Prompting offers a low-barrier solution that does not require training infrastructure or labeled data, making it attractive for rapid prototyping."
> — Stano & Horák, CzechAnaphora (2025)

## 来源依据 / Sources

- [[raw/papers/extracted/CzechAnaphora_anaphora_resolution_2506.18091.txt]] - 主要来源

## 相关页面 / Related Pages

- [[Coreference-Resolution]] - 共指消解概念页
- [[Fine-Tuning]] - 微调方法概念页
- [[Prompt-Engineering]] - 提示工程概念页
- [[Morphologically-Rich-Languages]] - 形态丰富语言概念页
- [[Prague-Dependency-Treebank]] - 布拉格依存树库实体页

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
