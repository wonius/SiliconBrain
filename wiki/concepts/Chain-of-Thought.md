---
title: Chain-of-Thought / 思维链
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/WebGpt_tool_usage_2405.07551.pdf]]'
links:
- '[[Mathematical-Reasoning]]'
- '[[Tool-Use]]'
- '[[Code-Use]]'
- '[[Instruction-Tuning]]'
tags:
- chain-of-thought
- reasoning
- prompting
---
# Chain-of-Thought / 思维链

> **Note**: This is a stub page for Chain-of-Thought reasoning, referenced in MuMath-Code and related papers.

## 一句话总结 / One-Sentence Summary

思维链（CoT）是一种通过显式展示推理步骤来增强 LLM 推理能力的提示技术。

## 核心概念 / Core Concepts

### 什么是 Chain-of-Thought

Chain-of-Thought (CoT) 提示是一种让 LLM 在生成最终答案前显式输出推理步骤的技术。这些中间步骤帮助模型更好地组织思维，提高复杂推理任务的准确性。

### CoT 的关键要素

1. **显式推理步骤**：将推理过程分解为可追溯的步骤
2. **中间结果**：每个步骤产生可验证的中间结果
3. **逻辑连接**：步骤之间有明确的逻辑关系

## CoT 的变体 / Variants

### PoT (Program of Thoughts)

将思维过程以代码形式表达，结合程序执行的准确性：
- 前缀思维链：先用自然语言分析
- 代码生成：将分析转化为可执行代码
- 执行验证：运行代码验证结果

### CoT-PoT 交织

MuMath-Code 等框架采用交织模式：
- CoT 阶段：自然语言推理
- PoT 阶段：代码执行验证
- 交替进行：迭代优化推理结果

## 相关概念 / Related Concepts

- [[Mathematical-Reasoning]] - 数学推理是 CoT 的重要应用场景
- [[Tool-Use]] - 工具使用与 CoT 结合
- [[Code-Use]] - 代码执行增强 CoT
- [[Instruction-Tuning]] - 训练方法影响 CoT 效果

## 相关摘要 / Related Summaries

- [[mumath-code]] - CoT-PoT 交织在数学推理中的应用
- [[ToolCaller]] - 代码使用范式

## 来源依据 / Sources

- [[raw/papers/WebGpt_tool_usage_2405.07551.pdf]]
---

*最后更新 / Last Updated：2026-04-18*
