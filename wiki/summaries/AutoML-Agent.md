---
title: AutoML-Agent - Multi-Agent LLM Framework for Full-Pipeline AutoML
type: summary
created: 2026-04-18
updated: 2026-04-21
sources: [raw/papers/extracted/AutoML-Agent.txt]
links:
  - [[Multi-Agent]]
  - [[AutoML]]
  - [[LLM Planning]]
  - [[Retrieval-Augmented Planning]]
tags: [摘要, Multi-Agent, AutoML, 全流程]
---

# AutoML-Agent - Multi-Agent LLM Framework for Full-Pipeline AutoML 摘要

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | AutoML-Agent_planning_2410.02958.pdf |
| **类型 / Type** | 论文 / Academic Paper |
| **来源 / Origin** | arXiv:2410.02958v2 (cs.LG), ICML 2025 |
| **作者 / Author** | Patara Trirat, Wonyong Jeong, Sung Ju Hwang (DeepAuto.ai, KAIST) |
| **发布日期 / Published Date** | 2025-06-06 (v2) |
| **处理日期 / Processed Date** | 2026-04-21 |
| **原始路径 / Raw Path** | `raw/papers/extracted/AutoML-Agent.txt` |

## 一句话总结 / One-Sentence Summary

AutoML-Agent 是首个覆盖从数据检索到模型部署全流程的多智能体 LLM 框架，通过检索增强规划策略和多阶段验证在 7 个下游任务上实现高成功率。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

**现有 AutoML 系统需要专业技术配置复杂工具，且只覆盖 ML 流水线的特定环节，无法端到端自动化。** 传统 AutoML 系统（Gijsbers et al., 2024）需要编程专业知识配置复杂工具和资源，创造用户壁垒。即使是基于 LLM 的 AutoML 框架也通常只针对流水线中的某一环节（特征工程/HPO/模型选择）或特定下游任务领域，缺乏端到端全流程覆盖。

### 观点二 / Argument 2

**AutoML-Agent 通过检索增强规划 + 角色特定分解 + 基于提示的执行解决全流程规划复杂性。** 检索增强规划策略（Retrieval-Augmented Planning）根据给定任务描述检索相关知识，生成多个候选计划，促进探索。角色特定分解（Role-Specific Decomposition）使 LLM Agent 辨别步骤间的全局（流水线级）和局部（过程级）关系。基于提示的执行（Prompting-Based Execution）利用 LLM 的上下文学习能力，无需额外训练即可增强搜索效率。

### 观点三 / Argument 3

**结构化提示解析 + 多阶段验证解决代码生成的幻觉和准确性问题。** AutoML-Agent 使用结构化提示解析从用户描述中提取 ML 相关需求（避免歧义），多阶段验证在框架的每个步骤之间提供反馈，确保引导代码生成 LLM 的指令质量。Manager Agent 协调四个专门 Agent（Prompt Agent、Data Agent、Model Agent、Operation Agent）并行执行子任务，提高搜索效率。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| **首个端到端全流程 AutoML 框架**（数据检索到模型部署） | 高 | 原文："the first attempt to employ LLMs in a task-agnostic AutoML framework that spans from data retrieval to model deployment" |
| **7 个下游任务，14 个数据集验证** | 高 | 原文："extensive experiments on seven downstream tasks using fourteen datasets" |
| **检索增强规划促进多计划探索** | 中 | 原文："produces multiple plans based on retrieved knowledge for a given task description, facilitating the exploration of promising plans" |
| **多阶段验证确保代码生成质量** | 中 | 原文："multi-stage verification that provides feedback between each step" |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Multi-Agent]] | concept | 更新 | 补充了 AutoML 全流程多 Agent 协作框架 |
| [[AutoML]] | concept | 更新 | 补充了全流程（数据→预处理→模型→部署）覆盖 |
| [[Retrieval-Augmented Planning]] | concept | 新增 | 检索增强规划策略，为 AutoML 生成多候选计划 |
| [[Multi-Stage Verification]] | concept | 新增 | 多阶段验证确保代码生成质量 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[AutoML-Agent]] | entity | 更新 | 更新为 v2 格式，补充多 Agent 协作细节 |
| [[Manager Agent]] | entity | 新增 | 协调四个专门 Agent 的核心协调者 |
| [[Patara Trirat]] | entity | 新增 | DeepAuto.ai/ KAIST 研究人员，第一作者 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** `[[Multi-Agent]]` 的具体实现——Manager + 4 专门 Agent 的协调架构
- **丰富了** `[[AutoML]]` 的端到端全流程覆盖实现

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 对比 / Contrasts | 单 Agent AutoML 框架 | AutoML-Agent 使用多 Agent 协作替代单一 Agent 分解 |
| 支持 / Supports | [[Agent Training]] | AutoML-Agent 的检索增强规划类比 AGENTGEN 的环境生成，均扩展规划空间 |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增 2 个（Retrieval-Augmented Planning、Multi-Stage Verification）；更新 2 个 |
| 新增实体 / New Entities | 新增 2 个（AutoML-Agent、Manager Agent、Patara Trirat） |
| 深化理解 / Deepened Understanding | 补充了 2 个方面（多 Agent 协调架构、多阶段验证） |

## 可进一步探索的问题 / Further Exploration Questions

1. **多 Agent 通信开销**：协调多个 Agent 的通信协议和信息交换是否会成为瓶颈？
2. **检索质量影响**：检索增强规划的检索质量如何影响最终模型性能？
3. **计算成本 vs 人工成本**：全流程自动化的计算成本与人工配置成本如何权衡？

## 摘录原文 / Notable Quotes

> "We introduce AutoML-Agent, a novel multi-agent framework tailored for full-pipeline AutoML, i.e., from data retrieval to model deployment."
> — AutoML-Agent Abstract

> "We propose a retrieval-augmented planning strategy equipped with role-specific decomposition and prompting-based execution."
> — AutoML-Agent Abstract

## 来源依据 / Sources

- `raw/papers/extracted/AutoML-Agent.txt` - 主要来源（PyMuPDF 提取）

## 相关页面 / Related Pages

- [[Multi-Agent]] - 多智能体系统
- [[AutoML]] - 自动机器学习
- [[Retrieval-Augmented Planning]] - 检索增强规划策略
- [[Multi-Stage Verification]] - 多阶段验证

---

*摘要生成时间 / Summary Generated：2026-04-21*
*处理者 / Processed by：LLM (wiki-ingest v2)*
