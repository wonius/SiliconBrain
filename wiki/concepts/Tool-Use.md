---
title: Tool-Use / 工具使用
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolCaller_tool_usage_2406.12276.pdf]]'
- '[[raw/papers/ToolLearning_tool_usage_2401.07324.pdf]]'
- '[[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]'
- '[[raw/papers/API-Bank_tool_usage_2411.16313.pdf]]'
links:
- '[[Code-Use]]'
- '[[Tool-Retrieval]]'
- '[[Tool-Learning-Framework]]'
- '[[LLM-Agent-Planning]]'
- '[[CODENAV]]'
- '[[ToolEval]]'
- '[[entities/ToolCaller]]'
- '[[alpha-UMi]]'
- '[[CATP-LLM]]'
tags:
- concept
- tool-use
- llm-agent
- agent
---
# Tool-Use / 工具使用

## 定义
Tool-Use 是 LLM Agent 使用外部工具或函数来辅助完成任务的技术范式。LLM 通过识别任务需求，选择并调用适当的工具（API、函数、服务），获取执行结果后继续推理。

## 核心要素

### 1. 工具注册 (Tool Registration)
将工具（函数签名、文档字符串）注册到 LLM 可访问的空间。
- **描述性注册 (Descriptive)**：提供工具签名和 docstring
- **规定性注册 (Prescriptive)**：提供上下文示例
- **微调方法**：基于工具调用对进行训练

### 2. 工具选择 (Tool Selection)
从候选工具中选择最相关的一个或多个。
- 基于工具描述的相似度匹配
- 基于任务语义的理解
- 考虑执行成本和性能权衡

### 3. 工具执行 (Tool Execution)
调用工具并处理返回结果。
- 同步执行与异步执行
- 错误处理与重试
- 结果解析与整合

## Tool-Use vs Code-Use

| 维度 | Tool-Use | Code-Use |
|---|---|---|
| 工具来源 | 预定义工具集 | 任意代码库 |
| 信息粒度 | API 签名级 | 源码级 |
| 注册成本 | 高（需人工定义） | 低（自动发现） |
| 灵活性 | 受限 | 高 |

## 重要基准

| 基准 | 描述 |
|---|---|
| [[ToolEval]] | Tool Use 评测基准 |
| [[M&M]] | 视觉问答工具使用基准 |
| API-BANK | Tool Planning 评估数据集 |

## 关键挑战

1. **上下文窗口限制**：大量工具导致选择困难
   - 解决方案：[[Tool-Retrieval]] / [[ToolRAG]]

2. **执行成本**：工具调用产生时间和资源消耗
   - 解决方案：成本感知规划（如 [[CATP-LLM]]）

3. **工具质量**：注册工具的文档和签名质量参差不齐
   - 解决方案：标准化工具描述格式

## 相关页面
- [[Code-Use]]
- [[Tool-Retrieval]]
- [[ToolRAG]]
- [[LLM-Agent-Planning]]
- [[CODENAV]]
