---
title: AGENTGEN - Enhancing Planning Abilities for LLM Agents
type: summary
created: 2026-04-17
updated: 2026-04-20
sources: [raw/papers/extracted/AGENTGEN.txt]
links:
  - [[LLM Agent]]
  - [[Planning]]
  - [[Agent Training]]
  - [[PDDL]]
  - [[BI-EVOL]]
  - [[Inspiration Corpus]]
  - [[AgentBoard]]
tags: [摘要, LLM-Agent, 规划, Agent训练]
---

# AGENTGEN - Enhancing Planning Abilities for LLM Agents 摘要

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | AGENTGEN_planning_2408.00764.pdf |
| **类型 / Type** | 论文 / Academic Paper |
| **来源 / Origin** | arXiv:2408.00764v3 (cs.CL), accepted by KDD 2025 Research Track |
| **作者 / Author** | Mengkang Hu (HKU), Pu Zhao, Can Xu, Qingfeng Sun, Jianguang Lou, Qingwei Lin, Ping Luo, Saravan Rajmohan (Microsoft) |
| **发布日期 / Published Date** | 2025-02-06 (v3) |
| **处理日期 / Processed Date** | 2026-04-20 |
| **原始路径 / Raw Path** | `raw/papers/extracted/AGENTGEN.txt` |

## 一句话总结 / One-Sentence Summary

AGENTGEN 通过 LLM 生成多样化的环境和规划任务（基于灵感语料库和双向进化 BI-EVOL），合成了 592 个环境和 7,246 条轨迹，使 Llama-3.1-8B 超越 GPT-3.5、70B 版本达到 SOTA。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

**现有 Agent 训练依赖人工设计环境和任务，阻碍了多样化轨迹数据的生成。** 典型的 Agent 训练包含三阶段：准备环境和规划任务 → 合成专家级轨迹（利用 GPT-4 等前沿 LLM）→ 用轨迹数据进行指令微调。现有方法的瓶颈在于：创建多样化环境需要定义丰富场景并由编程专家实现；制定任务集需要设计难度递进的路径。由于人工成本高昂，现有研究通常仅使用少量环境，限制了训练数据的多样性和规模。

### 观点二 / Argument 2

**AGENTGEN 的两阶段自动生成框架：环境生成（Inspiration Corpus）+ 任务生成（BI-EVOL）。** 环境生成阶段：使用灵感语料库（Inspiration Corpus，由多样化的文本片段组成，如 LIMA 数据集）作为上下文，引导 LLM 生成环境规范（包含动作、前置条件、效果、限制等），再生成对应的 PDDL 代码。使用环境库（Environment Library）迭代扩展高质量环境。任务生成阶段：基于生成的环境，LLM 首先生成随机种子任务，然后通过 BI-EVOL（双向进化）同时向简单（easy-evol：简化目标条件）和困难（hard-evol：增加步骤复杂度）两个方向进化任务，从而构建具有平滑难度曲线的任务集。**BI-EVOL 是首个在 Agent 数据生成场景中引入双向进化的方法。**

### 观点三 / Argument 3

