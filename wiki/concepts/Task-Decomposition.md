---
title: Task-Decomposition / 任务分解
type: concept
created: 2026-04-17
updated: 2026-04-17
sources:
- '[[raw/papers/LLM-PlanningSurvey_planning_2402.02716.pdf]]'
- '[[raw/papers/AGENTGEN_planning_2408.00764.pdf]]'
links:
- '[[LLM-Agent-Planning]]'
- '[[entities/AGENTGEN]]'
- '[[Plan-Selection]]'
- '[[PDDL]]'
- '[[agentgen-vs-planning-survey]]'
tags:
- concept
- planning
- llm-agent
---
# Task-Decomposition / 任务分解

## 定义
把复杂目标拆解为更小、可执行、可验证的子任务序列。

## 在 Batch 1 的位置
- 在 [[LLM-PlanningSurvey]] 中是核心分类维度之一。  
- 在 [[AGENTGEN]] 中通过任务生成与难度演化实现可训练的数据分解路径。

## 关键价值
- 降低单步推理复杂度。  
- 便于插入外部工具与检查点。  
- 有助于提升失败恢复能力。

## 相关页面
- [[Plan-Selection]]
- [[AGENTGEN]]
- [[PDDL]]
