---
title: ToolRet / 检索模型工具检索能力的基准评测
type: summary
created: 2026-04-18
updated: 2026-04-21
sources:
- '[raw/papers/extracted/WebAgent-tool.txt]'
links:
- '[[Tool-Retrieval]]'
- '[[IR-Models]]'
- '[[TOOLRET-Benchmark]]'
tags:
- 摘要
- 工具检索
- 基准评测
- 信息检索模型
---
# ToolRet / 检索模型工具检索能力的基准评测

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | WebAgent-tool_tool_usage_2503.01763.pdf |
| **类型 / Type** | 学术论文 / Academic Paper |
| **来源 / Origin** | arXiv cs.CL |
| **作者 / Author** | Zhengliang Shi, Yuhan Wang, Lingyong Yan, Pengjie Ren, Shuaiqiang Wang, Dawei Yin, Zhaochun Ren (Shandong University, Baidu, Leiden University) |
| **发布日期 / Published Date** | 2025-05-26 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | `raw/papers/extracted/WebAgent-tool.txt` |
## 一句话总结 / One-Sentence Summary

TOOLRET基准揭示即使在传统IR基准表现优秀的检索模型，在工具检索任务上表现也较差，提出200K+训练数据集显著优化IR模型的工具检索能力。


## 核心观点 / Core Arguments

### 观点一 / Argument 1：现有工具学习基准的检索简化问题

现有工具学习基准简化了检索步骤，通常手动预选10-20个相关工具，与真实世界场景差距很大。关键发现表明当用检索工具替换官方标注工具集时，智能体性能显著下降，即使是colbertv2等强检索器也难以有效检索目标工具。这揭示了传统IR模型在工具检索任务上的根本性挑战。

### 观点二 / Argument 2：TOOLRET基准的规模与评估设计

TOOLRET基准包含7.6K diverse retrieval tasks和43K tools corpora，数据来源于AI会议发布的工具使用智能体基准、AppBench、ToolLens等会议资源以及HuggingFace开源社区。评估设置涵盖五种IR模型类型、多种实验设置和标准化检索任务格式，系统性地测试检索模型在工具检索上的表现。

### 观点三 / Argument 3：性能差距的根因分析与训练数据解决方案

即使最强模型NV-embedd-v1在传统IR上表现强，在TOOLRET上nDCG@10仅33.83，性能差距源于两大因素：术语重叠低（查询与目标工具之间的术语重叠低）和任务转移（从传统信息搜索到工具检索的任务转移）。为解决此问题，研究者提出200K+ retrieval tasks训练数据集，包括ToolACE、APIGen、ToolBench的训练集，每任务配对10个负样本工具，目标感知策略补充指令。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| **传统IR模型在工具检索上表现较差** | 高 | TOOLRET基准评测结果：最强模型nDCG@10仅33.83 |
| **术语重叠低是性能差距主因之一** | 高 | 论文分析发现查询与目标工具之间的术语重叠显著低于传统IR任务 |
| **任务转移导致IR模型泛化失败** | 高 | 从传统信息搜索到工具检索的任务转移是核心挑战 |
| **200K+训练数据可显著提升工具检索性能** | 高 | 论文实验证明该训练数据集能显著优化IR模型的工具检索能力 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Tool-Retrieval]] | concept | 新增 | 工具检索：从大量工具库中检索出与用户查询相关的工具的技术 |
| [[TOOLRET-Benchmark]] | concept | 新增 | TOOLRET基准：评估检索模型工具检索能力的大规模基准 |
| [[IR-Models]] | concept | 新增 | 信息检索模型：用于从大规模语料库中检索相关内容的模型 |
| [[Term-Overlap-Low]] | concept | 新增 | 低术语重叠：工具检索中查询与目标工具之间词汇重叠低的现象 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[ToolRet]] | entity | 新增 | 论文：Retrieval Models Aren't Tool-Savvy: Benchmarking Tool Retrieval for Large Language Models |
| [[TOOLRET-Benchmark]] | entity | 新增 | TOOLRET基准：包含7.6K任务和43K工具的评测基准 |
| [[NV-embedd-v1]] | entity | 新增 | 一种在传统IR上表现优秀的检索模型 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[Tool-Retrieval]] 的评估方法：提供大规模基准和系统性的评测方案
- **丰富了** [[IR-Models]] 的理解：揭示传统IR模型在工具检索任务上的局限性

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 支持 / Supports | [[Tool-Retrieval]] | 提供工具检索问题的系统性研究支持 |
| 扩展 / Extends | [[IR-Models]] | 扩展IR模型评估到工具检索这一新任务 |
| 矛盾 / Contradicts | - | 需标记：传统观点认为强IR模型可泛化到新任务，实际证据表明存在显著差距 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了4个概念：Tool-Retrieval、TOOLRET-Benchmark、IR-Models、Term-Overlap-Low |
| 新增实体 / New Entities | 新增了3个实体：ToolRet论文、TOOLRET-Benchmark、NV-embedd-v1 |
| 深化理解 / Deepened Understanding | 揭示传统IR模型在工具检索任务上的性能差距及根因 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **如何设计更适合工具检索的检索模型**：既然传统IR模型存在任务转移问题，如何设计专门针对工具检索优化的模型？
2. **术语重叠低问题的解决方案**：如何通过查询扩展或工具描述增强来缓解术语重叠低的问题？
3. **TOOLRET训练数据的可复现性**：200K+训练数据能否在其他工具检索场景中复现效果？

## 摘录原文 / Notable Quotes

> "Retrieval models aren't tool-savvy: even models that perform well on traditional IR benchmarks struggle with tool retrieval tasks."
> — ToolRet论文核心发现

> "When replacing official tool sets with retrieved tools, agent performance drops significantly, indicating a substantial gap between retrieval and tool use."
> — ToolRet论文关于检索-工具使用差距的发现

> "The 200K+ training dataset significantly improves IR models' tool retrieval capability, with retrieval benefits transferring to end-to-end task success rates."
> — ToolRet论文关于训练数据效果的发现

## 来源依据 / Sources

- [[raw/papers/extracted/WebAgent-tool.txt]] - 主要来源

## 相关页面 / Related Pages

- [[Tool-Retrieval]] - 核心相关概念页
- [[IR-Models]] - 相关概念页
- [[index]] - 索引页

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
