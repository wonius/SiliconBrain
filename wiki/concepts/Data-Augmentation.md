---
title: Data-Augmentation / 数据增强
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/WebGpt_tool_usage_2405.07551.pdf]]'
links:
- '[[Instruction-Tuning]]'
- '[[Tool-Use]]'
- '[[Mathematical-Reasoning]]'
tags:
- data-augmentation
- training-data
- llm
---
# Data-Augmentation / 数据增强

> **Note**: This is a stub page for Data-Augmentation concept.

## 一句话总结 / One-Sentence Summary

数据增强是通过变换已有数据来扩充训练数据集的技术，提升模型泛化能力。

## 核心概念 / Core Concepts

### 什么是数据增强

数据增强 (Data Augmentation) 指对现有数据进行变换以生成更多训练样本：
- 保持语义不变
- 增加数据多样性
- 提升模型鲁棒性

### MuMath 的多视角增强

| 方法 | 描述 | 答案来源 |
|------|------|----------|
| Rephrasing | 保持语义重述 | 相同原答案 |
| Alteration | 改变条件/复杂度 | 无确定答案 |
| FOBAR | 改变答案反向推理 | 推导得出 |
| BF-Trans | 双向变换 | 变换得出 |

## 相关概念 / Related Concepts

- [[Instruction-Tuning]] - 训练方法影响增强效果
- [[Tool-Use]] - 工具使用辅助数据生成
- [[Mathematical-Reasoning]] - 数学推理的数据增强

## 来源依据 / Sources

- [[raw/papers/WebGpt_tool_usage_2405.07551.pdf]]
---

*最后更新 / Last Updated：2026-04-18*
