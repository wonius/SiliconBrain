---
title: Plan-Reuse / 计划复用
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]'
links:
- '[[AgentReuse]]'
- '[[LLM-Agent-Planning]]'
- '[[Semantic-Cache]]'
tags:
- 概念
- LLM智能体
- 延迟优化
- 计划生成
---

# Plan-Reuse / 计划复用

## 定义

计划复用（Plan Reuse）是一种通过缓存和复用已生成的计划来减少 LLM 驱动的智能体响应延迟的技术。

## 核心挑战

1. **请求相似性定义**：语义相似但关键参数不同的请求应判定为可复用
2. **参数替换**：识别并替换计划中的关键参数
3. **结构化表示**：将非结构化计划转换为可执行的步骤结构

## AgentReuse 方法

AgentReuse 提出的三步解决方案：

1. **意图分类**：将请求分类到统一意图类别
2. **参数提取**：移除关键参数后计算相似度
3. **结构化复用**：存储和执行结构化计划

## 性能收益

| 指标 | 数值 |
|------|------|
| 有效复用率 | 93% |
| 延迟降低 | 93.12% |
| 额外开销 | <10ms |

## 相关页面

- [[AgentReuse]] - 计划复用的具体实现
- [[Semantic-Cache]] - 语义缓存
- [[LLM-Agent-Planning]] - LLM 智能体规划

---

*最后更新：2026-04-21*
