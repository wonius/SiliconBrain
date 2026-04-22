---
title: FastDownward
type: entity
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/AGENTGEN.txt]
links:
  - [[AGENTGEN]]
  - [[PDDL]]
tags: [实体, 规划器, 工具]
---

# FastDownward

## 基本信息

| 字段 | 内容 |
|------|------|
| 全称 | FastDownward |
| 类型 | 领域无关规划器（Domain-Independent Planner） |
| 网址 | https://www.fast-downward.org/ |

## 在 AGENTGEN 中的作用

[[AGENTGEN]] 使用 FastDownward 作为 PDDL 领域无关规划器，在生成的环境上合成最优轨迹（optimal trajectories），用于训练 LLM 的规划能力。

FastDownward 的使用确保了 AGENTGEN 合成的轨迹数据具有高质量（最优性），而非仅满足性（satisficing）。

## 为什么使用领域无关规划器

| 特性 | 领域特定规划器 | FastDownward（领域无关） |
|------|------------|----------------------|
| 适用范围 | 单一领域 | 任意 PDDL 领域 |
| 轨迹最优性 | 依赖设计 | 可保证最优 |
| 与 AGENTGEN 兼容性 | 低 | **高**（592 个不同环境） |

## 来源

- [[AGENTGEN]]

---

*最后更新：2026-04-20*
