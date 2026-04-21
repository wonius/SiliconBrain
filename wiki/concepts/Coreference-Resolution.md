---
title: Coreference-Resolution / 共指消解
type: concept
created: 2026-04-17
updated: 2026-04-17
sources:
- '[[raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]]'
links:
- '[[entities/CorefInst]]'
- '[[Zero-Mention]]'
- '[[Instruction-Tuning]]'
- '[[cesar-vs-corefinst-instruction]]'
tags:
- concept
- nlp
- coreference
- multilingual
---
# Coreference-Resolution / 共指消解

## 定义
识别文本中指向同一实体的提及，并将其聚合到同一指代簇。

## 关键挑战
- 语言间语法差异导致提及边界与线索不同。  
- 零形提及（省略代词）使显式证据不足。  
- 传统任务专用架构迁移成本高。

## Batch 1 结论
- [[CorefInst]] 用指令化方式处理多语言 CR，在 CorefUD v1.2 上相对强基线有提升。  
- 与 decoder-only LLM 的结合说明 CR 任务有“接口层重构”空间。

## 相关页面
- [[Zero-Mention]]
- [[Instruction-Tuning]]
- [[CorefInst]]
