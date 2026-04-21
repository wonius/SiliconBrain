---
title: Instruction-Tuning / 指令微调
type: concept
created: 2026-04-17
updated: 2026-04-17
sources:
- '[[raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]]'
- '[[raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]]'
links:
- '[[entities/CESAR]]'
- '[[entities/CorefInst]]'
- '[[Compositional-Tasks]]'
- '[[Coreference-Resolution]]'
- '[[cesar-vs-corefinst-instruction]]'
tags:
- concept
- llm
- training
- instruction
---
# Instruction-Tuning / 指令微调

## 定义
通过把任务描述显式写成指令并在多任务样本上训练，让模型学会遵循任务约束和输出格式。

## 核心原理
- 指令把“任务意图”与“输入内容”分离，提升跨任务迁移。  
- 在复杂场景中，关键不只是样本量，而是约束组合覆盖度。  
- 指令质量直接影响泛化上限。

## 在 Batch 1 中的体现
- [[CESAR]]：通过自动组合指令生成复合任务，提升多约束对话能力。  
- [[CorefInst]]：把多语言共指消解转成指令化任务，减少专用架构依赖。

## 关键要点
- 适用于需要统一任务接口的场景。  
- 对高维约束任务（复合行为、结构化输出）效果更明显。  
- 需配合数据质量控制，否则会放大标注噪声。

## 相关页面
- [[Compositional-Tasks]]
- [[Coreference-Resolution]]
- [[cesar-vs-corefinst-instruction]]
