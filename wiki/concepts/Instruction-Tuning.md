---
title: Instruction-Tuning / 指令微调
type: concept
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]
links: [[InstructDial], [Compositional-Tasks], [LLM], [Zero-Shot-Learning]]
tags: [instruction_tuning,fine_tuning,LLM,NLP]
---

# Instruction-Tuning / 指令微调

## 定义

指令微调是一种通过在多样化的任务描述上微调大语言模型，使其能够泛化到新的任务描述的训练方法。由 Wei 等人在 2021 年首次提出。

## 标准公式

给定一个任务 T 和一组指令 I，模型学习：

```
πθ(y|x, I) → P(y|x, I; θ)
```

- **x**：输入
- **I**：任务指令
- **y**：输出
- **θ**：模型参数

## 与传统微调的区别

| 方面 | 传统微调 | 指令微调 |
|------|---------|---------|
| 训练目标 | 单一任务 | 多任务泛化 |
| 输入格式 | 任务特定 | 统一指令格式 |
| 泛化能力 | 有限 | 强泛化 |

## 方法分类

### Zero-Shot Learning / 零样本学习

模型在未见过的任务上直接泛化，无需任何示例。

代表工作：FLAN (Wei et al., 2021)、OPT-IML (Chung et al., 2022)

### Few-Shot Learning / 少样本学习

在指令中包含少量示例。代表工作：GPT-3 Few-shot (Brown et al., 2020)

### Full Instruction Tuning / 全指令微调

在大量指令-响应对上全面微调。代表工作：InstructGPT、ChatGPT

## 关键论文

| 论文 | 方法 | 规模 |
|------|------|------|
| FLAN | 1,836 任务 | 10M-540B tokens |
| OPT-IML | 2,067 任务 | 18M tokens |
| InstructDial | 48 对话任务 | 250k 数据点 |
| InstructDial++ | 154 任务 | 450k 数据点 |

## 相关概念

- [[Compositional-Tasks]] - 组合任务
- [[Zero-Shot-Learning]] - 零样本学习
- [[InstructDial]] - 对话指令基准
- [[CESAR]] - 组合指令自动生成框架
