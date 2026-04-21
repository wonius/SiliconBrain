---
title: Knowledge-Distillation / 知识蒸馏
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/WebGpt_tool_usage_2405.07551.pdf]]'
links:
- '[[Instruction-Tuning]]'
- '[[Mathematical-Reasoning]]'
- '[[Tool-Use]]'
tags:
- knowledge-distillation
- model-compression
- training
---
# Knowledge-Distillation / 知识蒸馏

> **Note**: This is a stub page for Knowledge-Distillation concept.

## 一句话总结 / One-Sentence Summary

知识蒸馏是将大模型能力迁移到小模型的技术，通过训练学生模型模仿教师模型的输出分布。

## 核心概念 / Core Concepts

### 什么是知识蒸馏

知识蒸馏 (Knowledge Distillation) 指：
- 教师模型生成软标签
- 学生模型学习教师输出
- 保留大模型能力的同时压缩规模

### MuMath-Code 的两阶段策略

```
Stage 1: CoT Reasoning
Pretrained Llama-2 → MuMath (Intermediate)

Stage 2: Code Generation
MuMath → MuMath-Code (Final)
```

两阶段渐进式知识迁移，先建立自然语言推理能力，再赋予代码生成能力。

## 相关概念 / Related Concepts

- [[Instruction-Tuning]] - 训练方法影响蒸馏效果
- [[Mathematical-Reasoning]] - 数学推理是蒸馏目标
- [[Tool-Use]] - 工具能力也是蒸馏内容

## 来源依据 / Sources

- [[raw/papers/WebGpt_tool_usage_2405.07551.pdf]]
---

*最后更新 / Last Updated：2026-04-18*
