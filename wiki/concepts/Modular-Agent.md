---
title: Modular-Agent / 模块化智能体
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/WeakToolLearners_planning_2401.07324.pdf]]'
links:
- '[[Multi-Agent]]'
- '[[Task-Decomposition]]'
- '[[Tool-Use]]'
tags:
- modular
- agent
- decomposition
---
# Modular-Agent / 模块化智能体

> **Note**: This is a stub page for Modular-Agent concept, derived from WeakToolLearners.

## 一句话总结 / One-Sentence Summary

模块化智能体通过将复杂能力分解为独立组件，实现专门化训练和灵活组合。

## 核心概念 / Core Concepts

### 什么是模块化智能体

模块化智能体架构将单一智能体的综合能力分解为多个专门化组件：
- 每个组件专注特定子任务
- 组件可独立训练和更新
- 组合后实现完整功能

### WeakToolLearners 的三组件分解

| 组件 | 职责 | 专注能力 |
|------|------|----------|
| Planner | 任务规划 | 理解用户查询，规划解决步骤 |
| Caller | 工具调用 | 调用外部 APIs/函数 |
| Summarizer | 结果总结 | 整合工具返回信息 |

## 模块化优势 / Advantages

1. **专门化**：每个组件针对其任务优化
2. **可扩展**：添加新组件即可扩展能力
3. **可更新**：组件独立更新不影响整体
4. **资源效率**：可用小型 LLM 构建专门组件

## 相关概念 / Related Concepts

- [[Multi-Agent]] - 多智能体系统的协作模式
- [[Task-Decomposition]] - 任务分解机制
- [[Tool-Use]] - 工具使用能力

## 来源依据 / Sources

- [[raw/papers/WeakToolLearners_planning_2401.07324.pdf]]
---

*最后更新 / Last Updated：2026-04-18*
