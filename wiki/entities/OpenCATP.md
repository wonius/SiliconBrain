---
title: OpenCATP
type: entity
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/CATP-LLM.txt]
links:
  - [[CATP-LLM]]
  - [[Cost-Aware Tool Planning]]
tags: [实体, 评估数据集, 工具规划]
---

# OpenCATP / Open Cost-Aware Tool Planning Dataset

## 基本信息

| 字段 | 内容 |
|------|------|
| 全称 | OpenCATP |
| 提出者 | Duo Wu et al. (Tsinghua) |
| 发布 | 伴随 CATP-LLM 论文 |
| 网址 | https://github.com/duowuyms/OpenCATP-LLM |

## 数据集规模

| 类别 | 样本数 |
|------|-------|
| 总样本数 | 11,100 |
| 非顺序规划评估样本 | 2,400 |
| 任务覆盖 | 多领域（视觉、语言等） |

## 关键设计

- **成本可测量**：每个任务可测量工具执行时间和内存消耗
- **QoP 度量**：统一规划质量指标（任务性能 + 执行成本）
- **非顺序规划**：2,400 个多分支并行规划样本

## 首个特性

OpenCATP 是首个同时支持：
1. 非顺序规划评估
2. 工具执行成本测量
3. QoP 综合质量度量

的数据集。

## 来源

- [[CATP-LLM]]

---

*最后更新：2026-04-20*
