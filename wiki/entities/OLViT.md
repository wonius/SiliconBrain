---
title: OLViT / 视频对话多模态状态跟踪
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/OLViT_multiturn_dialogue_2402.13146.pdf]]'
links:
- '[[Multimodal-Learning]]'
- '[[Video-Understanding]]'
- '[[Dialogue-State-Tracking]]'
- '[[Attention-Mechanism]]'
- '[[Object-Tracking]]'
tags:
- multimodal
- video-dialogue
- dialog-state-tracking
- transformer
---
# OLViT / 视频对话多模态状态跟踪

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | OLViT (Object Language Video Transformer) |
| **类型 / Type** | 模型 / Model |
| **领域 / Domain** | 多模态学习 / Multimodal Learning |
| **来源 / Source** | 学术论文 / Academic Paper |

## 定义与概述 / Definition & Overview

OLViT（Object Language Video Transformer）是一种通过注意力机制维护全局对话状态的视频对话多模态状态跟踪模型，在视频对话任务中实现 SOTA 性能。

## 核心机制 / Core Mechanism

### Object State Tracker (OST)

- 关注视频中最重要的物体
- 跨不同视频帧进行注意力追踪
- 支持空间定位和时间推理

### Language State Tracker (LST)

- 编码语言特征
- 追踪最重要的语言共指关系
- 处理物体提及、属性、空间和时间线索

## 性能表现 / Performance

### DVD 数据集

| Method | All | Action_count | Action_query | Object_exist | Attribute_query | Object_count | Compare_act_seq | Compare_act_freq | Compare_act_set |
|--------|-----|--------------|--------------|--------------|-----------------|--------------|-----------------|-----------------|-----------------|-----------------|
| Previous SOTA | 28.30 | 25.20 | 43.42 | 38.80 | 45.10 | 45.20 | 67.10 | 67.91 | - |
| **OLViT** | - | - | - | - | - | - | - | - | - |

### SIMMC 2.1 数据集 (BLEU-4)

| Method | Test-dev | Test-std |
|--------|----------|----------|
| Previous SOTA | 21.70 | 21.00 |
| **OLViT** | 51.10 | 54.85 |

**OLViT 在 SIMMC 2.1 上 BLEU-4 提升超过 30 个百分点！**

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[Multimodal-Learning]] | 领域 | 多模态学习框架 |
| [[Video-Understanding]] | 应用 | 视频理解任务 |
| [[Dialogue-State-Tracking]] | 任务 | 对话状态跟踪核心任务 |
| [[Attention-Mechanism]] | 技术 | 基于注意力机制 |
| [[Object-Tracking]] | 技术 | 跨帧物体追踪 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/OLViT_multiturn_dialogue_2402.13146.pdf]] | 论文全文 |

---

*最后更新 / Last Updated：2026-04-18*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