**AGENTGEN 合成的轨迹数据具有强泛化性，同时适用于同域（PDDL）和异域（Python、Alfworld、BabyAI、Jericho）任务。** 基于 AGENTGEN，生成了 592 个环境，每个环境 20 个任务，共 7,246 条高质量轨迹。In-domain 评估：AGENTGEN-tuned Llama-3.1-8B 在 in-domain 任务上比原始 Llama-3.1-8B 提升超过 10 倍（3.0 → 33.3 progress rate），超越 GPT-3.5；70B 版本（81.5）略超 GPT-4（81.2）达到 SOTA。Out-of-domain 评估：8B 模型平均成功率提升 10.0%，70B 模型提升 3.7%，证明了泛化能力。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| **592 个环境 + 7,246 条轨迹**（AGENTGEN 合成规模） | 高 | 原文："592 environments" + "7,246 high-quality trajectories" |
| **In-domain Llama-3.1-8B 提升 10 倍以上**（3.0 → 33.3 progress rate） | 高 | 原文："more than a tenfold improvement over the raw LLama-3.1-8B on in-domain tasks (33.3 vs. 3.0)" |
| **Llama-3.1-70B 超越 GPT-4**（81.5 vs 81.2 progress rate） | 高 | 原文："AGENTGEN-tuned Llama-3.1-70B model... exceeded GPT-4, setting a new state-of-the-art" |
| **Out-of-domain 泛化**：8B +10.0 SR，70B +3.7 SR | 高 | 原文："raw Llama-3.1-8B model achieving a 10.0% increase and the 70B model a 3.7% improvement" |
| **BI-EVOL 生成平滑难度曲线任务集** | 中 | 原文："constructing a task set with a smoother difficulty curve" |
| **使用 LIMA 作为 Inspiration Corpus** | 中 | 原文："This paper uses LIMA as the inspiration corpus" |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[BI-EVOL]] | concept | 新增 | Bidirectional Evolution，任务生成中的双向进化方法，同时向简单和困难方向演化 |
| [[Inspiration Corpus]] | concept | 新增 | 灵感语料库，多样化文本片段作为环境生成的上下文驱动 |
| [[Agent Training]] | concept | 更新 | 补充了 AGENTGEN 的三阶段训练流程（环境生成→任务生成→轨迹合成→指令微调） |
| [[Planning]] | concept | 更新 | 补充了 PDDL 规划问题的形式化定义（P=(T,E)，目标条件、前置条件、转移函数） |
| [[Environment Library]] | concept | 新增 | 环境库，迭代存储和扩展高质量生成环境的机制 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[AGENTGEN]] | entity | 更新 | AGENTGEN 框架实体页，需更新为 v2 格式 |
| [[Mengkang Hu]] | entity | 新增 | 香港大学研究人员，第一作者 |
| [[AgentBoard]] | entity | 更新 | 规划能力评估基准，需更新为 v2 格式 |
| [[PDDL]] | entity | 更新 | Planning Domain Definition Language，需更新为 v2 格式 |
| [[KDD 2025]] | entity | 新增 | AGENTGEN 被接收的会议 |
| [[FastDownward]] | entity | 新增 | 领域无关规划器，用于生成最优轨迹 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** `[[Agent Training]]` 的数据生成瓶颈——现有方法依赖人工设计环境，AGENTGEN 实现了全自动化
- **丰富了** `[[Planning]]` 在 LLM Agent 场景的能力评估，扩展到 out-of-domain 泛化验证

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 扩展 / Extends | [[Agent Training]] | 解决了人工设计环境和任务的数据瓶颈，实现了全自动轨迹数据合成 |
| 支持 / Supports | [[Planning]] | 提供了多样化环境和任务生成的系统性方法，扩大了规划任务的训练覆盖面 |
| 对比 / Contrasts | 人工设计环境方法 | AGENTGEN 自动化替代人工，592 环境 vs 少数几个 |
| 泛化验证 | Out-of-domain 任务 | 验证了合成的 PDDL 数据可泛化到 Python、Alfworld、BabyAI 等异域任务 |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增 3 个概念（BI-EVOL、Inspiration Corpus、Environment Library） |
| 新增实体 / New Entities | 新增 4 个实体（Mengkang Hu、KDD 2025、FastDownward）；更新 3 个实体（AGENTGEN、AgentBoard、PDDL） |
| 深化理解 / Deepened Understanding | 补充了 3 个方面的信息（环境自动生成、双向进化、泛化验证） |

## 可进一步探索的问题 / Further Exploration Questions

1. **Inspiration Corpus 的质量如何影响生成环境的有效性？** LIMA 数据集的选择是否是 AGENTGEN 成功的关键，还是任何多样化文本语料都能达到类似效果？
2. **BI-EVOL 的进化方向是否可能引入偏差？** 简单/困难两个方向的进化是否会导致特定类型的任务被过度代表？
3. **AGENTGEN 生成的环境质量如何保证？** 592 个环境中低质量环境如何识别和过滤？

## 摘录原文 / Notable Quotes

> "To address this limitation, this paper explores the automated synthesis of diverse environments and a gradual range of planning tasks, from easy to difficult. We introduce a framework, AGENTGEN, that leverages LLMs first to generate environments and subsequently generate planning tasks conditioned on these environments."
> — AGENTGEN Abstract

> "The proposed environment and planning task generation method AGENTGEN can help improve planning ability. Moreover, not only can in-domain tasks benefit from this, but out-of-domain tasks also improve, which confirms both the effectiveness and generalization."
> — AGENTGEN Conclusion

## 来源依据 / Sources

- `raw/papers/extracted/AGENTGEN.txt` - 主要来源（PyMuPDF 提取）

## 相关页面 / Related Pages

- [[Agent Training]] - 扩展了全自动化轨迹数据生成方法
- [[Planning]] - 补充了 PDDL 规划形式化和泛化验证
- [[BI-EVOL]] - 双向进化任务生成方法
- [[Inspiration Corpus]] - 环境生成的灵感驱动机制
- [[LLM Agent]] - 补充了规划能力的训练路径

---

*摘要生成时间 / Summary Generated：2026-04-20*
*处理者 / Processed by：LLM (wiki-ingest v2)*
