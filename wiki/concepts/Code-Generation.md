---
title: Code-Generation / 代码生成
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]'
links:
- '[[Tool-Use]]'
- '[[LLM-Agent-Planning]]'
tags:
- code-generation
- llm
- synthesis
---
# Code-Generation / 代码生成

## 概述 / Overview

Code-Generation 是 LLM 的核心能力之一，指根据自然语言描述或规范自动生成代码的过程。在 AI-Agent 系统中，代码生成常用于：

- 动态生成工具/函数
- 自动化脚本生成
- 安全补丁生成

## 代码生成能力评估 / Evaluation

常用基准包括：

| 基准 | 描述 | 代表模型表现 |
|------|------|-------------|
| GSM8K | 小学数学应用题 | GPT-4: 90%+ |
| MATH | 高中数学竞赛题 | GPT-4: 55%+ |
| HumanEval | Python 代码补全 | GPT-4: 90%+ |

## 相关概念 / Related Concepts

- **[[Tool-Use]]**: 工具使用
- **[[Code-Use]]**: 代码使用
- **[[LLM-Agent-Planning]]**: LLM 代理规划

## 来源 / Sources

- [[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
