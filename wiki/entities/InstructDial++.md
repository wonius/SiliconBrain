---
title: InstructDial++
type: entity
created: 2026-04-17
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/CESAR.txt]]'
links:
- '[[CESAR]]'
- '[[Instruction-Tuning]]'
- '[[Compositional-Tasks]]'
- '[[Multi-Turn-Dialogue]]'
tags:
- entity
- dataset
- dialog
- instruction-tuning
---

# InstructDial++ / 扩展对话指令数据集

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | InstructDial++ |
| **类型 / Type** | 数据集 / Dataset |
| **领域 / Domain** | 多轮对话 / Multi-turn Dialogue |
| **构建者 / Builder** | CESAR 框架 |

## 定义与概述 / Definition & Overview

InstructDial++ 是 CESAR 通过自动组合指令构建的扩展对话基准数据集，包含 63 个数据集、86 个原子任务和 68 个复合任务，专门用于训练和评估模型的多约束指令遵循能力。

## 数据集规模 / Dataset Scale

| 指标 | 数值 |
|------|------|
| 数据集数量 | 63 |
| 原子任务 | 86 |
| 复合任务 | 68 |
| 数据点 | 450k |

## 核心价值 / Core Value

### 复合任务覆盖度

InstructDial++ 的关键价值在于复合任务覆盖度：
- 在 86 个原子任务基础上生成 68 个复合任务
- 覆盖多约束场景（语义 + 风格 + 行为 + 格式）
- 显著提升模型在复杂约束下的稳定性

### 训练效果

在 InstructDial++ 上训练的模型能够：
- 遵循包含多个约束的组合提示
- 同时满足多个目标（如关键词控制 + 对话行为控制）
- 泛化到未见过的复合约束组合

## 与 InstructDial 的区别 / vs InstructDial

| 维度 | InstructDial | InstructDial++ |
|------|-------------|---------------|
| 规模 | 原始规模 | 扩展规模 |
| 复合任务 | 较少 | 68 个复合任务 |
| 覆盖度 | 有限 | 高覆盖 |
| 构建方式 | 手动 | CESAR 自动生成 |

## 相关实体 / Related Entities

| 关联实体 | 关系 | 说明 |
|---------|------|------|
| [[CESAR]] | 构建者 | 通过自动指令归纳构建 InstructDial++ |
| [[InstructDial]] | 前身 | InstructDial++ 的前身 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/extracted/CESAR.txt]] | 论文全文，PyMuPDF 提取 |

---

*最后更新 / Last Updated：2026-04-21*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
