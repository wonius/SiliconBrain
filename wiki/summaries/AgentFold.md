---
title: AgentFold - Long-Horizon Web Agents with Proactive Context Management
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/AgentFold.txt]
links:
  - [[上下文折叠]]
  - [[上下文管理]]
  - [[LLM Agent]]
  - [[Web Agent]]
  - [[Long-Horizon Planning]]
tags: [摘要, LLM-Agent, 上下文工程, 长程规划]
---

# AgentFold - Long-Horizon Web Agents with Proactive Context Management 摘要

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | AgentFold_protein_structure_2510.24699.pdf |
| **类型 / Type** | 论文 / Academic Paper |
| **来源 / Origin** | arXiv:2510.24699v1 (cs.CL), 2025-10-28 |
| **作者 / Author** | Rui Ye, Zhongwang Zhang, Kuan Li, Huifeng Yin et al. (Alibaba Tongyi Lab) |
| **发布日期 / Published Date** | 2025-10-28 |
| **处理日期 / Processed Date** | 2026-04-21 |
| **原始路径 / Raw Path** | `raw/papers/extracted/AgentFold.txt` |

## 一句话总结 / One-Sentence Summary

AgentFold 通过主动上下文折叠（Proactive Context Folding）机制，将上下文视为动态认知工作空间，在 100 轮交互后仅使用 7k tokens，实现 30B 模型超越 671B 的 SOTA 性能。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

**现有 ReAct 类 Agent 面临上下文饱和 vs 过度压缩的根本性两难困境。** ReAct 类 Agent（Yao et al., 2023）将整个推理-动作-观察历史累积在上下文中，保持信息完整性但被原始网页数据的噪声淹没，导致次优动作。相反，MEM1/MemAgent 等方法在每步机械地总结全部历史，保持上下文整洁但可能在单次总结中不可逆地丢失关键细节。这两个根本性限制要求一种下一代 Agent 范式具有先进的上下文管理能力。

### 观点二 / Argument 2

**AgentFold 的核心创新：将上下文视为动态认知工作空间，而非被动日志。** AgentFold 将上下文显式分区为：用户问题（不变）、多尺度状态摘要（代表长期记忆的多个折叠块）、最新交互（立即工作记忆的完整记录）。在每步推理中，AgentFold 输出折叠指令（folding directive）和工具调用。折叠指令具有双尺度特征：粒度凝缩（Granular Condensation）将最新交互结晶为新状态摘要；深度整合（Deep Consolidation）将最新交互与一系列先前摘要融合，用单个抽象替换多个条目。这使 AgentFold 超越了"保留噪声细节"和"灾难性信息丢失"之间的粗暴权衡。

### 观点三 / Argument 3

**Fold-Generator 数据生成 pipeline + 简单监督微调即可实现 SOTA，无需持续预训练或 RL。** AgentFold 的训练需要展示情境动作和战略性上下文管理交互的轨迹数据，而此类数据尚不存在。Fold-Generator 通过拒绝采样机制自动生成训练轨迹，最终基于开源 LLM 微调出 AgentFold。无需持续预训练或强化学习，仅通过简单 SFT，AgentFold-30B-A3B 即可超越大幅更大的模型。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| **36.2% BrowseComp**：超越 DeepSeek-V3.1-671B-A37B 和 OpenAI o4-mini | 高 | 原文："achieves 36.2% on BrowseComp" |
| **47.3% BrowseComp-ZH**：中文长程信息寻找 SOTA | 高 | 原文："47.3% on BrowseComp-ZH" |
| **100 轮后仅 7k tokens**：上下文极简 | 高 | 原文："reaches only 7k tokens after 100 turns of interaction" |
| **62.1% WideSearch, 67.0% GAIA** | 高 | 原文："62.1% on WideSearch, 67.0% on GAIA" |
| **仅 SFT，无需持续预训练或 RL** | 高 | 原文："simple supervised fine-tuning (without continual pre-training or RL)" |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[上下文折叠]] | concept | 新增 | AgentFold 的主动上下文折叠机制，粒度凝缩+深度整合双尺度操作 |
| [[上下文管理]] | concept | 更新 | 补充了主动上下文管理的认知科学来源（retrospective consolidation） |
| [[Web Agent]] | concept | 更新 | 补充了长程网页 Agent 的上下文管理特殊挑战 |
| [[Long-Horizon Planning]] | concept | 更新 | 补充了 500+ 轮交互的支持能力 |
| [[Fold-Generator]] | concept | 新增 | 拒绝采样机制自动生成 AgentFold 训练轨迹的数据生成 pipeline |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[AgentFold]] | entity | 更新 | 更新为 v2 格式，补充折叠机制细节 |
| [[Rui Ye]] | entity | 新增 | Alibaba 研究人员，第一作者 |
| [[BrowseComp]] | entity | 新增 | 长程信息寻找评估基准 |
| [[Fold-Generator]] | entity | 新增 | AgentFold 训练数据生成 pipeline |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** `[[上下文折叠]]` 的具体机制——粒度凝缩和深度整合双尺度折叠指令
- **丰富了** `[[上下文管理]]` 与 ACON 的对比——AgentFold 侧重认知科学启发的回顾性整合，ACON 侧重失败驱动的压缩准则优化

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 对比 / Contrasts | [[上下文压缩]] (ACON) | AgentFold 主动折叠 vs ACON 失败驱动压缩；两者均解决上下文无限增长 |
| 支持 / Supports | [[Web Agent]] | 为长程网页 Agent 提供了上下文管理的具体解决方案 |
| 技术类比 | [[Agent Training]] | Fold-Generator 类比 AGENTGEN 的轨迹生成，均通过 LLM 生成训练数据 |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增 2 个（上下文折叠、Fold-Generator） |
| 新增实体 / New Entities | 新增 3 个（AgentFold、Rui Ye、BrowseComp） |
| 深化理解 / Deepened Understanding | 补充了 2 个方面（折叠双尺度机制、数据生成 pipeline） |

## 可进一步探索的问题 / Further Exploration Questions

1. **折叠指令的决策如何自动化？** Fold-Generator 的拒绝采样是否足够覆盖所有折叠场景？
2. **主动折叠能否迁移到其他 Agent 场景（如 Mobile Agent）？** 折叠策略是否领域相关？
3. **与 ACON 的压缩准则优化有何互补性？** AgentFold 的折叠指令是否可以进一步通过失败反馈优化？

## 摘录原文 / Notable Quotes

> "AgentFold treats its context as a dynamic cognitive workspace to be actively sculpted, rather than a passive log to be filled."
> — AgentFold Abstract

> "At each step, it learns to execute a 'folding' operation, which manages its historical trajectory at multiple scales: it can perform granular condensations to preserve vital, fine-grained details, or deep consolidations to abstract away entire multi-step sub-tasks."
> — AgentFold Abstract

## 来源依据 / Sources

- `raw/papers/extracted/AgentFold.txt` - 主要来源（PyMuPDF 提取）

## 相关页面 / Related Pages

- [[上下文折叠]] - 主动上下文折叠机制
- [[上下文管理]] - Agent 上下文管理模式
- [[上下文压缩]] - 与 ACON 的对比
- [[LLM Agent]] - 补充长程规划上下文瓶颈

---

*摘要生成时间 / Summary Generated：2026-04-21*
*处理者 / Processed by：LLM (wiki-ingest v2)*
