---
title: Distributed-Systems / 分布式系统
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]'
links:
- '[[LLM-Inference]]'
- '[[AI-Platform-Design]]'
tags:
- distributed-systems
- systems
- scaling
---
# Distributed-Systems / 分布式系统

## 概述 / Overview

分布式系统是由多个独立计算节点组成，通过网络通信协调完成共同任务的系统。在 LLM 推理场景中，主要解决单卡无法承载的大模型服务问题。

## LLM 分布式推理 / Distributed LLM Inference

### 张量并行 (Tensor Parallelism)

- 将模型层划分到不同 GPU
- 需要高速互联 (NVLink)
- 适合超大规模模型

### 流水线并行 (Pipeline Parallelism)

- 将模型层分组到不同设备
- 通信量较小
- 存在气泡 (bubble) 问题

### 数据并行 (Data Parallelism)

- 多个副本处理不同数据
- 最简单的扩展方式
- 适合小规模部署

## 与 LLM 推理的关联

分布式系统技术是实现高效 LLM 推理的平台基础，特别是在 prefill-decode 两阶段具有不同计算特性的场景下。

## 相关概念 / Related Concepts

- **[[LLM-Inference]]**: LLM 推理
- **[[AI-Platform-Design]]**: AI 平台设计

## 来源 / Sources

- [[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
