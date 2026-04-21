---
title: Long-Horizon-Planning / 长程规划
description: Agent 处理需要数百步交互和多轮推理的复杂任务的能力，涉及规划、记忆管理和适应性调整
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AgentFold.txt]]'
links:
- '[[LLM-Agent-Planning]]'
- '[[Task-Decomposition]]'
- '[[上下文折叠]]'
- '[[上下文管理]]'
- '[[AgentFold]]'
tags:
- 概念
- 规划
- 智能体
- 长程任务
---

# Long-Horizon-Planning / 长程规划

## 定义 / Definition

长程规划（Long-Horizon Planning）指 Agent 处理需要数百步交互和多轮推理的复杂任务的能力，涉及规划、记忆管理和适应性调整。

## 核心挑战 / Core Challenges

### 上下文饱和问题

长程任务面临根本性两难困境：
1. **信息完整性 vs 上下文饱和**：累积全部历史导致上下文膨胀
2. **细节保留 vs 灾难性丢失**：机械总结可能不可逆丢失关键信息

### 具体表现

- **ReAct 类 Agent**：将整个推理-动作-观察历史累积在上下文中，被原始网页数据的噪声淹没
- **机械总结方法**：每步总结全部历史，可能在单次总结中丢失关键细节

## 解决方向 / Solutions

### 主动上下文管理

AgentFold 提出主动上下文折叠机制：
- **上下文视为工作空间**：动态认知工作空间，主动雕塑
- **双尺度折叠**：粒度凝缩 + 深度整合
- **效果**：100 轮后仅 7k tokens，可扩展到 500 轮

### 可扩展性

长程规划的关键是：
- 上下文保持极简
- 关键信息不丢失
- 可处理 500+ 轮交互

## 关键特性 / Key Features

1. **多步推理**：处理需要多次推理链的任务
2. **记忆管理**：有效管理长程交互中的信息
3. **适应性调整**：根据任务进展调整策略
4. **上下文效率**：保持上下文简洁同时保留关键信息

## 相关实体 / Related Entities

- [[AgentFold]] - 实现长程规划能力的代表性框架

## 来源依据 / Sources

- [[raw/papers/extracted/AgentFold.txt]] - 论文全文，PyMuPDF 提取

---

*最后更新 / Last Updated：2026-04-21*