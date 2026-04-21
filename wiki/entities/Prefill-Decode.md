---
title: Prefill-Decode / 预填充-解码
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]'
links:
- '[[LLM-Inference]]'
- '[[AI-Platform-Design]]'
tags:
- llm
- inference
- architecture
---
# Prefill-Decode / 预填充-解码

## 概述 / Overview

Prefill-Decode 是 LLM 推理的两个核心阶段划分，反映了 Transformer 架构在自回归生成中的独特计算模式。

## 两个阶段 / Two Phases

### Prefill 阶段

**功能**: 处理输入 prompt，计算初始隐藏状态

**特性**:
- 高度并行的矩阵运算
- 计算密集型
- 主要瓶颈在注意力机制
- 输入长度直接影响计算时间

### Decode 阶段

**功能**: 自回归逐 token 生成

**特性**:
- 内存带宽受限
- 串行 token 生成
- KV Cache 重要性高
- 生成长度影响总延迟

## 平台设计启示

由于两阶段特性截然不同，需要差异化的优化策略：

| 维度 | Prefill | Decode |
|------|---------|--------|
| 硬件 | 计算密集 | 内存密集 |
| 并行度 | 高 | 低 |
| 优化重点 | 吞吐量 | 延迟 |

## 相关概念 / Related Concepts

- **[[LLM-Inference]]**: LLM 推理
- **[[AI-Platform-Design]]**: AI 平台设计

## 来源 / Sources

- [[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
