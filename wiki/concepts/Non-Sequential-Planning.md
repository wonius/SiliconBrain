---
title: Non-Sequential Planning
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/CATP-LLM.txt]
links:
  - [[CATP-LLM]]
  - [[CAORL]]
  - [[Tool Planning Language]]
tags: [概念, 工具规划, 并行执行]
---

# Non-Sequential Planning / 非顺序规划

## 定义

非顺序规划（Non-Sequential Planning）是指具有多个分支的工具计划，其中多个工具可以并行执行以降低总执行时间。与顺序规划（工具依次执行）相比，非顺序规划在复杂任务中能显著减少总体执行成本。

## 核心特征

### DAG 结构

非顺序规划可以用有向无环图（DAG）表示：
- **节点**：工具调用
- **边**：依赖关系（一个工具接受另一个工具的输出作为输入）

### 并行执行

DAG 结构允许无依赖关系的工具并行执行：
- 减少总执行时间
- 降低内存峰值（工具在不同时间运行）

## 为什么 LLM 难以生成非顺序规划

1. **自然语言的线性本质**：自然语言按顺序表达，难以描述分支和并行依赖
2. **JSON 等格式的局限性**：LLM 难以有效理解 JSON 中的非线性嵌套结构
3. **缺乏成本感知**：传统方法不考虑并行执行的成本收益

## CATP-LLM 的解法：TPL

TPL 通过将工具和依赖 token 化，解决了 LLM 生成和理解非顺序规划的问题：
- 工具 token：`[tool_A]`
- 依赖 token：`[hdependency_1i]`（表示接受 X 的输出作为输入）
- 规划即序列：LLM 通过预测 token 序列生成任意结构的规划

## 关键指标

| 指标 | 值 | 说明 |
|------|-----|------|
| OpenCATP 非顺序样本数 | 2,400 | 首个非顺序规划评估数据集 |
| 非顺序规划 QoP 提升 | 92%-499% | CATP-LLM vs GPT-4 |
| 顺序规划 QoP 提升 | 2%-41% | CATP-LLM vs GPT-4 |

## 来源

- [[CATP-LLM]]

---

*最后更新：2026-04-20*
