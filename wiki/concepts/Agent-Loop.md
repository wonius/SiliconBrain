---
title: Agent Loop
description: Agent 框架的核心运行机制，While 循环驱动 LLM 推理与工具调用，直到任务完成
type: concept
created: 2026-04-18
updated: 2026-04-20
sources:
  - "[[wiki/summaries/详尽地带你从零开始设计实现一个AI-Agent框架]]"
links:
  - "[[上下文工程]]"
  - "[[LLM-Call]]"
  - "[[Tools-Call]]"
  - "[[ReAct]]"
tags: [概念, Agent框架, 核心机制]
---

# Agent Loop

## 定义

Agent Loop 是 Agent 框架的核心引擎，本质是一个 While 循环，每一次迭代是一次 LLM 推理外加工具调用和上下文处理。

## 工作流程

```
初始上下文（系统提示词+用户请求）
    ↓
[agent loop开始]
    ↓
agent读取上下文 → 思考 → 决定行动
    ↓
执行工具/行动 → 获得结果
    ↓
结果追加到上下文
    ↓
[循环继续或结束]
    ↓
完成(当某一次Turn不再执行工具即表示完成)
```

## 每次迭代（Turn）的结构

```
初始化上下文（用户请求）
  ↓
┌─────────────────────────────────┐
│  Agent Loop                     │
│                                 │
│  ┌─────────────────────┐        │
│  │ Turn N              │        │
│  │  LLM Call 推理              │
│  │  → 解析LLM响应              │
│  │  → 执行工具                 │
│  │  → 返回结果，更新上下文      │
│  └─────────────────────┘        │
│           ↓                     │
│  [继续下一轮或退出]              │
└─────────────────────────────────┘
```

## 核心组件

| 组件 | 说明 |
|------|------|
| LLM Call | 发起 LLM 推理 |
| Tool Call Parser | 解析 LLM 返回的工具调用 |
| Tool Exec | 执行具体的工具 |
| Context Manager | 管理上下文的读取和更新 |

## 安全机制

通常设置迭代上限（MAX_TURNS），防止无限循环导致上下文爆炸或资源耗尽。

## 相关概念

- [[上下文工程]] - Agent Loop 中设计如何管理上下文
- [[ReAct]] - Agent Loop 的理论基础之一
- [[Tools-Call]] - Agent Loop 中的一环
- [[上下文管理]] - 在 Agent Loop 中被读取和更新

## 来源

- [[详尽地带你从零开始设计实现一个AI Agent框架]] - 主要参考（源）

---

*最后更新：2026-04-20*