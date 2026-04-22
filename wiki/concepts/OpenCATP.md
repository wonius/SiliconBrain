---
title: OpenCATP
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/CATP-LLM.txt]
links:
  - [[CATP-LLM]]
  - [[Cost-Aware Tool Planning]]
tags: [概念, 评估数据集, 工具规划]
---

# OpenCATP / Cost-Aware Tool Planning Dataset

## 定义

OpenCATP 是 CATP-LLM 提出的首个成本感知工具规划评估数据集，包含 11,100 个评估样本，其中 2,400 个用于非顺序规划评估。数据集支持测量工具执行成本，并包含 QoP（Quality of Plan）度量用于综合评估规划质量。

## 数据集规模

| 类别 | 样本数 |
|------|-------|
| 总样本数 | 11,100 |
| 非顺序规划评估样本 | 2,400 |
| 多样化任务覆盖 | 多个领域 |

## 关键设计

### 1. 成本可测量

数据集中的任务设计使得工具执行成本（执行时间、内存消耗）可以被准确测量，为 QoP 指标提供数据支撑。

### 2. QoP 综合度量

每个工具规划样本都可以计算其 QoP（Quality of Plan），同时反映任务性能和执行成本。

### 3. 非顺序规划覆盖

2,400 个非顺序规划样本，专门用于评估 CATP-LLM 等方法在多分支并行规划场景下的表现。

## 与现有数据集的对比

| 数据集 | 非顺序规划 | 工具执行成本 | QoP 度量 |
|--------|---------|-----------|---------|
| API-Bank | ✗ | ✗ | ✗ |
| ToolBench | ✗ | ✗ | ✗ |
| ToolLLM | ✗ | ✗ | ✗ |
| **OpenCATP** | **✓ (2,400)** | **✓** | **✓** |

## 来源

- [[CATP-LLM]]

---

*最后更新：2026-04-20*
