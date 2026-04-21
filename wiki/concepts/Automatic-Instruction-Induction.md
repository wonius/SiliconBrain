---
title: Automatic-Instruction-Induction / 自动指令归纳
description: CESAR 提出的程序化复合指令自动归纳方法，将对话任务模块化为 Input/Constraint/Output 三部分，自动组合原子任务生成复合指令
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/CESAR.txt]]'
links:
- '[[Instruction-Tuning]]'
- '[[Compositional-Tasks]]'
- '[[CESAR]]'
- '[[InstructDial++]]'
tags:
- 概念
- 指令微调
- 自动归纳
- 复合任务
---

# Automatic-Instruction-Induction / 自动指令归纳

## 定义 / Definition

自动指令归纳（Automatic Instruction Induction）是 CESAR 提出的程序化复合指令生成方法，通过将对话任务模块化为 Input/Constraint/Output 三部分，自动组合原子任务生成复合指令，无需人工介入。

## 核心机制 / Core Mechanism

### 模块化任务表示

CESAR 将对话任务统一为三部分结构：
- **Input（输入）**：对话上下文或用户输入
- **Constraint（约束）**：语义、风格、行为、格式等约束条件
- **Output（输出）**：期望的对话响应

### 自动组合策略

1. **识别可组合任务**：自动判定哪些原子任务可以组合
2. **生成复合任务**：组合具有相同 Input 但不同 Constraint 的原子任务
3. **生成 2D/3D 复合任务**：扩展到高维约束组合

### 无需人工介入

关键创新是程序化组合，无需人工定义组合规则：
- 自动判定哪些组合是语义有效的
- 自动生成高覆盖的复合样本

## 与人工设计方法对比 / Comparison with Manual Design

| 维度 | 人工设计 | 自动归纳 |
|------|---------|---------|
| 扩展性 | 受限于人力 | 可规模化 |
| 覆盖度 | 有限 | 高覆盖 |
| 质量控制 | 人工审核 | 自动验证 |
| 成本 | 高 | 低 |

## 关键成果 / Key Results

CESAR 通过自动指令归纳构建了 InstructDial++：
- 63 datasets
- 86 basic tasks
- 68 composite tasks
- 模型在复合任务上表现显著提升

## 相关实体 / Related Entities

- [[CESAR]] - 提出自动指令归纳的框架
- [[InstructDial++]] - 生成的扩展数据集

## 来源依据 / Sources

- [[raw/papers/extracted/CESAR.txt]] - 论文全文，PyMuPDF 提取

---

*最后更新 / Last Updated：2026-04-21*