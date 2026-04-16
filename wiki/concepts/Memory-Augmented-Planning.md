---
title: Memory-Augmented-Planning / 记忆增强规划
type: concept
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/LLM-PlanningSurvey_planning_2402.02716.pdf],[raw/papers/AutoDroid_query_understanding_2308.15272.pdf]
links: [[LLM-Agent], [Planning], [Retrieval], [Experience]]
tags: [memory,planning,retrieval,LLM,agent]
---

# Memory-Augmented-Planning / 记忆增强规划

## 定义

通过额外的记忆模块增强 LLM Agent 的规划能力，在该模块中存储有价值的信息（常识知识、过去经验、领域知识等），规划时检索这些信息作为辅助信号。

## 核心公式

```
m = retrieve(E, g; M)
p = plan(E, g, m; Θ, P)
```

- **M**：记忆模块
- **retrieve**：检索函数
- **m**：检索到的记忆
- **p**：生成的规划

## 记忆类型

### 1. 情景记忆 / Episodic Memory

存储过去的具体经验。

```
Episode: {task, action, result, timestamp}
```

### 2. 语义记忆 / Semantic Memory

存储结构化的知识和事实。

```
Fact: {entity, relation, value, source}
```

### 3. 程序记忆 / Procedural Memory

存储如何执行任务的步骤。

```
Procedure: {task_type, steps, conditions}
```

### 4. 工作记忆 / Working Memory

当前任务上下文中的临时信息。

## 检索机制

| 方式 | 适用场景 |
|------|---------|
| 相似度检索 | 经验类记忆 |
| 关键词检索 | 事实类记忆 |
| 结构化查询 | 知识图谱 |

## 在 AutoDroid 中的应用

AutoDroid 通过探索 Android 应用构建 UI 转换图（UI Transition Graph, UTG）：

```
UI State A --[action:click]--> UI State B
UI State B --[action:input]--> UI State C
```

## 优势

- **知识复用**：过去的经验可用于新任务
- **减少幻觉**：基于真实记忆减少错误
- **个性化**：适应特定用户/环境
- **持续学习**：记忆可不断积累更新

## 相关页面

- [[LLM-PlanningSurvey]] - 综述论文
- [[LLM-Agent]] - LLM Agent 概念
- [[AutoDroid]] - 实际应用案例
- [[Retrieval]] - 检索机制
