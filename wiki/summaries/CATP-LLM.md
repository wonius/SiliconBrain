---
title: CATP-LLM - Cost-Aware Tool Planning with LLMs
type: summary
created: 2026-04-18
updated: 2026-04-20
sources: [raw/papers/extracted/CATP-LLM.txt]
links:
  - [[Tool Planning]]
  - [[Cost-Aware Tool Planning]]
  - [[Tool Planning Language]]
  - [[CAORL]]
  - [[Non-Sequential Planning]]
  - [[QoP]]
  - [[OpenCATP]]
tags: [摘要, 工具调用, 工具规划, 成本感知]
---

# CATP-LLM - Cost-Aware Tool Planning with LLMs 摘要

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | API-Bank_tool_usage_2411.16313.pdf |
| **类型 / Type** | 论文 / Academic Paper |
| **来源 / Origin** | arXiv:2411.16313v3 (cs.AI), 2025-07-13 |
| **作者 / Author** | Duo Wu, Jinghe Wang, Yuan Meng, Yanning Zhang, Le Sun, Zhi Wang (Tsinghua University) |
| **发布日期 / Published Date** | 2025-07-13 (v3) |
| **处理日期 / Processed Date** | 2026-04-20 |
| **原始路径 / Raw Path** | `raw/papers/extracted/CATP-LLM.txt` |

## 一句话总结 / One-Sentence Summary

CATP-LLM 通过工具规划语言（TPL）将工具和依赖编码为可训练 token，并使用成本感知的离线强化学习算法（CAORL）微调 LLM，在保持任务性能的同时实现 1.5%-93.9% 的 QoP 提升。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

**现有 LLM 工具规划方法忽略工具执行成本，导致生成代价超过收益的昂贵规划。** 工具执行不可避免地产生计算成本（执行时间、内存消耗）。现有方法仅关注规划性能指标，忽视了成本因素。这导致两个核心问题：(1) LLM 难以生成非顺序规划（non-sequential plans），即具有多个分支的工具计划以支持并行执行——尽管自然语言提示难以让 LLM 理解和生成逻辑非线性内容；(2) 简单规划和复杂规划之间存在性能-成本权衡（简单计划成本低但性能受限，复杂计划性能好但成本高）。此外，输入数据（如大图像）也会影响执行成本，使权衡更加复杂。

### 观点二 / Argument 2

**TPL（Tool Planning Language）将工具和依赖建模为 token，实现任意结构规划的可学习表示。** TPL 的核心设计：Anything as token——将工具 [T] = {[t1], [t2], ...} 和依赖 hDi = {hd1i, hd2i, ...} 建模为 token（类似词 token），可训练嵌入表示语义信息，新工具/依赖通过添加新 token 即可扩展；Plan as sequence——将任意工具计划（DAG 结构）编码为工具 token 和依赖 token 的序列，使 LLM 通过预测 token 序列即可生成多样化规划（包括并行分支结构）；Special tokens 描述结构信息——用特殊 token 标注规划的结构信息，帮助 LLM 生成复杂拓扑结构的规划。相比之下，现有方法（如 ControlLLM、HuggingGPT）用 JSON 格式嵌入自然语言演示，LLM 难以有效理解和生成非线性内容。

### 观点三 / Argument 3

