---
title: Retrieval-Augmented-Planning / 检索增强规划
description: 根据给定任务描述检索相关知识，生成多个候选计划，促进探索的规划策略
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AutoML-Agent.txt]]'
links:
- '[[Multi-Agent]]'
- '[[AutoML]]'
- '[[AutoML-Agent]]'
- '[[Retrieval-Augmented]]'
tags:
- 概念
- 规划
- 检索增强
- 多智能体
---

# Retrieval-Augmented-Planning / 检索增强规划

## 定义 / Definition

检索增强规划是 AutoML-Agent 提出的规划策略，根据给定任务描述检索相关知识，生成多个候选计划，促进探索（exploration）。

## 核心机制 / Core Mechanism

### 检索增强 / Retrieval-Augmented

1. **任务描述输入**：接收用户描述的 ML 相关需求
2. **相关知识检索**：从知识库中检索相关的 ML 流程、案例、模式
3. **多候选计划生成**：基于检索结果生成多个候选计划

### 规划优势 / Planning Advantages

- **促进探索**：不只依赖单一计划，而是生成多个候选
- **知识复用**：充分利用已有的 ML 最佳实践
- **降低试错成本**：基于检索到的相关经验减少盲目探索

## 在 AutoML-Agent 中的应用 / Application in AutoML-Agent

AutoML-Agent 使用检索增强规划策略：
1. **检索阶段**：根据任务描述检索相关 ML 知识
2. **规划阶段**：生成多个候选 AutoML 计划
3. **执行阶段**：Manager Agent 协调四个专门 Agent 并行执行子任务

## 与标准 RAG 的区别 / Comparison with Standard RAG

| 维度 | 标准 RAG | 检索增强规划 |
|------|---------|-------------|
| 目标 | 回答问题/生成文本 | 生成行动计划 |
| 检索内容 | 事实性知识 | 流程/模式/案例 |
| 输出 | 文本片段 | 结构化计划 |
| 应用场景 | 问答、内容生成 | 任务规划、执行 |

## 相关实体 / Related Entities

- [[AutoML-Agent]] - 提出检索增强规划的框架
- [[Manager-Agent]] - 协调检索增强规划执行的协调者

## 来源依据 / Sources

- [[raw/papers/extracted/AutoML-Agent.txt]] - 论文全文，PyMuPDF 提取

---

*最后更新 / Last Updated：2026-04-21*