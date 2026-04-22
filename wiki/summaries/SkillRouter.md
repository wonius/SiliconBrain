---
title: SkillRouter - Large-Scale LLM Agent Skill Routing
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/SkillRouter_skill_routing_2603.22455.txt]
links:
  - [[Skill-Routing]]
  - [[LLM-Agent-Planning]]
tags: [摘要, 技能路由, LLM智能体, 全文检索, 重排序]
---
# SkillRouter / 大规模LLM智能体技能路由

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | SkillRouter_skill_routing_2603.22455.pdf |
| **类型 / Type** | 学术论文 / Academic Paper |
| **来源 / Origin** | arXiv |
| **作者 / Author** | YanZhao Zheng, ZhenTao Zhang, Chao Ma, YuanQiang Yu, JiHuai Zhu, et al. (Alibaba Group) |
| **发布日期 / Published Date** | 2026-04-01 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | [[raw/papers/extracted/SkillRouter_skill_routing_2603.22455.txt]] |

## 一句话总结 / One-Sentence Summary

SkillRouter通过1.2B参数的全文检索再排序管道，在约80K技能池中实现74.0% Hit@1，超越最强基线31-44个百分点，同时使用13倍更少参数和5.8倍更快推理。

SkillRouter achieves 74.0% Hit@1 in a ~80K skill pool through a 1.2B parameter full-text retrieval and reranking pipeline, surpassing the strongest baseline by 31-44 percentage points while using 13x fewer parameters and 5.8x faster inference.

## 核心观点 / Core Arguments

### 观点一 / Argument 1

技能路由面临技能生态系统增长的严峻挑战：现代AI系统注册的技能数量达数万个，推理时暴露每个技能不现实，需要在规划或执行前识别相关技能。现有系统依赖渐进式披露，仅暴露技能名称和描述，隐藏完整实现体，导致路由决策信息不足。这种信息不对称严重制约了技能路由的准确性，进而影响下游任务执行效果。

Skill routing faces severe challenges from the growth of skill ecosystems: modern AI systems have tens of thousands of registered skills, exposing every skill at inference time is impractical, and relevant skills must be identified before planning or execution. Existing systems rely on progressive disclosure, exposing only skill names and descriptions while hiding full implementations, resulting in insufficient information for routing decisions. This information asymmetry severely constrains skill routing accuracy and affects downstream task execution.

### 观点二 / Argument 2

SkillRouter的关键发现是全文内容是关键的路由信号，移除技能体会导致31-44个百分点的大幅下降。实验证明：BM25方法从31.4%降至0.0%（下降31.4pp），Qwen3-Emb-8B从64.0%降至25.3%（下降38.7pp）。这表明仅依赖技能名称和描述的路由方法存在根本性局限，技能体包含的详细实现信息对于准确路由至关重要。

SkillRouter's key finding is that full-text content is the critical routing signal, and removing skill bodies causes a dramatic drop of 31-44 percentage points. Experiments show: BM25 drops from 31.4% to 0.0% (-31.4pp), Qwen3-Emb-8B drops from 64.0% to 25.3% (-38.7pp). This demonstrates that routing methods relying only on skill names and descriptions have fundamental limitations, and the detailed implementation information contained in skill bodies is crucial for accurate routing.

### 观点三 / Argument 3

SkillRouter采用1.2B参数的检索再排序管道架构：0.6B编码器加0.6B重排器，在约80K候选技能的SkillsBench-derived基准上实现74.0% Hit@1，超越最强16B基线（68.0%）6个百分点。该架构使用13倍更少参数（1.2B vs 16B）和5.8倍更低延迟。同时发布的8B版本达到76.0% Hit@1。端到端验证表明路由收益可转移到改进任务成功率，对更能力强的智能体效果更明显。

