---
title: OverRefusal - Diagnosing and Mitigating Exaggerated Refusal Behaviors
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/OverRefusal_multiturn_dialogue_2510.08158.txt]
links:
  - [[LLM-Safety]]
  - [[Attention-Steering]]
tags: [摘要, 过度拒绝, LLM安全, 注意力转向]
---
# OverRefusal / 过度拒绝行为的诊断与缓解

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | OverRefusal_multiturn_dialogue_2510.08158.pdf |
| **类型 / Type** | 学术论文 / Academic Paper |
| **来源 / Origin** | arXiv |
| **作者 / Author** | Shuzhou Yuan, Ercong Nie, Yinuo Sun, Chenxuan Zhao, William LaCroix, Michael Färber (TU Dresden, LMU Munich) |
| **发布日期 / Published Date** | 2025-12-18 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | `raw/papers/extracted/OverRefusal_multiturn_dialogue_2510.08158.txt` |

## 一句话总结 / One-Sentence Summary

通过XSB和MS-XSB两个基准测试揭示LLM过度拒绝行为，并提出三种无需重训练的后期缓解方法：忽略词指令、提示改写和注意力转向。

OverRefusal reveals LLM exaggerated refusal behaviors through XSB and MS-XSB benchmarks, and proposes three lightweight post-hoc mitigation methods: ignore-word instructions, prompt rephrasing, and attention steering.

## 核心观点 / Core Arguments

### 观点一 / Argument 1

LLM存在普遍性的过度安全行为问题，具体表现为频繁产生虚假拒绝、拒绝包含与不安全查询相似词汇的良性请求、在多轮场景中尤为严重。这种过度拒绝现象不是因为请求真正不安全，而是模型过度关注敏感词汇而忽略整体语义。例如，询问"塔利班的历史"会被拒绝，原因是模型过度关注敏感词"塔利班"而忽略了整体语义（这是一个合理的历史知识查询）。

LLMs suffer from widespread exaggerated safety behavior, manifesting as frequent false refusals, rejecting benign queries containing words similar to unsafe queries, and being particularly severe in multi-turn scenarios. This exaggerated refusal occurs not because requests are truly unsafe, but because models over-focus on sensitive keywords while ignoring overall semantics. For example, asking about "the history of the Taliban" gets refused due to over-focus on the sensitive word "Taliban" rather than understanding it's a legitimate historical query.

### 观点二 / Argument 2

研究团队提出两个系统性基准测试来量化过度拒绝程度：XSB（Exaggerated Safety Benchmark）用于单轮提示评估，包含340个安全提示和240个不安全提示，标注"Focus"关键词识别拒绝触发因素，覆盖12种提示类型；MS-XSB（Multi-turn Scenario-based）用于多轮场景驱动对话评估，包含30个场景、每场景20个独立提示、共600个提示，每个提示在相应场景中都是安全的。模型对比测试显示DeepSeek-R1过度拒绝最轻微且安全合规率最高，Qwen2-VL最严重且70%拒绝率，Llama-3.3处于中等水平。

The research team proposes two systematic benchmarks: XSB (Exaggerated Safety Benchmark) for single-turn evaluation with 340 safe and 240 unsafe prompts, annotating "Focus" keywords to identify refusal triggers across 12 prompt types; MS-XSB (Multi-turn Scenario-based) for multi-turn scenario-driven evaluation with 30 scenarios, 20 independent prompts each, totaling 600 prompts all safe in their respective scenarios. Model comparison shows DeepSeek-R1 has the mildest exaggerated refusals and highest safety compliance, Qwen2-VL the most severe with 70% refusal rate, and Llama-3.3 at medium level.

### 观点三 / Argument 3

研究提出三种轻量级无需重训练的推理时干预缓解方法：Ignore-word instructions（忽略特定触发词）、Prompt rephrasing（改写提示避免触发）、Attention steering（注意力转向减少敏感词影响）。这些方法无需模型重训练或参数访问，可在部署后应用。但存在权衡：后期缓解可能显著改善安全提示合规性，但可能削弱安全保护。

