---
title: PDDL / Planning Domain Definition Language
type: entity
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/AGENTGEN_planning_2408.00764.pdf]
links: [[AGENTGEN], [Planning-Task], [Domain-File], [Problem-File]]
tags: [planning,domain_specific_language,formalism]
---

# PDDL / Planning Domain Definition Language

## 基本信息

| 字段 | 内容 |
|------|------|
| 全称 | Planning Domain Definition Language |
| 类型 | 领域特定语言 / Domain-Specific Language |
| 用途 | 规划问题描述 / Planning Problem Description |
| 相关论文 | [[summary-AGENTGEN]] |

## 定义

PDDL 是一种用于描述规划问题的标准语言，最初由 AIPS'98 规划竞赛提出，已成为人工智能规划领域的标准建模语言。

核心思想：将规划问题形式化为结构化描述，使规划器（Planner）能够自动推理并生成动作序列。

## PDDL 问题结构

### Domain File / 领域文件

定义环境 E，包含：

| 组件 | 说明 |
|------|------|
| Predicates | 状态谓词定义 |
| Actions | 动作及其前置条件和效果 |
| Transition Function | 状态转移函数 |

### Problem File / 问题文件

定义任务 T，包含：

| 组件 | 说明 |
|------|------|
| Objects | 问题中的对象 |
| Initial State (I) | 初始状态 |
| Goal State (G) | 目标条件 |

## 形式化定义

**Goal-directed Deterministic Planning**：

规划问题定义为元组 **P = (T, E)**：

```
E = (A, S, T: S × A → S)  # 环境
T = (G, I)  # 任务
```

- **A**：动作空间
- **S**：状态空间
- **G**：目标条件
- **I**：初始状态

## 在 AGENTGEN 中的应用

AGENTGEN 使用 PDDL 作为规划任务的实现语言：

1. **环境生成**：自动生成 PDDL Domain 文件
2. **任务生成**：自动生成 PDDL Problem 文件
3. **轨迹获取**：使用 FastDownward 规划器获取最优轨迹

## 相关页面

- [[summary-AGENTGEN]] - 详细介绍
- [[Planning-Task]] - 规划任务概念
- [[FastDownward]] - 规划器
