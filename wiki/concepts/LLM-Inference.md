---
title: LLM-Inference / LLM推理
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]'
links:
- '[[AI-Platform-Design]]'
- '[[Distributed-Systems]]'
tags:
- llm
- inference
- performance
- distributed-systems
---
# LLM-Inference / LLM推理

## 概述 / Overview

LLM 推理指在大规模语言模型中进行文本生成的过程。与传统 ML 推理不同，LLM 推理具有独特的计算特性和优化需求。

## Prefill-Decode 架构

LLM 推理分为两个阶段：

### Prefill 阶段

- 处理输入 prompt
- 高度并行的矩阵运算
- 主要计算瓶颈在注意力机制

### Decode 阶段

- 逐 token 自回归生成
- 内存带宽受限
- 需要不同的硬件资源配置

## 性能优化考量 / Performance Considerations

### 延迟 vs 吞吐量

- 交互式应用：首 token 延迟敏感
- 离线批处理：整体吞吐量更重要

### 跨栈分析

需要综合考虑：
- 模型架构（注意力维度、FFN 配置）
- 服务优化（批处理、投机解码）
- 硬件平台（GPU、内存带宽）

## 相关概念 / Related Concepts

- **[[AI-Platform-Design]]**: AI 平台设计
- **[[Distributed-Systems]]**: 分布式系统
- **[[Prefill-Decode]]**: 推理两阶段架构

## 来源 / Sources

- [[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
