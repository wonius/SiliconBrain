---
title: Multi-Stage-Verification / 多阶段验证
description: 在框架的每个步骤之间提供反馈，确保引导代码生成 LLM 的指令质量的验证机制
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AutoML-Agent.txt]]'
links:
- '[[AutoML]]'
- '[[AutoML-Agent]]'
- '[[Multi-Agent]]'
tags:
- 概念
- 验证机制
- 代码生成
- 质量保证
---

# Multi-Stage-Verification / 多阶段验证

## 定义 / Definition

多阶段验证是 AutoML-Agent 提出的验证机制，在框架的每个步骤之间提供反馈，确保引导代码生成 LLM 的指令质量。

## 核心机制 / Core Mechanism

### 问题 / Problem

LLM 生成代码时存在幻觉和准确性问题：
- 可能生成语法正确但逻辑错误的代码
- 指令不明确导致错误执行
- 缺乏对生成结果的验证

### 解决方案 / Solution

多阶段验证在每个步骤之间插入验证点：
1. **步骤间反馈**：每个步骤完成后立即验证
2. **指令质量保证**：确保传递给下一步的指令准确
3. **早期错误检测**：在错误扩散前捕获问题

### 在 AutoML-Agent 中的应用

AutoML-Agent 使用多阶段验证确保代码生成质量：
- Prompt Agent 生成指令 → Data Agent 执行 → Model Agent 验证
- 每个 Agent 的输出都经过验证后才传递给下一个

## 与其他验证方案的区别 / Comparison

| 方案 | 触发方式 | 覆盖范围 |
|------|---------|---------|
| 后置测试 | 代码生成后 | 全量但延迟 |
| 实时监控 | 运行时 | 执行中 |
| **多阶段验证** | 每步之间 | 早期预防 |

## 相关实体 / Related Entities

- [[AutoML-Agent]] - 提出多阶段验证的框架

## 来源依据 / Sources

- [[raw/papers/extracted/AutoML-Agent.txt]] - 论文全文，PyMuPDF 提取

---

*最后更新 / Last Updated：2026-04-21*