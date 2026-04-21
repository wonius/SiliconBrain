---
title: CODENAV
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolCaller_tool_usage_2406.12276.pdf]]'
links:
- '[[Tool-Use]]'
- '[[Code-Use]]'
- '[[Tool-Retrieval]]'
- '[[ToolEval]]'
- '[[entities/ToolCaller]]'
tags:
- entity
- framework
- code-use
- agent
---
# CODENAV

## 定义与概述
CODENAV (Code Navigation) 是 ToolCaller 论文提出的单 Agent、多环境交互框架，用于将 LLM Agent 与真实代码库连接，使其能够直接检索和调用代码片段来解决用户查询。

## 核心思想
- **Code-Use 范式**：从 Tool-Use 演进到直接使用代码库
- **无需工具注册**：突破传统 Tool-Use 的注册限制
- **多环境支持**：文件检索、代码执行、终端命令等

## 关键细节
- 在 M&M's、ToolEval、API-BANK 三个基准上接近 Tool-Use 上限
- 源码访问比函数签名/docstring 提供更丰富信息
- 支持执行错误恢复和迭代搜索

## 架构组成
1. **单一 LLM Agent**：协调检索和执行
2. **状态化检索**：从代码库获取相关片段
3. **多执行环境**：文件系统、代码执行、终端等

## 相关页面
- [[ToolCaller]]
- [[Code-Use]]
- [[Tool-Use]]
- [[ToolEval]]
