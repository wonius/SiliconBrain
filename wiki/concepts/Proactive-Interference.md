---
title: Proactive-Interference / 前摄干扰
description: 认知科学中的干扰现象，先前信息干扰新信息检索，LLM表现出与人类类似的干扰模式
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/ConRepTransfer_context_modeling_2506.08184.txt]]'
links:
- '[[Working-Memory-Limits]]'
- '[[LongContext]]'
- '[[Interference-Endurance-Score]]'
tags:
- 概念
- 认知科学
- 工作记忆
- LLM局限
---

# Proactive-Interference / 前摄干扰

## 定义 / Definition

前摄干扰（Proactive Interference，PI）是认知科学中的经典现象，指先前学习的信息干扰对新信息的记忆和检索。在 LLM 中表现为：当上下文中存在语义相似的干扰项时，模型检索准确率呈对数线性下降。

## 核心机制 / Core Mechanism

### 干扰源 / Source of Interference

语义相似的干扰项是最常见的形式：
- Key-Value 追踪任务（如血压读数序列）
- 重复的键名但不同的值
- 检索目标被相似干扰项"覆盖"

### 对数线性下降 / Log-Linear Decline

LLM 检索准确率随干扰量增加呈对数线性下降至接近零：
- 干扰项数量与检索错误率呈正相关
- 即使目标值明确位于查询附近
- 错误主要来自检索先前覆盖的值

## 在 LLM 中的发现 / Findings in LLMs

### 独立性 / Independence

干扰效应独立于输入长度：
- 控制上下文长度后，增加干扰项仍产生相同下降
- 输入长度和干扰是影响检索的独立因素
- 挑战了"更长上下文 = 更好检索"的假设

### 抗干扰能力差异 / Anti-Interference Variance

- 不同模型抗干扰能力差异显著
- 更大模型（更高参数）具有更高的抗干扰能力
- 这是一个有用的判别特征

### 提示工程的效果有限 / Limited Prompt Engineering Effect

尝试减轻干扰（如指示模型忽略早期输入）：
- 效果有限
- LLM 无法主动抑制过时关联
- 表明这是基本架构限制

## 关键指标 / Key Metric

### IES (Interference Endurance Score)

抗干扰耐受度分数：
- 量化模型抗干扰能力
- 与模型规模相关
- 可用于评估和比较模型

## 与其他现象的关系 / Relationship with Other Phenomena

| 相关现象 | 关系 |
|---------|------|
| 工作记忆瓶颈 | 干扰揭示了超越上下文访问的更深层限制 |
| 上下文压缩 | ACON 等压缩方法可能无法解决干扰问题 |
| 长上下文建模 | 需要同时考虑长度和干扰两个维度 |

## 来源依据 / Sources

- [[raw/papers/extracted/ConRepTransfer_context_modeling_2506.08184.txt]] - 论文全文，PyMuPDF 提取

---

*最后更新 / Last Updated：2026-04-21*