**CAORL（Cost-Aware Offline Reinforcement Learning）通过上下文增强和专用奖励模型微调 LLM 以平衡性能和成本。** CAORL 引入上下文增强机制（context augmentation scheme）：在 LLM 决策时注入输入数据对执行成本的影响信息，使 LLM 能够感知当前规划的成本状态（如选择更便宜的工具）。基于高效离线 RL 算法，CAORL 用专用奖励模型引导 LLM 最大化规划性能的同时最小化执行成本。训练数据通过专门设计的数据生成方法产生。与粗粒度 RL 方法（如 TRICE、RLTF）相比，CAORL 在每个决策点（每添加一个工具时）都能感知规划质量，而非仅在规划执行完成后才获取反馈。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| **QoP 提升 1.5%-93.9%**（Llama2-7B vs GPT-4） | 高 | 摘要："1.5%-93.9% improvement in terms of plan quality" |
| **Llama2-7B 超越 GPT-4**（更高 QoP、更低执行成本、同等或更高任务性能） | 高 | 原文："CATP-LLM with the small Llama2-7B as backbone significantly outperforms GPT-powered methods" |
| **OpenCATP 数据集：11,100 个样本，含 2,400 个非顺序规划评估样本** | 高 | 原文："comprises 11,100 evaluation samples from diverse tasks" + "2,400 samples for the non-sequential planning evaluation" |
| **顺序规划 QoP 提升 2%-41%**，非顺序规划 QoP 提升 92%-499% | 高 | Table 2/3："1.02x-1.41x higher QoP"（顺序）"1.92x-5.99x higher QoP"（非顺序） |
| **TPL 支持大规模工具和依赖扩展**（通过 token 化） | 中 | 原文："support massive tools and dependencies" via tokenization |
| **CAORL 提供细粒度感知**（每个决策点感知规划质量） | 中 | 原文："CATP-LLM allows LLMs to access the plan quality each time a decision is made" |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Tool Planning Language]] | concept | 新增 | TPL，将工具和依赖编码为可训练 token，实现任意结构规划的可学习表示 |
| [[CAORL]] | concept | 新增 | Cost-Aware Offline Reinforcement Learning，上下文增强+专用奖励模型 |
| [[Cost-Aware Tool Planning]] | concept | 新增 | 考虑工具执行成本（时间、内存）的工具规划范式 |
| [[Non-Sequential Planning]] | concept | 新增 | 具有多个分支的工具计划，支持并行执行以降低成本 |
| [[QoP]] | concept | 新增 | Quality of Plan，基于任务性能和执行成本的统一规划质量度量 |
| [[OpenCATP]] | concept | 新增 | 首个成本感知规划评估数据集 |
| [[工具调用]] | concept | 更新 | 补充了成本感知的工具规划方法和 TPL 编码机制 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[CATP-LLM]] | entity | 更新 | Cost-Aware Tool Planning with LLMs 框架实体页，需更新为 v2 格式 |
| [[OpenCATP]] | entity | 新增 | 成本感知工具规划评估数据集 |
| [[Duo Wu]] | entity | 新增 | 清华大学研究人员，第一作者 |
| [[清华大学]] | entity | 更新 | 补充了 CATP-LLM 的作者单位 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** `[[工具调用]]` 中的规划质量度量——从仅关注任务性能扩展到考虑执行成本（QoP）
- **丰富了** `[[工具规划]]` 的非顺序规划能力——TPL 使 LLM 能够生成和理解逻辑非线性（多分支并行）的工具计划

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[工具调用]] | 引入成本感知维度和 TPL 编码方法 |
| 扩展 / Extends | [[工具规划]] | 解决了 LLM 难以生成非顺序规划的根本问题（TPL token 化） |
| 对比 / Contrasts | JSON-based 规划方法 | TPL 相比 JSON 格式更好地支持非线性规划（LLM 对 token 序列的理解优于自然语言指令） |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增 6 个概念（TPL、CAORL、Cost-Aware Tool Planning、Non-Sequential Planning、QoP、OpenCATP） |
| 新增实体 / New Entities | 新增 2 个实体（OpenCATP、Duo Wu）；更新 2 个实体（CATP-LLM、清华大学） |
| 深化理解 / Deepened Understanding | 补充了 3 个方面的信息（token 化规划表示、离线 RL 微调、成本-性能权衡优化） |

## 可进一步探索的问题 / Further Exploration Questions

1. **TPL 的 token 化方案如何选择最优嵌入维度？** 工具和依赖 token 的嵌入维度是否需要针对特定工具集调优？
2. **CAORL 的离线 RL 数据质量如何保证？** 离线 RL 的 distributional shift 问题是否在工具规划场景中表现突出？
3. **TPL 能否与其他 Agent 框架（如 ReAct、PlanBench）集成？** CATP-LLM 的 TPL 编码是框架特定的还是可迁移的？

## 摘录原文 / Notable Quotes

> "CATP-LLM with the small Llama2-7B as backbone significantly outperforms GPT-powered methods in terms of higher QoP, with significantly lower execution costs and higher or comparable task performance."
> — CATP-LLM Abstract

> "We design a tool planning language (TPL) to enhance the LLM for creating multi-branch non-sequential plans... Moreover, we propose a cost-aware offline reinforcement learning algorithm to fine-tune the LLM to optimize the performance-cost trade-off in tool planning."
> — CATP-LLM Abstract

## 来源依据 / Sources

- `raw/papers/extracted/CATP-LLM.txt` - 主要来源（PyMuPDF 提取）

## 相关页面 / Related Pages

- [[工具调用]] - 扩展了成本感知维度和 TPL 编码机制
- [[工具规划]] - 补充了非顺序规划的支持（TPL token 化）
- [[CAORL]] - 成本感知离线强化学习算法
- [[Tool Planning Language]] - TPL 语言设计
- [[QoP]] - 规划质量度量标准

---

*摘要生成时间 / Summary Generated：2026-04-20*
*处理者 / Processed by：LLM (wiki-ingest v2)*
