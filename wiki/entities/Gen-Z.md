---
title: Gen Z / LLM推理性能分析工具
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]'
links:
- '[[LLM-Inference]]'
- '[[AI-Platform-Design]]'
- '[[Distributed-Systems]]'
- '[[Prefill-Decode]]'
tags:
- llm-inference
- performance-analysis
- ai-platform
---
# Gen Z / LLM推理性能分析工具

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | Gen Z |
| **类型 / Type** | 工具 / Tool |
| **领域 / Domain** | LLM 推理 / LLM Inference |
| **来源 / Source** | 学术研究 / Academic Research |

## 定义与概述 / Definition & Overview

Gen Z 是一个用于分析 LLM 模型架构、服务优化与 AI 平台设计之间关系的性能分析工具，帮助计算机架构师在满足服务级别目标（SLO）的前提下优化分布式 LLM 推理系统。

## 核心功能 / Core Functionality

### 跨栈分析能力

Gen Z 工具可准确估算给定场景的 LLM 推理性能指标，平均误差仅 5.82%。

### Prefill-Decode 分离分析

LLM 推理分为 prefill 和 decode 两个阶段，这两个阶段具有截然不同的计算特性和性能瓶颈：
- **Prefill 阶段**：处理输入 prompt 并行计算
- **Decode 阶段**：逐 token 生成需要不同的硬件资源配比

### SLO 感知优化

不同的应用场景对 prefill tokens 和 decode tokens 的延迟临界性要求不同：
- 交互式应用对首 token 延迟敏感
- 离线批处理更关注整体吞吐量

## 性能指标 / Performance Metrics

| 指标 | 数值 |
|------|------|
| 平均误差 | 5.82% |
| 跨栈分析 | 支持计算、内存、网络带宽需求识别 |

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[LLM-Inference]] | 领域 | LLM 推理核心概念 |
| [[AI-Platform-Design]] | 应用 | AI 平台设计考量 |
| [[Distributed-Systems]] | 技术 | 分布式系统工程实践 |
| [[Prefill-Decode]] | 技术 | LLM 推理的两阶段架构 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]] | 论文全文 |

---

*最后更新 / Last Updated：2026-04-18*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
