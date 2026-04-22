---
title: ImprovingCoref - Reverse Training and Iterative Document Generation for LLM Coreference Resolution
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/ImprovingCoref_anaphora_resolution_2509.11466.txt]
links:
  - [[Coreference-Resolution]]
  - [[Reverse-Training]]
  - [[Iterative-Document-Generation]]
tags: [摘要, 共指消解, 反转训练, 迭代生成, LLM]
---
# ImprovingCoref 摘要 / ImprovingCoref Summary

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | ImprovingCoref_anaphora_resolution_2509.11466.pdf |
| **类型 / Type** | 论文 / Conference Paper |
| **来源 / Origin** | arXiv:2509.11466v1 [cs.CL] |
| **作者 / Author** | Yujian Gan, Yuan Liang, Yanni Lin, Juntao Yu (Queen Mary University, Guangxi Normal, Utrecht) |
| **发布日期 / Published Date** | 2025-09-14 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | `raw/papers/extracted/ImprovingCoref_anaphora_resolution_2509.11466.txt` |

## 一句话总结 / One-Sentence Summary

通过反转训练+联合推理改善QA模板方法，通过迭代文档生成消除幻觉并提升性能，为基于LLM的共指消解提供了完整有效的解决方案。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

现有基于LLM的共指消解方法面临两大问题：QA模板方法性能较弱，而文档模板方法虽然性能更好，但依赖一个关键假设——LLM不会产生幻觉。实际上幻觉很常见，特别是在语言复杂的文本中——例如LLM错误生成"a candle a candle"而非"a candle"，导致生成的文档与原文无法正确对齐，CoNLL分数从约89（排除幻觉结果）大幅降至59（包含幻觉结果）。

### 观点二 / Argument 2

针对QA模板的性能问题，论文提出反转训练（Reversed Training）利用共指关系的双向性。核心洞察来自"反转诅咒"（Reversal Curse）——LLM无法理解"A is B"和"B is A"的对称性。将"A refers to B"（输入A输出B）反转训练为"B refers to A"（输入B输出A），结合前向训练、后向训练和单例识别三种任务，并通过联合推理（Joint Inference）比较多个输出的权重来获得最终正确答案。消融实验证明移除任何组件都会降低CoNLL分数。

### 观点三 / Argument 3

针对文档模板的幻觉问题，论文提出迭代文档生成（Iterative Document Generation）——不再一次性生成整个文档的聚类ID，而是每步只生成一个提及的聚类ID，然后将预测的ID填充到指定位置，再处理下一个提及。这种方式大幅降低了LLM的生成难度，消除了幻觉（在所有数据集上达到100%的对齐检查通过率），同时Exact Match（EM）分数也达到100%，显著优于全文档生成的62.50%-92.11%EM。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 迭代文档生成完全消除幻觉，所有数据集100%通过对齐检查，EM达100% | 高 | 论文Table 3，OCF vs OCI对比 |
| 反转训练显著提升QA模板性能，LLAMA RCL在LIGHT数据集UA达89.29 | 高 | 论文Table 1，RCL vs SCL对比 |
| 文档模板优于QA模板，因为任务简化为预定义片段内的分类 | 中 | 论文第7.1节讨论 |
| QA模板在跨任务泛化和语言理解提升方面仍有不可替代的价值 | 中 | 论文第7.2节讨论 |
| 移除任何组件（联合推理、反转训练、链预测）都会降低性能 | 高 | 论文消融研究Table 2 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Reverse-Training]] | concept | 新增 | 反转训练，利用共指关系的双向性增加训练信息量 |
| [[Joint-Inference]] | concept | 新增 | 联合推理，比较前向/后向任务的多重输出权重 |
| [[Iterative-Document-Generation]] | concept | 新增 | 迭代文档生成，每步只处理一个提及以消除幻觉 |
| [[Hallucination]] | concept | 更新 | 幻觉问题在共指消解中的具体表现和解决方案 |
| [[Chain-Prediction]] | concept | 新增 | 链预测，训练LLM生成共指链而非单个提及 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[Yujian-Gan]] | entity | 新增 | 论文作者，Queen Mary University |
| [[Massimo-Poesio]] | entity | 新增 | 论文作者，共指消解领域权威 |
| [[OntoNotes]] | entity | 更新 | 论文使用的主要评估数据集 |
| [[CODI-CRAC]] | entity | 新增 | 论文使用的另一个评估数据集 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[Coreference-Resolution]] 在LLM时代的具体解决方法
- **丰富了** [[Hallucination]] 在特定任务（共指消解）中的表现和解决方案
- **扩展了** 对QA模板vs文档模板两种方法论的深入分析

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[Coreference-Resolution]] | 提供LLM时代共指消解的新技术方案 |
| 解决 / Solves | [[Hallucination]] | 迭代文档生成彻底消除共指消解中的幻觉问题 |
| 支持 / Supports | [[Reverse-Training]] | 首次在共指消解任务上验证反转训练的有效性 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了4个概念（反转训练、联合推理等） |
| 新增实体 / New Entities | 新增了4个实体（作者、数据集） |
| 深化理解 / Deepened Understanding | 系统解决了基于LLM共指消解的幻觉问题，并提升了QA模板方法的性能 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **跨语言验证**：该方法在非英语语言上的适用性如何，特别是形态丰富语言
2. **更大规模模型**：70B+参数模型上是否仍有相同效果
3. **端到端整合**：提及检测与共指消解联合训练的可行性
4. **混合方法**：结合QA模板的语言理解优势和文档模板的准确性

## 摘录原文 / Notable Quotes

> "Iterative Document Generation not only completely removes hallucinations of LLMs but also improves the final CoNLL score."
> — Gan, Liang, Lin, Yu & Poesio, ImprovingCoref (2025)

> "Reversed Training enhances the QA Template method, and Iterative Document Generation eliminates hallucinations with an improvement in task performance."
> — Gan, Liang, Lin, Yu & Poesio, ImprovingCoref (2025)

> "From a purely CR perspective, the Document Template is indeed better because the task is simpler and easier to train... However, the goal of CR research is not just to resolve coreferences but also to enhance the model's understanding of logical relationships in a language."
> — Gan, Liang, Lin, Yu & Poesio, ImprovingCoref (2025)

## 来源依据 / Sources

- [[raw/papers/extracted/ImprovingCoref_anaphora_resolution_2509.11466.txt]] - 主要来源

## 相关页面 / Related Pages

- [[Coreference-Resolution]] - 共指消解概念页
- [[Hallucination]] - 幻觉问题概念页
- [[Reverse-Training]] - 反转训练概念页
- [[Joint-Inference]] - 联合推理概念页
- [[Iterative-Document-Generation]] - 迭代文档生成概念页

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
