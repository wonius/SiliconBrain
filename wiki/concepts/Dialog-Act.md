---
title: Dialog Act
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/AMULET.txt]
links:
  - [[AMULET]]
  - [[Grice Maxims]]
  - [[Multi-Turn Dialogue]]
tags: [概念, 多轮对话, 语言学, LLM评估]
---

# Dialog Act / 对话行为

## 定义

Dialog Act（对话行为）是一种语言学理论，用于描述对话中每个轮次的交际结构和功能。AMULET 框架将 Dialog Act 理论引入 LLM Judge 评估，通过分析多轮对话中的交际结构来提升偏好判断准确率。

## 理论框架（ISO 标准注释方案）

Dialog Act 由两个维度组成：

### 交际维度（Dimension）

描述对话轮次的语义/信息内容类别：

| 维度 | 说明 |
|------|------|
| Task | 任务相关的操作（请求、提问、回答等） |
| Social Obligations Management | 社交互动（问候、感谢等） |
| Allo-Feedback | 对对方的反馈（正面/负面） |
| Time Management | 时间管理相关操作 |
| Information Seek Management | 信息寻求 |

### 交际功能（Function）

描述对话轮次的语言表达方式：

| 功能 | 说明 | 示例 |
|------|------|------|
| Request | 请求操作 | "Can you help me...?" |
| Set Question | 提出问题 | "What is X?" |
| Answer | 回答问题 | "X is Y." |
| Inform | 提供信息 | "The meeting is at 3pm." |
| Positive Feedback | 正面反馈 | "Great, thanks!" |
| Negative Feedback | 负面反馈 | "That's not what I wanted." |
| Thanking | 表达感谢 | "Thank you!" |
| Greeting | 问候 | "Hi there!" |
| Stalling | 拖延 | "Let me think..." |

## 关键发现（AMULET）

| 发现 | 数据 | 意义 |
|------|-----|------|
| 60-70% 的相邻轮次 DA 不同 | ANTHROPIC, WILDFEEDBACK, NECTAR | 人类意图频繁切换，多轮对话本质复杂 |
| 75-78% 的偏好实例可通过 DA 区分 | 四个数据集 | DA 对偏好判断有显著预测力 |
| 一个轮次可有多个 DA | 全文分析 | 真实对话具有多功能性 |

## 在 AMULET 中的应用

AMULET-DA 提示词引导 LLM Judge：
1. 分析对话中每个轮次的 Dimension + Function
2. 基于 DA 序列判断哪个偏好响应更合适

## 来源

- [[AMULET]]

---

*最后更新：2026-04-20*
