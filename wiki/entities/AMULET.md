---
title: AMULET
type: entity
created: 2026-04-18
updated: 2026-04-20
sources: [raw/papers/extracted/AMULET.txt]
links: [[AMULET-DA]], [[AMULET-MAXIM]], [[Dialog Act]], [[Grice Maxims], [[Multi-Turn Dialogue], [[ANTHROPIC]]
tags: [实体, 框架, LLM评估, 多轮对话]
---

# AMULET / Analyze MULti-Turn

## 定义与概述

AMULET 是南加州大学提出的多轮对话 LLM Judge 框架，利用对话行为（Dialog Acts）和 Grice 会话准则（Maxims）等语言学概念，提升 LLM Judge 在复杂多轮对话偏好数据上的判断准确性。

## 核心设计

### AMULET-DA

基于 Dialog Acts 的 Judge 提示词，分析对话中每个轮次的交际维度和功能

### AMULET-MAXIM

基于 Grice Maxims 的 Judge 提示词，评估偏好响应对 12 条会话准则的满足程度

### Jury 配置

- **AMULET-LM-JURY**：与 vanilla LLM Judge 集成
- **AMULET-RM-JURY**：与 SOTA Reward Model 集成

## 关键发现

| 发现 | 值 |
|------|-----|
| 人类意图迁移率 | 60-70%（相邻轮次 DA 变化） |
| 可通过 DA/Maxims 区分的偏好实例 | ~75-78% |

## 来源机构

University of Southern California (USC)

## 相关页面

- [[AMULET-DA]]
- [[AMULET-MAXIM]]
- [[Dialog Act]]
- [[Grice Maxims]]
- [[Multi-Turn Dialogue]]

---

*最后更新：2026-04-20*
