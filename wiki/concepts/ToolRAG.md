---
title: ToolRAG / 工具检索增强生成
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolRAG_tool_usage_2510.11536.pdf]]'
links:
- '[[Tool-Use]]'
- '[[Tool-Retrieval]]'
- '[[Code-Use]]'
- '[[LLM-Agent-Planning]]'
tags:
- tool-use
- retrieval
- rag
- llm-agent
---
# ToolRAG / 工具检索增强生成

## 概述 / Overview

ToolRAG 是一种将检索增强生成（RAG）范式应用于工具发现的框架。与传统 Tool-Use 需要预先注册工具不同，ToolRAG 通过检索机制动态发现和选择合适的工具，帮助 LLM Agent 在开放环境中更灵活地获取工具能力。

## 核心思想 / Core Ideas

### 工具检索范式

- 将工具视为可检索的知识条目
- 根据用户查询动态检索相关工具
- 无需预先注册或人工维护工具清单

### 与 Code-Use 的对比

| 维度 / Dimension | ToolRAG | Code-Use |
|-----------------|---------|----------|
| 检索对象 | 工具描述/签名 | 源代码片段 |
| 信息密度 | 中等 | 高 |
| 维护成本 | 低 | 中 |
| 上下文依赖 | 查询相关 | 代码库相关 |

## 相关概念 / Related Concepts

- **[[Tool-Use]]**: 传统注册工具范式
- **[[Code-Use]]**: 直接使用代码片段的范式
- **[[Tool-Retrieval]]**: 工具检索技术
- **[[LLM-Agent-Planning]]**: LLM 代理规划

## 来源 / Sources

- [[raw/papers/ToolRAG_tool_usage_2510.11536.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
