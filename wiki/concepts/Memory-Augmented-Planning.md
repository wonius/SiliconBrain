---
title: Memory-Augmented-Planning / 记忆增强规划
type: concept
created: 2026-04-17
updated: 2026-04-17
sources:
- '[[raw/papers/LLM-PlanningSurvey_planning_2402.02716.pdf]]'
- '[[raw/papers/AutoDroid_query_understanding_2308.15272.pdf]]'
links:
- '[[Reflection]]'
- '[[LLM-Agent-Planning]]'
- '[[entities/AutoDroid]]'
- '[[agentgen-vs-planning-survey]]'
tags:
- concept
- planning
- memory
- rag
---
# Memory-Augmented-Planning / 记忆增强规划

## 定义
把历史状态、经验轨迹或检索信息显式引入规划流程，提升多步任务执行稳定性。

## Batch 1 证据
- [[LLM-PlanningSurvey]] 对记忆增强路径做了系统综述。  
- [[AutoDroid]] 在移动端给出 memory injection 的工程化实现。

## 关键价值
- 降低重复试错。  
- 提升跨步骤一致性。  
- 对真实环境交互型任务收益明显。

## 相关页面
- [[Reflection]]
- [[AutoDroid]]
- [[LLM-Agent-Planning]]
