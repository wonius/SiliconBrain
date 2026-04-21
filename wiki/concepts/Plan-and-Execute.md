---
title: Plan-and-Execute
description: 先计划后执行的 Agent 工作流；以显式计划约束长链任务的搜索空间
type: concept
created: 2026-04-20
updated: 2026-04-20
sources:
  - "[[raw/articles/详尽地带你从零开始设计实现一个AI Agent框架.md]]"
links:
  - "[[ReAct]]"
  - "[[Agent-Loop]]"
  - "[[Task-Decomposition]]"
  - "[[Reflection]]"
tags:
  - 概念
  - Agent模式
  - 规划
---
# Plan-and-Execute

## 定义
Plan-and-Execute 是一种典型的 Agent 工作流：
1) 先生成一个显式的多步计划（Plan）
2) 再按步骤逐一执行（Execute）
3) 必要时进行再规划（Replan）

它的价值不在于“计划写得多漂亮”，而在于用计划把任务分解成可验证的、可回滚的增量步骤。

## 核心机制（工程视角）
- **计划阶段输出结构化产物**：步骤列表、每步的输入/输出、验证方式、失败回退策略。
- **执行阶段强制闭环**：每步执行后必须拿到可观察结果（tool result / diff / test output），再进入下一步。
- **再规划触发条件**：当验证失败、环境变化、或发现依赖缺失时，允许回到 Plan 阶段更新计划。

## 优势与代价
### 优势
- 对长链任务更友好：降低“边做边想”带来的局部最优与漂移。
- 更容易引入验证：每一步天然对应一条 check（lint/test/verify）。

### 代价
- 计划可能过期：环境信息不足时，计划会在执行中不断失真。
- 容易“计划过重”：计划过长会占用上下文预算，反而降低执行质量。

## 适用边界（经验法则）
- 适合：多步骤、依赖关系明确、每步可验证的任务（例如代码迁移、模块重构、数据修复流水线）。
- 不适合：探索性强、信息极不完整的任务（例如开放式调研、需求未定义的产品设计）。

## 相关概念
- [[ReAct]]：Plan-and-Execute 可以看作对 ReAct 的“前置规划”强化。
- [[Agent-Loop]]：执行仍然发生在 Loop 里，只是每轮目标更明确。
- [[Task-Decomposition]]：计划本质是任务分解的显式化。
- [[Reflection]]：执行后的反思可作为再规划的信号源。
