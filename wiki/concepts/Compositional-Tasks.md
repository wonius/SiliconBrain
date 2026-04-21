---
title: Compositional-Tasks / 组合任务
type: concept
created: 2026-04-17
updated: 2026-04-17
sources:
- '[[raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]]'
links:
- '[[entities/CESAR]]'
- '[[InstructDial++]]'
- '[[Instruction-Tuning]]'
- '[[LLM-Agent-Planning]]'
- '[[cesar-vs-corefinst-instruction]]'
tags:
- concept
- composition
- multiturn-dialogue
---
# Compositional-Tasks / 组合任务

## 定义
将多个原子约束（语义、风格、行为、格式）同时施加到同一次任务执行中的任务形态。

## 核心机制
- 从原子任务集合出发，定义可组合规则。  
- 自动生成高维约束样本，覆盖更多真实交互需求。  
- 通过训练让模型学会“同时满足多目标”。

## 证据
- [[CESAR]] 在 InstructDial++ 中给出 63 datasets、86 basic tasks、68 composite tasks。

## 价值与边界
- 价值：显著提升复杂提示遵循。  
- 边界：组合空间过大时，数据分布管理和评估成本上升。

## 相关页面
- [[Instruction-Tuning]]
- [[CESAR]]
- [[InstructDial++]]
