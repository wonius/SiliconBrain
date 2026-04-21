---
title: Web-Agent / 网页智能体
description: 基于 LLM 的智能体，能够自主导航网页、提取信息并执行多步任务的系统
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AgentFold.txt]]'
links:
- '[[LLM-Agent-Planning]]'
- '[[上下文折叠]]'
- '[[上下文管理]]'
- '[[Long-Horizon-Planning]]'
- '[[AgentFold]]'
tags:
- 概念
- 智能体
- 网页导航
- 信息提取
---

# Web-Agent / 网页智能体

## 定义 / Definition

网页智能体（Web Agent）是基于 LLM 的智能体，能够自主导航网页、提取信息并执行多步任务，是 LLM Agent 在网页场景的具体应用。

## 核心挑战 / Core Challenges

### 长程任务的信息寻求

网页信息寻求是现代进步的基础，但受限于：
- **人类认知限制**：注意力和耐力有限
- **任务复杂性**：需要多步探索和信息综合
- **上下文管理**：长程交互中的上下文饱和问题

### 现有方案的问题

| 方案 | 问题 |
|------|------|
| ReAct 类 Agent | 累积全部历史，导致上下文饱和 |
| 机械总结方法 | 每步总结全部历史，可能丢失关键细节 |

## 解决方向 / Solutions

### AgentFold 的主动上下文管理

AgentFold 提出上下文折叠机制解决长程任务挑战：
- **粒度凝缩**：保留重要细粒度细节
- **深度整合**：抽象整个多步子任务
- **结果**：100 轮交互后仅 7k tokens

## 关键特性 / Key Features

1. **自主导航**：理解网页结构，导航到目标页面
2. **信息提取**：从网页中提取关键信息
3. **多步任务**：处理需要多次交互的复杂任务
4. **上下文管理**：管理长程交互中的信息

## 相关实体 / Related Entities

- [[AgentFold]] - 长程网页智能体的代表性实现

## 来源依据 / Sources

- [[raw/papers/extracted/AgentFold.txt]] - 论文全文，PyMuPDF 提取

---

*最后更新 / Last Updated：2026-04-21*