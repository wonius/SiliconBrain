---
title: Multi-Agent / 多智能体系统
type: concept
created: 2026-04-18
updated: 2026-04-19
sources:
- '[[raw/papers/AutoML-Agent_planning_2410.02958.pdf]]'
- '[[raw/papers/WeakToolLearners_planning_2401.07324.pdf]]'
links:
- '[[LLM-Agent-Planning]]'
- '[[Task-Decomposition]]'
- '[[Tool-Use]]'
- '[[AgentBoard]]'
tags:
- multi-agent
- agent-framework
- collaboration
---
# Multi-Agent / 多智能体系统

> **Note**: This is a stub page for the Multi-Agent concept, derived from AutoML-Agent and WeakToolLearners papers.

## 一句话总结 / One-Sentence Summary

多智能体系统通过多个专门化 Agent 协作分工，提升复杂任务的解决效率和能力边界。

## 核心概念 / Core Concepts

### 什么是 Multi-Agent

Multi-Agent 系统指由多个独立智能体（Agent）组成的计算框架，每个智能体负责特定子任务，通过协作完成复杂目标。

### 核心特征

1. **任务分解**：复杂任务被分解为多个子任务
2. **专门化**：每个智能体专注特定能力
3. **协作**：智能体之间通过信息交换协调行动
4. **模块化**：组件可独立更新和部署

## 相关框架 / Related Frameworks

### AutoML-Agent 框架

AutoML-Agent 提出多智能体协作覆盖全流程 AutoML：
- Agent Manager：核心协调智能体
- Prompt Agent：指令解析
- Data Agent：数据处理
- Model Agent：模型开发
- Operation Agent：操作执行

### WeakToolLearners 框架

三组件分解方案：
- Planner：任务规划
- Caller：工具调用
- Summarizer：结果总结

## 与单智能体的区别 / vs Single-Agent

| 维度 | 单智能体 | 多智能体 |
|------|---------|---------|
| 能力边界 | 受限于单一模型容量 | 可组合多模型能力 |
| 任务处理 | 需兼顾所有子任务 | 专门化处理各子任务 |
| 可扩展性 | 整体替换 | 组件独立更新 |
| 通信开销 | 无 | 需要协调机制 |

## 相关概念 / Related Concepts

- [[LLM-Agent-Planning]] - 单智能体规划的基础理论
- [[Task-Decomposition]] - 任务分解机制
- [[Tool-Use]] - 工具使用能力
- [[AgentBoard]] - 评估基准

## 相关实体 / Related Entities

- [[AgentBoard]] - 多智能体规划能力评测基准
- [[AutoDroid]] - 多智能体 Android 任务自动化

## 来源依据 / Sources

- [[raw/papers/AutoML-Agent_planning_2410.02958.pdf]]
- [[raw/papers/WeakToolLearners_planning_2401.07324.pdf]]
---

*最后更新 / Last Updated：2026-04-19*
