---
title: Tool-Learning-Framework / 工具学习框架
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolCaller_tool_usage_2406.12276.pdf]]'
links:
- '[[Tool-Use]]'
- '[[Tool-Retrieval]]'
- '[[Code-Use]]'
tags:
- tool-learning
- framework
- llm-agent
---
# Tool-Learning-Framework / 工具学习框架

## 概述 / Overview

工具学习框架是支持 LLM 学习和使用工具的系统架构，涵盖工具发现、工具理解、工具调用和工具反馈等环节。

## 核心组件 / Core Components

### 工具注册与管理

- 工具元数据存储
- 版本控制和更新
- 权限和沙箱管理

### 工具检索与匹配

- 根据用户意图检索相关工具
- 向量化相似度匹配
- 排序和选择

### 工具调用与执行

- 参数生成和验证
- 安全执行环境
- 结果解析和反馈

## 范式演进 / Paradigm Evolution

1. **Tool-Use**: 预先注册，提供签名和文档
2. **ToolRAG**: 检索增强工具发现
3. **Code-Use**: 直接使用代码片段

## 相关概念 / Related Concepts

- **[[Tool-Use]]**: 传统工具使用
- **[[Tool-Retrieval]]**: 工具检索
- **[[Code-Use]]**: 代码使用新范式

## 来源 / Sources

- [[raw/papers/ToolCaller_tool_usage_2406.12276.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
