---
title: AGENTGEN
type: entity
created: 2026-04-17
updated: 2026-04-20
sources: [raw/papers/extracted/AGENTGEN.txt]
links: [[BI-EVOL]], [[Inspiration Corpus]], [[Environment-Task-Generation]], [[AgentBoard], [[PDDL], [[KDD 2025]]
tags: [实体, 框架, Agent训练, 规划]
---

# AGENTGEN

## 定义与概述

AGENTGEN（Enhancing Planning Abilities for Large Language Model based Agent via Environment and Task Generation）是由 Microsoft 和香港大学提出的 Agent 训练框架，通过 LLM 自动生成多样化的环境和规划任务，合成轨迹数据进行指令微调，显著提升 LLM 的规划能力。

## 关键数据

| 数据 | 值 |
|------|-----|
| 环境数量 | 592 |
| 每环境任务数 | 20 |
| 轨迹总数 | 7,246 |
| Llama-3.1-8B 提升 | 10x+ (3.0 → 33.3 progress rate) |
| Llama-3.1-70B vs GPT-4 | 81.5 vs 81.2（超越） |

## 核心组件

1. **Inspiration Corpus**：多样化文本片段作为环境生成上下文
2. **环境库（Environment Library）**：迭代存储和扩展高质量生成环境
3. **BI-EVOL**：双向进化，同时向简单和困难方向演化任务

## 接收会议

- [[KDD 2025]] Research Track

## 相关页面

- [[BI-EVOL]]
- [[Inspiration Corpus]]
- [[Environment-Task-Generation]]
- [[AgentBoard]]
- [[PDDL]]

---

*最后更新：2026-04-20*
