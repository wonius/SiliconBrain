---
title: ACON
type: entity
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/ACON.txt]
links:
  - [[上下文压缩]]
  - [[压缩准则优化]]
  - [[AppWorld]]
  - [[OfficeBench]]
tags: [实体, 框架, 上下文工程, LLM-Agent]
---

# ACON / Agent Context Optimization

## 定义与概述

ACON（Agent Context Optimization）是 Microsoft 和 KAIST 提出的统一 Agent 上下文压缩框架，通过失败驱动的压缩准则优化，在自然语言空间中对 LLM Agent 的交互历史和环境观察进行压缩，在降低内存占用的同时保持任务性能。

## 核心机制

1. **对比轨迹反馈**：收集"无压缩成功 + 有压缩失败"的对比轨迹
2. **自然语言梯度**：LLM 分析失败原因，生成压缩改进建议
3. **迭代优化**：UT（任务奖励最大化）+ CO（压缩成本最小化）
4. **蒸馏支持**：压缩准则可蒸馏到小模型，保留 95%+ 准确率

## 关键指标

| 指标 | 值 |
|------|-----|
| 峰值 token 减少 | 26-54% |
| 蒸馏后准确率保留 | 95%+ |
| 小模型提升 | +32% (AppWorld), +20% (OfficeBench), +46% (Multi-objective QA) |

## 评估基准

- [[AppWorld]]：15+ 交互步骤的多步 Agent 任务
- [[OfficeBench]]：办公场景 Agent 基准

## 相关页面

- [[上下文压缩]]
- [[压缩准则优化]]

---

*最后更新：2026-04-20*
