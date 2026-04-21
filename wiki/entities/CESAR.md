---
title: CESAR
type: entity
created: 2026-04-17
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/CESAR.txt]]'
links:
- '[[Instruction-Tuning]]'
- '[[Compositional-Tasks]]'
- '[[InstructDial++]]'
- '[[Multi-Turn-Dialogue]]'
- '[[Automatic-Instruction-Induction]]'
tags:
- entity
- framework
- dialog
- instruction-tuning
---

# CESAR / 自动组合指令归纳

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | CESAR (unclear acronym origin) |
| **类型 / Type** | 框架 / Framework |
| **领域 / Domain** | 多轮对话 / Multi-turn Dialogue |
| **来源 / Source** | NUS, Amazon Alexa AI |

## 定义与概述 / Definition & Overview

CESAR 是用于多轮对话任务的组合指令自动归纳框架，通过将对话任务模块化为 Input/Constraint/Output 三部分，自动组合原子任务生成复合指令，无需人工介入。

## 核心创新 / Core Innovation

### 模块化任务表示 / Modular Task Representation

将对话任务统一为三部分结构：
- **Input（输入）**：对话上下文或用户输入
- **Constraint（约束）**：语义、风格、行为、格式等约束条件
- **Output（输出）**：期望的对话响应

### 自动组合机制 / Automatic Composition

- 组合具有相同 Input 但不同 Constraint 的原子任务
- 生成 2D/3D 复合任务
- 无需人工定义组合规则

## 关键成果 / Key Outputs

### InstructDial++ 数据集

| 指标 | 数值 |
|------|------|
| 数据集数量 | 63 |
| 原子任务 | 86 |
| 复合任务 | 68 |
| 数据点 | 450k |

## 性能表现 / Performance

- 模型在 InstructDial++ 上训练后能够遵循组合提示（如多风格约束提示）
- 显著提升开源模型在多约束场景下的稳定性

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[Instruction-Tuning]] | 上位 | CESAR 是指令微调的数据生成方法 |
| [[Compositional-Tasks]] | 技术 | CESAR 的模块化组合机制 |
| [[Multi-Turn-Dialogue]] | 领域 | CESAR 的应用场景 |
| [[Automatic-Instruction-Induction]] | 技术 | CESAR 提出的方法论 |

### 相关实体 / Related Entities

| 关联实体 | 关系 | 说明 |
|---------|------|------|
| [[InstructDial++]] | 输出 | CESAR 构建的扩展数据集 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/extracted/CESAR.txt]] | 论文全文，PyMuPDF 提取 |

---

*最后更新 / Last Updated：2026-04-21*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
