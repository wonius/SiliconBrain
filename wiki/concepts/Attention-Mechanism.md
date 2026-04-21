---
title: Attention-Mechanism / 注意力机制
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/OLViT_multiturn_dialogue_2402.13146.pdf]]'
links:
- '[[LLM-Inference]]'
- '[[Multimodal-Learning]]'
- '[[Object-Tracking]]'
tags:
- attention
- transformer
- deep-learning
---
# Attention-Mechanism / 注意力机制

> **Note**: This is a stub page for Attention-Mechanism concept.

## 一句话总结 / One-Sentence Summary

注意力机制是让模型动态关注输入序列中不同部分的技术，是 Transformer 架构的核心。

## 核心概念 / Core Concepts

### 什么是注意力机制

注意力机制 (Attention Mechanism) 使模型能够：
- 动态分配权重到不同输入位置
- 建立长距离依赖关系
- 自适应选择相关信息

### Multi-Head Attention

```
MultiHead(Q,K,V) = ⊕_i Attn(QWiQ,KWiK,VWiV)
Attn(Q,K,V) = softmax(QKT/√dk)V
```

- 多头在子空间中分离信息保留
- 层次化分布式表示

## 相关概念 / Related Concepts

- [[LLM-Inference]] - LLM 推理中的注意力
- [[Multimodal-Learning]] - 多模态注意力
- [[Object-Tracking]] - 追踪中的注意力应用

## 来源依据 / Sources

- [[raw/papers/OLViT_multiturn_dialogue_2402.13146.pdf]]
---

*最后更新 / Last Updated：2026-04-18*
