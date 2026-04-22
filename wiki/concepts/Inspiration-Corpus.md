---
title: Inspiration Corpus
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/AGENTGEN.txt]
links:
  - [[AGENTGEN]]
  - [[BI-EVOL]]
tags: [概念, Agent训练, 数据生成]
---

# Inspiration Corpus / 灵感语料库

## 定义

Inspiration Corpus（灵感语料库）是 AGENTGEN 中用于驱动环境生成的文本片段集合，由多样化的领域文本片段组成，作为 LLM 生成环境规范时的上下文输入。

## 核心思想

LLM 在生成环境时存在归纳偏置（inductive bias），难以直接生成多样化的环境。因此，AGENTGEN 先从 Inspiration Corpus 中随机采样一个文本片段 ti，然后将 ti 作为上下文输入，引导 LLM 生成与 ti 相关的环境规范。

## 示例

输入文本片段：`"How to boost your diet with peanut butter powder?"`

生成的环境规范：`"You are a nutritionist tasked with creating a new healthy recipe book that prominently features peanut butter powder as a key ingredient."`

## AGENTGEN 中的具体实现

- **语料来源**：LIMA 数据集（一个指令微调数据集，具有充足的多样性）
- **采样方式**：随机采样文本片段
- **生成流程**：采样 → 拼接为 prompt 上下文 → LLM 生成环境规范 → LLM 生成 PDDL 代码

## 为什么多样性重要

Inspiration Corpus 的多样性直接决定了生成环境的覆盖面：
- 多样化的领域 → 多样化的 action space → 多样化的 state space
- 这对于 Agent 训练数据的泛化能力至关重要

## 与其他数据生成方法的对比

| 方法 | 数据来源 | 多样性 | 人工成本 |
|------|---------|--------|---------|
| 人工设计环境 | 专家知识 | 受限于专家经验 | 高 |
| **Inspiration Corpus** | **多样化文本片段** | **高** | **低** |
| 规则生成 | 预定义模板 | 受限于规则覆盖 | 中 |

## 来源

- [[AGENTGEN]]

---

*最后更新：2026-04-20*
