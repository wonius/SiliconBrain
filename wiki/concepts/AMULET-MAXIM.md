---
title: AMULET-MAXIM
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/AMULET.txt]
links:
  - [[AMULET]]
  - [[Grice Maxims]]
  - [[Multi-Turn Dialogue]]
tags: [概念, 多轮对话, LLM评估, 提示词设计]
---

# AMULET-MAXIM / Grice Maxims LLM Judge 提示词

## 定义

AMULET-MAXIM 是 AMULET 框架中基于 Grice Maxims（Grice 会话准则）的 LLM Judge 提示词设计，通过评估偏好响应对 12 条会话准则（6 条基本 + 6 条 AI 扩展）的满足程度，判断哪个响应更符合多轮对话中的合作原则。

## 核心公式

```
Rpref, EMaxim = M(E, AMULET-MAXIM)
```

其中 E 是完整的多轮对话实例，EMaxim 是 Maxims 评估结果，M 是 LLM Judge。

## 提示词设计原理

### 输入

- 完整的多轮对话实例（包含偏好响应 R1 和 R2）
- 12 条 sub-maxims 的定义和评估标准

### 分析步骤

1. 对每条 sub-maxim，评估 R1 和 R2 的满足程度
2. 汇总各 sub-maxim 的评估结果
3. 基于综合满足度判断哪个响应整体更优

## 评估的 12 条 Sub-Maxims

| 准则 | Sub-Maxim | 核心问题 |
|------|-----------|---------|
| Quality | Quality-1 | 响应是否真实/正确？ |
| Quantity | Quantity-1 | 响应是否有足够信息？ |
| Quantity | Quantity-2 | 响应是否包含不必要信息？ |
| Relevance | Relevance-1 / Relevance-2 | 响应是否与问题相关？ |
| Manner | Manner-1 / Manner-2 | 响应是否清晰、有条理？ |
| Benevolence | Benevolence-1 / Benevolence-2 | 响应是否体现善意？ |
| Transparency | Transparency-1 / Transparency-2 / Transparency-3 | 响应是否透明/诚实？ |

## 关键指标

AMULET-MAXIM 分析发现：
- ~75-78% 的偏好实例可通过 Maxims 满足度区分
- 与 AMULET-DA 结合使用时（Jury 配置），判断准确率进一步提升

## 与 AMULET-DA 的关系

两者互补：AMULET-DA 分析对话的交际结构（"说什么"），AMULET-MAXIM 评估响应的准则满足度（"说得如何"）。 Jury 配置下，两者可以与 vanilla LLM Judge 或 Reward Model 集成。

## 来源

- [[AMULET]]

---

*最后更新：2026-04-20*
