---
title: Grice Maxims
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/AMULET.txt]
links:
  - [[AMULET]]
  - [[Dialog Act]]
  - [[Multi-Turn Dialogue]]
tags: [概念, 多轮对话, 语言学, LLM评估]
---

# Grice Maxims / Grice 会话准则

## 定义

Grice Maxims（Grice 会话准则）是 Paul Grice 在"Logic and Conversation"(1975) 中提出的会话合作原则，包含四条基本准则和两条 AI 特定扩展准则。AMULET 框架将这些准则引入 LLM Judge，用于评估偏好响应在多轮对话中对会话合作原则的满足程度。

## 基本准则（Grice 1975）

| 准则 | 核心要求 | 违反示例 |
|------|---------|---------|
| **Quality（质量准则）** | 说真话，不说不确定或虚假的话 | 提供错误信息 |
| **Quantity（数量准则）** | 提供适量信息（既不过多也不过少） | 回答过于冗长或过于简略 |
| **Manner（方式准则）** | 表达清晰、有条理、无歧义 | 使用模糊或有歧义的语言 |
| **Relation（相关准则）** | 回答与问题相关 | 答非所问 |

## AI 扩展准则（Miehling et al. 2024）

| 准则 | 核心要求 | 说明 |
|------|---------|------|
| **Benevolence（善意准则）** | 体现道德责任和积极意图 | 帮助用户而非伤害 |
| **Transparency（透明准则）** | 承认约束和边界，不假装 | 承认不知道或能力限制 |

## AMULET 中的具体实现（12 个 Sub-Maxims）

AMULET 将每条准则细分为可评估的 sub-maxims：

- Quantity-1：响应是否有足够的信息
- Quantity-2：响应是否包含不必要的信息
- Quality-1：响应是否真实
- Relevance-1 / Relevance-2：响应是否与对话相关
- Manner-1 / Manner-2：响应的表达是否清晰、有条理
- Benevolence-1 / Benevolence-2：响应的善意程度
- Transparency-1 / Transparency-2 / Transparency-3：响应的透明度

## 关键发现（AMULET）

约 **75-78%** 的多轮对话偏好实例中，两个候选响应可以通过 Maxims 的满足度被区分开来，证明 Maxims 对 LLM Judge 的多轮偏好判断具有显著预测价值。

## 在 AMULET 中的应用

AMULET-MAXIM 提示词引导 LLM Judge：
1. 对每条 Maxims sub-maxim，评估哪个偏好响应满足得更好
2. 汇总 Maxims 评估结果，判断整体偏好

## 来源

- [[AMULET]]

---

*最后更新：2026-04-20*
