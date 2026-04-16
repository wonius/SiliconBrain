---
title: Compositional-Tasks / 组合任务
type: concept
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]
links: [[Instruction-Tuning], [CESAR], [Atomic-Task], [N-D-Task]]
tags: [compositional,instruction_tuning,dialogue,constraint]
---

# Compositional-Tasks / 组合任务

## 定义

组合任务是指需要同时满足多个约束条件或遵循多个子任务指令的复杂任务。

## 核心概念

### Atomic Task / 原子任务

单一约束或单一目标的任务。

示例：
- 生成以 "Hello" 开头的回复
- 包含关键词 "apple" 的回复
- 预测对话情感

### Compositional Task / 组合任务

多个约束或多个目标的组合。

示例：生成以 "Hello" 开头**且**包含 "apple" **且**情感为积极的回复

## CESAR 格式

CESAR 将组合任务定义为 ICΛ − ψ：

- **IC**：指令 + 上下文
- **Λ**：对话组件的多重集 {g(λ1),...,g(λm)}
- **ψ**：输出

## n-D Task / n 维任务

| 任务类型 | 定义 | 示例 |
|---------|------|------|
| 0-D Task | 无对话组件约束 | 直接响应生成 |
| 1-D Task | 1 个对话组件约束 | 仅情感约束 |
| 2-D Task | 2 个对话组件约束 | 情感 + 关键词 |
| n-D Task | n 个对话组件约束 | 多个复杂约束 |

## 组合爆炸问题

N 个原子任务可以产生 O(N²) 级别的组合数量：

| 原子任务数 | 可能的组合数 |
|-----------|-------------|
| 10 | 45 |
| 48 | 1,128 |
| 86 | 3,655 |

挑战：
1. **人工标注成本高**：为每个组合编写合适指令
2. **无效组合**：简单拼接可能产生无意义任务
3. **规模限制**：难以覆盖所有组合

## CESAR 的解决方案

### 自动组合规则

1. **可行性检查**：确保组合不产生矛盾
2. **有效性检查**：确保组合有实际意义
3. **程序化生成**：自动生成组合指令

### 规则示例

| 组合类型 | 可组合 | 说明 |
|---------|-------|------|
| beginswith + keyword | ✅ | 生成同时满足开头和关键词的回复 |
| emotion + act | ✅ | 同时满足情感和对话行为 |
| contradictory | ❌ | 避免矛盾的约束组合 |

## 相关页面

- [[CESAR]] - 组合指令自动生成框架
- [[Instruction-Tuning]] - 指令微调
- [[Atomic-Task]] - 原子任务概念
- [[N-D-Task]] - N 维任务概念