SkillRouter employs a 1.2B parameter retrieval and reranking pipeline: 0.6B encoder plus 0.6B reranker, achieving 74.0% Hit@1 on ~80K candidate SkillsBench-derived benchmark, surpassing the strongest 16B baseline (68.0%) by 6 percentage points. The architecture uses 13x fewer parameters (1.2B vs 16B) and 5.8x lower latency. The simultaneously released 8B version achieves 76.0% Hit@1. End-to-end validation shows routing benefits transfer to improved task success rates, with more pronounced effects on more capable agents.

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 全文内容是关键路由信号而非次要元数据 | 高 | 移除技能体导致31-44个百分点下降 |
| 紧凑模型可超越大型基线 | 高 | 1.2B模型超越16B模型6个百分点 |
| 路由收益可转移到实际任务成功率提升 | 高 | 端到端编码智能体验证 |
| 对更能力强的智能体效果更明显 | 中 | 论文实验数据显示能力差异 |
| 显著降低部署成本 | 中 | 13倍参数减少和5.8倍延迟降低 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Skill-Routing]] | concept | 更新 | 新增SkillRouter方法证明全文是关键信号 |
| [[LLM-Agent]] | concept | 更新 | 补充了技能路由在智能体系统中的重要性 |
| [[Retrieval]] | concept | 更新 | 扩展了全文检索在技能路由中的应用 |
| [[Reranking]] | concept | 新增 | 两阶段检索中的重排序技术 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[SkillRouter]] | entity | 新增 | Alibaba Group提出的大规模技能路由系统 |
| [[SkillsBench]] | entity | 新增 | 用于评估技能路由的基准数据集 |
| [[Qwen3-Emb-8B]] | entity | 新增 | 阿里巴巴的8B参数嵌入模型 |
| [[Qwen3-Rank-8B]] | entity | 新增 | 阿里巴巴的8B参数重排序模型 |
| [[Hit@1]] | entity | 新增 | 技能路由的核心评估指标 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[Skill-Routing]] 关于全文内容重要性的关键发现
- **丰富了** [[LLM-Agent]] 关于技能路由如何影响智能体任务成功率的理解
- **扩展了** [[Retrieval]] 在大规模技能库场景下的应用

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[Skill-Routing]] | 提出SkillRouter解决大规模技能路由问题 |
| 支持 / Supports | [[Retrieval]] | 证明全文检索是技能路由的关键技术 |
| 扩展 / Extends | [[LLM-Agent]] | 展示技能路由如何提升智能体任务完成率 |
| 互补 / Complements | [[Reranking]] | 两阶段架构中的重排序组件 |

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了重排序、Hit@1等4个概念 |
| 新增实体 / New Entities | 新增了SkillRouter、SkillsBench等6个实体 |
| 深化理解 / Deepened Understanding | 首次在现实规模（80K技能池）上系统研究技能路由 |

## 可进一步探索的问题 / Further Exploration Questions

以下问题值得后续研究：

1. **技能体的最优粒度**：技能体包含过多细节可能导致检索噪声，如何确定技能体的最优信息密度和结构？
2. **动态技能更新场景下的路由稳定性**：当技能库频繁更新时，如何保持路由性能的稳定性而不需要频繁重训练？
3. **多模态技能的路由挑战**：当前研究主要针对文本技能，如何扩展到包含代码、工具调用等多模态形式的技能路由？

## 摘录原文 / Notable Quotes

> "The key finding is that the full skill body is the critical routing signal, not just a secondary metadata. Removing skill bodies causes a dramatic drop of 31-44 percentage points."
> — SkillRouter Paper, Section 4.1

> "SKILLROUTER achieves 74.0% Hit@1 with only 1.2B parameters, surpassing the strongest 16B baseline by 6 percentage points while using 13x fewer parameters and 5.8x faster inference."
> — SkillRouter Paper, Section 5.1

> "End-to-end validation shows that routing benefits transfer to improved task success rates, with more pronounced effects on more capable agents."
> — SkillRouter Paper, Section 6

## 来源依据 / Sources

- [[raw/papers/extracted/SkillRouter_skill_routing_2603.22455.txt]] - 主要来源

## 相关页面 / Related Pages

- [[Skill-Routing]] - 技能路由相关概念
- [[LLM-Agent]] - LLM智能体相关概念
- [[Retrieval]] - 检索相关技术
- [[Reranking]] - 重排序相关技术
- [[SkillsBench]] - 技能基准相关概念

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
