---
title: ReAct
description: 推理+执行+观察三步循环的 Agent 模式，由 Yao 等人于 2022 年提出
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
  - "[[wiki/summaries/详尽地带你从零开始设计实现一个AI-Agent框架]]"
links:
  - "[[Agent-Loop]]"
  - "[[Plan-and-Execute]]"
  - "[[Reflection]]"
  - "[[上下文工程]]"
tags: [概念, Agent模式, 理论]
---

# ReAct

## 定义

ReAct（Synergizing Reasoning and Acting in Language Models）是 2022 年 Yao 等人提出的 Agent 基础模式，核心思想是将推理（Reasoning）和执行（Acting）相结合。

## 核心机制

ReAct 智能体的运作基于一个循环过程，包括三个步骤：

| 步骤 | 说明 |
|------|------|
| 推理（Reasoning） | 依赖 LLM，分析当前任务状态，生产内部推理，决定下一步行动，核心思想是 CoT（Chain of Thought） |
| 执行（Acting） | 根据上一步的推理结果，执行具体的操作，例如查询信息或调用外部工具 |
| 观察（Observation） | 观察行动的结果，将反馈用于下一轮的思考；或者判断已达到最终答案，整理输出结果 |

## 与 CoT 的关系

CoT 提升的是 LLM 的推理能力，但缺点是缺少与外部世界的交互，从而缺少外部反馈来拓展自身的知识空间。ReAct 弥补了这一缺陷。

## 地位

ReAct 是当前主流 Agent 框架的基础，所有 Agent 核心实践都离不开 ReAct：将推理与执行结合起来。

## 相关概念

- [[Agent-Loop]] - ReAct 在其中执行
- [[Plan-and-Execute]] - 另一个 Agent 模式
- [[Reflection]] - 另一个 Agent 模式
- [[上下文工程]] - Agent 智能的核心

## 来源

- [[详尽地带你从零开始设计实现一个AI Agent框架]] - 主要参考

---

*最后更新：2026-04-18*