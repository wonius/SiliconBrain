---
title: Self-Distillation / 自蒸馏
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ConvSearch-R1_conversational_search_2505.15776.pdf]]'
links:
- '[[Query-Reformulation]]'
- '[[Knowledge-Distillation]]'
- '[[Chain-of-Thought]]'
tags:
- self-distillation
- distillation
- training
---
# Self-Distillation / 自蒸馏

> **Note**: This is a stub page for Self-Distillation concept.

## 一句话总结 / One-Sentence Summary

自蒸馏是一种利用模型自身生成的高质量样本训练自己的知识迁移技术。

## 核心概念 / Core Concepts

### 什么是自蒸馏

自蒸馏 (Self-Distillation) 指：
- 使用大模型生成高质量训练数据
- 用生成数据训练同一模型的小版本或同一版本
- 无需外部教师模型

### ConvSearch-R1 的两阶段框架

**Stage 1: 自蒸馏高质量数据**
- 使用推理模型 (DS-R1-Distill-Qwen-7B) 生成高质量改写
- Few-shot 提示引导生成

**Stage 2: 训练改写器**
- 用 Stage 1 数据训练轻量级模型 (Llama3.2-3B)
- 实现高效推理

## 相关概念 / Related Concepts

- [[Query-Reformulation]] - 自蒸馏的目标任务
- [[Knowledge-Distillation]] - 通用蒸馏理论
- [[Chain-of-Thought]] - 推理增强生成

## 来源依据 / Sources

- [[raw/papers/ConvSearch-R1_conversational_search_2505.15776.pdf]]
---

*最后更新 / Last Updated：2026-04-18*
