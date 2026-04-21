---
title: LLM Call
description: Agent 与大模型 API 的一次交互调用；其参数、缓存、成本与失败处理直接决定系统稳定性
type: concept
created: 2026-04-20
updated: 2026-04-20
sources:
  - "[[raw/articles/详尽地带你从零开始设计实现一个AI Agent框架.md]]"
  - "[[raw/articles/从 OpenClaw 看 Agent 架构设计.md]]"
links:
  - "[[Agent-Loop]]"
  - "[[上下文管理]]"
  - "[[Prompt]]"
  - "[[LLM-Inference]]"
  - "[[Tools-Call]]"
tags:
  - 概念
  - LLM
  - 工程实践
---
# LLM Call

## 定义
LLM Call 指 Agent 向模型 API 发起一次请求（chat/completions/messages 等），并拿到模型输出（文本、tool_calls、结构化对象）。

在 Agent 系统里，LLM Call 不只是“问答”，它决定了：
- 上下文如何被消费（token budget）
- 工具如何被选择（tool routing）
- 成本如何增长（cache hit/miss）
- 故障如何传播（超时/限流/重试）

## 关键工程变量
- **上下文组织**：messages 的分层、摘要、压缩、任务隔离。
- **缓存命中**：前缀稳定性（system/tools/messages 顺序）与 tools 列表变化带来的 cache miss。
- **可靠性**：超时、重试、幂等、断路器、降级模型。
- **可观测性**：记录 token、cache 命中、延迟、失败原因，用于定位性能与成本问题。

## 常见护栏
- **token 预算**：为 tool output 设置截断/摘要策略；在接近阈值时触发压缩。
- **失败重试策略**：限流/网络抖动时重试，但避免重复执行带副作用的工具调用。
- **模型回退**：在关键链路中保留可切换模型的能力（质量 vs 成本）。

## 相关页面
- [[Agent-Loop]]：LLM Call 是 loop 的每一轮“推理”步骤。
- [[Tools-Call]]：工具调用通常由模型在 LLM Call 输出中给出。
- [[上下文管理]]：上下文增长与压缩阈值直接影响 LLM Call 成本。
