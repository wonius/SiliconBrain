---
title: InstructDial / InstructDial++
type: entity
created: 2026-04-16
updated: 2026-04-16
sources:
- '[[raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]]'
links:
- '[[Instruction-Tuning]]'
- '[[Multi-Turn-Dialogue]]'
- '[[Compositional-Tasks]]'
- '[[entities/CESAR]]'
tags:
- dialogue
- benchmark
- instruction_tuning
- dataset
---
# InstructDial / InstructDial++

## 基本信息

| 字段 | 内容 |
|------|------|
| 类型 | 数据集 + 基准 / Dataset + Benchmark |
| 领域 | 对话系统 / Dialogue Systems |
| 原始版本 | InstructDial (Gupta et al., 2022) |
| 增强版本 | InstructDial++ (CESAR 论文提出) |

## 规模

| 版本 | 对话数量 | 任务数量 | 数据点数 |
|------|---------|---------|---------|
| 原始版本 | 400M-3B | 48 | 250k |
| InstructDial++ | 63+ 数据集 | 86 原子任务 + 68 组合任务 | 450k |

## 核心特征

1. **统一格式**：所有对话任务转换为文本到文本格式
2. **指令驱动**：每个任务都配有自然语言指令
3. **多样性**：涵盖多种对话类型和任务

## 任务类型

| 任务类别 | 示例任务 |
|---------|---------|
| 意图分类 | intent_classification, intent_prediction |
| 情感分析 | emotion_classification, emotion_prediction |
| 响应生成 | response_generation, commonsense_grounded_generation |
| 知识生成 | knowledge_generation, knowledge_grounded_generation |
| 对话行为 | act_classification, act_prediction |

## 与 CESAR 的关系

CESAR 框架在 InstructDial 的基础上：
1. 扩展数据集：新增 15 个数据集和 42 个新任务
2. 任务统一：将所有任务映射到 CESAR 格式
3. 组合任务生成：自动生成组合任务，无需人工

## 相关页面

- [[CESAR]] - 详细介绍
- [[Instruction-Tuning]] - 指令微调技术
- [[Compositional-Tasks]] - 组合任务概念
