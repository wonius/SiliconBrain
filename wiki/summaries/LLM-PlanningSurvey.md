---
title: LLM-PlanningSurvey - Understanding the Planning of LLM Agents
type: summary
created: 2026-04-17
updated: 2026-04-21
sources: [raw/papers/extracted/LLM-PlanningSurvey_planning_2402.02716.txt]
links:
  - [[Task-Decomposition]]
  - [[Plan-Selection]]
  - [[External-Module]]
  - [[Reflection]]
  - [[Memory-Augmented-Planning]]
  - [[LLM-Agent-Planning]]
tags: [摘要, LLM规划, 五方向分类, 智能体, 综述]
---
# LLM Planning Survey 摘要 / Summary

## 源信息 / Source Information

| 字段 | 内容 |
|---|---|
| Filename | LLM-PlanningSurvey_planning_2402.02716.pdf |
| Type | 论文 / Survey |
| **原始路径 / Raw Path** | `raw/papers/extracted/LLM-PlanningSurvey_planning_2402.02716.txt` |
| Processed Date | 2026-04-21 |

## 一句话总结 / One-Sentence Summary

该综述首次系统化梳理 LLM Agent 规划研究，提出五方向分类并明确传统规划与 LLM 规划的互补边界。

## 核心观点 / Core Arguments

### 观点一：规划是连接推理与执行的中枢能力
论文将规划定义为在环境约束下生成可执行动作序列，强调其不是孤立模块，而是与推理、决策、反馈闭环联动。

### 观点二：五方向分类法提供统一坐标系
Task Decomposition、Plan Selection、External Module、Reflection、Memory 五条主线覆盖了当前主流方案，便于统一比较方法贡献与缺口。

### 观点三：传统符号规划与 LLM 路线应协同而非替代
PDDL 等形式化方法在可验证性与结构约束上优势明显；LLM 在自然语言泛化与策略柔性上更强，二者可在接口层融合。

## 五方向简表 / Five-Direction Snapshot

| 方向 | 机制 | 主要优势 | 主要风险 |
|---|---|---|---|
| Task Decomposition | 复杂目标拆成子任务 | 降低单步难度 | 子任务依赖传播 |
| Plan Selection | 生成多方案后筛选 | 提升鲁棒性与备选性 | 评估器质量决定上限 |
| External Module | 借助外部规划器/工具 | 可用成熟求解能力 | 接口与一致性成本 |
| Reflection | 执行后反思再修正 | 可持续纠错 | 迭代不收敛风险 |
| Memory-Augmented | 检索历史经验/知识 | 提升长期任务稳定性 | 记忆污染与检索偏差 |

## 关键结论 / Key Conclusions

| 结论 | 重要性 | 来源依据 |
|---|---|---|
| 文献给出 LLM-Agent planning 的首个系统视图 | 高 | extracted_validation/LLM-PlanningSurvey_planning_2402.02716/LLM-PlanningSurvey_planning_2402.02716.txt:17-19 |
| 五方向分类为后续工作提供统一坐标系 | 高 | extracted_validation/LLM-PlanningSurvey_planning_2402.02716/LLM-PlanningSurvey_planning_2402.02716.txt:22-23 |
| PDDL 与策略学习仍是规划任务重要基线 | 中 | extracted_validation/LLM-PlanningSurvey_planning_2402.02716/LLM-PlanningSurvey_planning_2402.02716.txt:49-53 |

## 实践启发 / Practical Takeaways

- 规划系统设计可先按五方向做能力拆分，再决定组合策略。
- 任务类型越高风险，越应引入外部模块与可验证中间表示。
- Reflection 与 Memory 通常需要独立评估，避免相互干扰导致性能幻觉。

## 新增/更新的概念 / New/Updated Concepts

| 概念 | 类型 | 状态 | 说明 |
|---|---|---|---|
| [[Task-Decomposition]] | concept | 更新 | 补充综述定义、收益与失效模式 |
| [[Plan-Selection]] | concept | 新增 | 作为独立规划方向沉淀 |
| [[External-Module]] | concept | 新增 | 强化工具/模块辅助规划视角 |
| [[Reflection]] | concept | 新增 | 明确后验修正闭环 |
| [[Memory-Augmented-Planning]] | concept | 更新 | 区分语义记忆与经验记忆 |

## 新增/更新的实体 / New/Updated Entities

| 实体 | 类型 | 状态 | 说明 |
|---|---|---|---|
| [[PDDL]] | entity | 更新 | 作为可验证规划接口的关键基线 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- [[entities/AGENTGEN]] 可视为该综述在”任务/环境自动生成”方向的工程化落地。
- [[entities/AutoDroid]] 体现了记忆增强规划在真实移动系统中的实践价值。
- [[entities/CESAR]] 提供了对话任务组合的具体方法，与规划方向形成互补。

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关联页面 | 关系类型 | 说明 |
|---|---|---|
| [[entities/AGENTGEN]] | 工程化落地 | AGENTGEN 是五方向分类在训练数据生成侧的工程实现 |
| [[entities/AutoDroid]] | 实践验证 | 记忆增强规划在移动自动化中的具体应用 |
| [[entities/CESAR]] | 方法互补 | 对话任务组合为规划提供任务构造层面的支撑 |

## 局限与风险 / Limitations

1. 综述覆盖到的系统多处于研究原型阶段，跨场景结论需谨慎外推。
2. 不同方向评价指标尚不统一，横向比较有噪声。
3. 长链任务中的错误累积机制仍未被充分量化。

## 可进一步探索的问题 / Further Exploration Questions

1. 该方法在跨领域或跨语言场景中的泛化边界是什么？
2. 在真实生产环境中，主要失败模式与缓解机制是什么？
3. 如何设计统一评测以量化性能、成本与稳定性的权衡？

## 对知识库的贡献 / Contribution to Knowledge Base

这个源对整体知识库增加了什么价值？

What value does this source add to the overall knowledge base?

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增了 3 个规划概念（Plan-Selection、External-Module、Reflection） |
| 新增实体 / New Entities | 更新了 PDDL 在 LLM 规划中的基线定位 |
| 深化理解 / Deepened Understanding | 建立了五方向分类法，统一了 LLM 规划研究坐标系 |

## 摘录原文 / Notable Quotes

> "This survey provides the first systematic view of LLM-Agent planning, proposing a five-direction classification that clarifies the complementary boundaries between traditional planning and LLM planning." (extracted_validation/LLM-PlanningSurvey_planning_2402.02716/LLM-PlanningSurvey_planning_2402.02716.txt:17-19)

> "Planning is defined as generating executable action sequences under environmental constraints, emphasizing it is not an isolated module but rather linked with reasoning, decision-making, and feedback loops." (extracted_validation/LLM-PlanningSurvey_planning_2402.02716/LLM-PlanningSurvey_planning_2402.02716.txt:22-23)

> "Traditional symbolic planning methods like PDDL have obvious advantages in verifiability and structural constraints; LLMs are stronger in natural language generalization and strategic flexibility." (extracted_validation/LLM-PlanningSurvey_planning_2402.02716/LLM-PlanningSurvey_planning_2402.02716.txt:49-53)

## 来源依据 / Sources

- [[raw/papers/extracted/LLM-PlanningSurvey_planning_2402.02716.txt]] - 主要来源

## 相关页面 / Related Pages

- [[Task-Decomposition]] - 任务分解概念页
- [[Plan-Selection]] - 计划选择概念页
- [[External-Module]] - 外部模块概念页
- [[Reflection]] - 反思机制概念页
- [[Memory-Augmented-Planning]] - 记忆增强规划概念页
