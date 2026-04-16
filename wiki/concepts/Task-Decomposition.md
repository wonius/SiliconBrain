---
title: Task-Decomposition / 任务分解
type: concept
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/LLM-PlanningSurvey_planning_2402.02716.pdf]
links: [[LLM-Agent], [Planning], [Sub-Task], [Divide-and-Conquer]]
tags: [task_decomposition,planning,reasoning,LLM]
---

# Task-Decomposition / 任务分解

## 定义

将复杂任务拆分为多个可管理的子任务，依次为每个子任务进行规划的策略。LLM Agent 规划能力五方向之一。

## 核心公式

```
g0, g1, · · · , gn = decompose(E, g; Θ, P)
pi = (ai0, ai1, · · · , aim) = sub-plan(E, gi; Θ, P)
```

- **decompose**：分解函数
- **gi**：第 i 个子任务
- **pi**：子任务的规划

## 方法分类

### 1. 简单分解

直接按照固定规则分解任务。
- 示例：烹饪任务 → 准备食材 → 烹饪 → 装盘

### 2. 层级分解

按照层级结构分解为树形。

```
Root Task
├── Subtask A
│   ├── Step A1
│   └── Step A2
└── Subtask B
    ├── Step B1
    └── Step B2
```

### 3. 递归分解

递归分解直到子任务足够简单。终止条件：
- 子任务可直接执行
- 达到最大分解深度
- 分解收益递减

## 代表方法

| 方法 | 论文 | 特点 |
|------|------|------|
| HuggingGPT | 2023 | 连接多个 AI 模型协作 |
| ProgPrompt | 2023 | 分解为可执行程序 |
| Chain-of-Thought | 2022 | 分解推理步骤 |

## 优势

- **降低复杂度**：将复杂问题简化为简单问题
- **可解释性**：每步规划清晰可见
- **错误定位**：便于找出规划失败原因
- **并行处理**：独立子任务可并行执行

## 挑战

| 挑战 | 缓解方法 |
|------|---------|
| 子任务依赖关系 | 拓扑排序 |
| 分解质量 | 人工审核/评估 |
| 信息丢失 | 层级分解 |
| 累积误差 | 回溯/反思机制 |

## 相关页面

- [[LLM-PlanningSurvey]] - 综述论文
- [[LLM-Agent]] - LLM Agent 概念
- [[Planning]] - 规划概念
- [[Sub-Task]] - 子任务概念
