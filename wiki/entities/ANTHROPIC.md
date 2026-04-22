---
title: ANTHROPIC
type: entity
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/AMULET.txt]
links:
  - [[AMULET]]
  - [[Multi-Turn Dialogue]]
tags: [实体, 评估数据集, 偏好数据]
---

# ANTHROPIC / Anthropic HH Dataset

## 基本信息

| 字段 | 内容 |
|------|------|
| 全称 | Anthropic Helpful vs Harmless (HH) Preference Dataset |
| 版本 | HH-Train, HH-Test |
| 来源 | Anthropic |
| 用于实验的子集 | "helpful" 子集，≥4 人类轮次 |

## 在 AMULET 中的角色

[[AMULET]] 在 ANTHROPIC HH 数据集上验证了：
- 多轮对话的意图迁移频率（60-70% 相邻轮次 DA 变化）
- Dialog Acts 和 Maxims 对偏好判断的预测能力
- AMULET-LM-JURY 在 HH-Train/HH-Test 上的准确率提升

## 数据集特征

- 真实人类-助手对话
- 已有偏好标签（chosen/rejected，无 tie）
- AMULET 选择了 ≥4 人类轮次的子集（排除太短的对话）

## 来源

- [[AMULET]]

---

*最后更新：2026-04-20*
