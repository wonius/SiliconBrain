---
title: AMULET-DA
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/AMULET.txt]
links:
  - [[AMULET]]
  - [[Dialog Act]]
  - [[Multi-Turn Dialogue]]
tags: [概念, 多轮对话, LLM评估, 提示词设计]
---

# AMULET-DA / Dialog Acts LLM Judge 提示词

## 定义

AMULET-DA 是 AMULET 框架中基于 Dialog Acts（对话行为）的 LLM Judge 提示词设计，通过分析多轮对话中每个轮次的交际维度（Dimension）和交际功能（Function），判断偏好响应中哪个更符合对话的交际结构。

## 核心公式

```
Rpref, EDA = M(E, AMULET-DA)
```

其中 E 是完整的多轮对话实例，EDA 是 Dialog Act 标注结果，M 是 LLM Judge。

## 提示词设计原理

### 输入

- 完整的多轮对话实例（包含偏好响应 R1 和 R2）

### 分析步骤

1. 对对话中每个轮次，预测其 Dialog Act（Dimension + Function 的组合）
2. 识别对话的交际结构演变（意图如何在轮次间迁移）
3. 基于交际结构评估哪个偏好响应更匹配当前对话语境

### 关键维度

参考 ISO 标准注释方案（Bunt 2019）：
- **Task** 维度：Request、Question、Answer、Inform
- **Social** 维度：Greeting、Thanking
- **Allo-Feedback** 维度：Positive、Negative
- **Time Management** 维度：Stalling

## 与 AMULET-MAXIM 的关系

| 维度 | AMULET-DA | AMULET-MAXIM |
|------|-----------|--------------|
| 分析对象 | 对话的交际结构（每个轮次的 DA） | 偏好响应满足会话准则的程度 |
| 理论基础 | Dialog Acts（交际功能理论） | Grice Maxims（会话合作原则） |
| 关注点 | 对话的演进模式 | 响应的质量维度 |
| 两者互补 | 可以同时使用，进一步提升判断准确率 |

## 关键指标

AMULET-DA 分析发现：
- 60-70% 的人类轮次 DA 在相邻轮次间变化
- 75-78% 的偏好实例可通过 DA 区分
- 在所有四个数据集（ANTHROPIC HH/WILDFEEDBACK/NECTAR）上显著超越基线

## 来源

- [[AMULET]]

---

*最后更新：2026-04-20*
