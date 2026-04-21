---
title: RLHF / 人类反馈强化学习
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/LLM-advocacy_anaphora_resolution_2412.14501.pdf]]'
links:
- '[[LLM-Agent-Planning]]'
- '[[Instruction-Tuning]]'
tags:
- reinforcement-learning
- llm
- alignment
---
# RLHF / 人类反馈强化学习

## 概述 / Overview

RLHF (Reinforcement Learning from Human Feedback) 是通过人类反馈信号训练 LLM 的方法，是实现 AI 对齐的关键技术之一。

## 核心机制 / Core Mechanism

### 训练流程

1. **监督微调 (SFT)**: 使用人类标注的对话数据进行微调
2. **奖励模型训练**: 训练一个奖励模型预测人类偏好
3. **强化学习优化**: 使用 PPO 算法优化策略

### 数学形式

```
L(θ) = −E[ln(σ(rθ(x,yw) − rθ(x,yl)))]
```

其中 $r_θ$ 是奖励模型，$y_w$ 和 $y_l$ 分别是人类偏好和不被偏好的回复。

## 与推理语义学的关联

LLM-Advocacy 论文指出 RLHF 体现了共识真理理论，通过交互和规范维度实现语言处理。

## 相关概念 / Related Concepts

- **[[Instruction-Tuning]]**: 指令微调
- **[[LLM-Agent-Planning]]**: LLM 代理规划

## 来源 / Sources

- [[raw/papers/LLM-advocacy_anaphora_resolution_2412.14501.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