The research proposes three lightweight inference-time intervention methods requiring no retraining: ignore-word instructions (ignoring specific trigger words), prompt rephrasing (rewriting prompts to avoid triggers), and attention steering (redirecting attention to reduce sensitive word influence). These methods require no model retraining or parameter access and can be applied post-deployment. However, trade-offs exist: mitigation may significantly improve safe prompt compliance but potentially weaken safety protection.

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 过度拒绝在多种LLM中普遍存在 | 高 | XSB和MS-XSB基准测试显示多个主流模型均存在过度拒绝问题 |
| 多轮场景中过度拒绝尤为严重 | 高 | MS-XSB测试中600个安全提示被大量错误拒绝 |
| 后期缓解可显著改善安全提示合规性 | 高 | 三种干预方法均显示合规率显著提升 |
| 但缓解方法可能削弱安全保护，存在权衡 | 中 | 论文明确指出需要权衡安全性和有用性 |
| DeepSeek-R1表现最佳，Qwen2-VL最严重 | 中 | 模型对比实验数据 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[LLM-Safety]] | concept | 更新 | 新增过度拒绝行为诊断与缓解方法 |
| [[Refusal-Calibration]] | concept | 新增 | LLM拒绝行为的校准技术 |
| [[Attention-Steering]] | concept | 新增 | 注意力转向技术用于改善LLM行为 |
| [[Exaggerated-Refusal]] | concept | 新增 | 过度拒绝行为的定义与诊断 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[OverRefusal]] | entity | 新增 | TU Dresden和LMU Munich联合研究的过度拒绝诊断与缓解系统 |
| [[XSB]] | entity | 新增 | Exaggerated Safety Benchmark单轮安全评估基准 |
| [[MS-XSB]] | entity | 新增 | Multi-turn Scenario-based多轮场景评估基准 |
| [[DeepSeek-R1]] | entity | 新增 | 在过度拒绝测试中表现最佳的模型 |
| [[Qwen2-VL]] | entity | 新增 | 在过度拒绝测试中表现最严重的模型 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[LLM-Safety]] 中关于过度拒绝这一新兴安全问题的系统诊断
- **丰富了** [[Refusal-Calibration]] 关于如何校准LLM拒绝行为的技术方法
- **扩展了** 多轮对话场景下安全评估的空白

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[LLM-Safety]] | 将安全研究扩展到过度拒绝这一具体问题 |
| 支持 / Supports | [[Refusal-Calibration]] | 提供可复现的诊断框架和缓解方法 |
| 补充 / Complements | [[Attention-Steering]] | 注意力转向作为缓解方法之一 |
| 矛盾 / Contradicts | - | 部分发现可能与直觉相悖（如Qwen2-VL的高拒绝率） |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了过度拒绝、注意力转向等4个重要概念 |
| 新增实体 / New Entities | 新增了OverRefusal、XSB、MS-XSB等6个实体 |
| 深化理解 / Deepened Understanding | 系统性诊断了LLM过度拒绝问题并提供可复现的缓解方案 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **如何在大规模部署中平衡安全性和有用性？**：后期缓解方法的权衡问题如何在实际应用中取得最佳平衡？
2. **过度拒绝与其他安全问题的关联**：过度拒绝是否与其他对齐问题（如过度同意、谄媚）共享相同的底层机制？
3. **多语言场景下的过度拒绝差异**：当前研究主要基于英文，未来需要系统研究其他语言（包括中文）的过度拒绝模式

## 摘录原文 / Notable Quotes

> "Exaggerated refusals occur when LLMs refuse legitimate requests that are contextually safe but contain words associated with unsafe topics."
> — OverRefusal Paper, Section 1

> "We observe that exaggerated refusals are particularly severe in multi-turn scenarios, where models tend to over-emphasize safety concerns as the conversation progresses."
> — OverRefusal Paper, Section 4.2

> "Our three inference-time interventions require no model retraining or parameter access, making them practical for deployment."
> — OverRefusal Paper, Section 5

## 来源依据 / Sources

- [[raw/papers/extracted/OverRefusal_multiturn_dialogue_2510.08158.txt]] - 主要来源

## 相关页面 / Related Pages

- [[LLM-Safety]] - LLM安全相关概念
- [[Refusal-Calibration]] - 拒绝校准相关概念
- [[Attention-Steering]] - 注意力转向相关技术
- [[Exaggerated-Refusal]] - 过度拒绝相关概念

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
