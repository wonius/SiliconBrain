---
title: Zero-Mention / 零形提及
type: concept
created: 2026-04-17
updated: 2026-04-17
sources:
- '[[raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]]'
links:
- '[[Coreference-Resolution]]'
- '[[entities/CorefInst]]'
- '[[Instruction-Tuning]]'
- '[[cesar-vs-corefinst-instruction]]'
tags:
- concept
- coreference
- pro-drop
---
# Zero-Mention / 零形提及

## 定义
在句子中未显式出现但语义上存在的提及，常见于 pro-drop 语言。

## 重要性
- 在多语言共指任务里，零形提及决定了真实语义链是否完整。  
- 忽略该部分会系统性低估模型在部分语言上的理解能力。

## Batch 1 证据
[[CorefInst]] 把 overt/zero mentions 一并建模，并在 pro-drop 语言上展示优势。

## 相关页面
- [[Coreference-Resolution]]
- [[CorefInst]]
