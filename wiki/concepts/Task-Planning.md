---
title: Task-Planning / 任务规划
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/WeakToolLearners_planning_2401.07324.pdf]]'
links:
- '[[LLM-Agent-Planning]]'
- '[[Task-Decomposition]]'
- '[[Plan-Selection]]'
tags:
- task-planning
- planning
- agent
---
# Task-Planning / 任务规划

> **Note**: This is a stub page for Task-Planning concept.

## 一句话总结 / One-Sentence Summary

任务规划是智能体将复杂用户查询分解为可执行步骤序列的能力。

## 核心概念 / Core Concepts

### 什么是任务规划

任务规划 (Task Planning) 是 LLM Agent 的核心能力之一，涉及：
- 理解用户意图
- 将任务分解为子任务
- 确定执行顺序
- 规划资源使用

### 规划在 WeakToolLearners 中

Planner 组件负责：
1. 理解用户查询
2. 规划解决步骤
3. 确定工具调用顺序
4. 处理规划失败的重试

## 相关概念 / Related Concepts

- [[LLM-Agent-Planning]] - LLM 主导的规划理论
- [[Task-Decomposition]] - 任务分解机制
- [[Plan-Selection]] - 候选方案评估与选择

## 来源依据 / Sources

- [[raw/papers/WeakToolLearners_planning_2401.07324.pdf]]
---

*最后更新 / Last Updated：2026-04-18*
