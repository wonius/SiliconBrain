---
title: Code-Use / 代码使用
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolCaller_tool_usage_2406.12276.pdf]]'
links:
- '[[Tool-Use]]'
- '[[CODENAV]]'
- '[[Tool-Retrieval]]'
- '[[Tool-Learning-Framework]]'
tags:
- concept
- tool-use
- code-use
- agent
---
# Code-Use / 代码使用

## 定义
Code-Use 是一种 LLM Agent 使用范式，允许 Agent 直接在真实代码库中发现、检索并调用代码片段来完成任务，无需预先注册或定义工具。

## 与 Tool-Use 的对比

| 维度 | Tool-Use | Code-Use |
|---|---|---|
| 工具来源 | 预注册的工具库 | 任意代码库 |
| 信息提供 | 函数签名 + docstring | 源码 + 文档 + 结构 |
| 注册成本 | 高（需人工定义） | 低（自动发现） |
| 可扩展性 | 受限于注册工具集 | 受限于代码库覆盖 |
| 执行粒度 | API 级别 | 代码片段级别 |

## 核心优势
1. **无需工具注册**：突破传统范式的核心瓶颈
2. **信息更丰富**：源码包含实现细节，远超 API 签名
3. **发现式使用**：Agent 可自主发现有用代码，而非依赖预设工具

## 核心挑战
1. **检索精度**：从大型代码库中准确定位相关片段
2. **执行安全**：代码执行需要沙盒隔离
3. **结果理解**：理解并正确使用检索到的代码

## 相关页面
- [[Tool-Use]]
- [[CODENAV]]
- [[Tool-Retrieval]]
