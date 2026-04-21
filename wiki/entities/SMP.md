---
title: SMP / 中文人机对话技术评测
type: entity
created: 2026-04-21
updated: 2026-04-21
sources:
- '[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]'
links:
- '[[AgentReuse]]'
- '[[Intent-Classification]]'
tags:
- 实体
- 评测基准
- 对话系统
- 中文NLP
---

# SMP / 中文人机对话技术评测

## 定义

SMP（Evaluation of Chinese Human-Computer Dialogue Technology）是中国中文信息处理学会发布的中文人机对话技术评测数据集，是对话系统研究的重要基准之一。

## 在 AgentReuse 中的应用

在 AgentReuse 论文中，SMP 数据集被用于评估计划复用机制：
- 包含 2,664 个任务请求
- 覆盖 23 个意图类别（如 LAUNCH、QUERY、ROUTE 等）
- 包含文本请求如"明天早上到成都的航班时刻表"、"播放李清照的诗"等

## 数据集特点

| 特点 | 说明 |
|------|------|
| 语言 | 中文 |
| 任务类型 | 多意图对话任务 |
| 规模 | 2,664 个任务请求 |
| 意图类别 | 23 个 |

## 相关页面

- [[AgentReuse]] - 计划复用框架，使用 SMP 数据集进行评估

---

*最后更新：2026-04-21*
