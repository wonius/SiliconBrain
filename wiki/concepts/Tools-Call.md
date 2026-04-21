---
title: Tools Call
description: 模型以结构化方式请求外部工具执行（function calling/MCP/execute），并把结果回写到上下文
type: concept
created: 2026-04-20
updated: 2026-04-20
sources:
  - "[[raw/articles/详尽地带你从零开始设计实现一个AI Agent框架.md]]"
  - "[[raw/articles/从 OpenClaw 看 Agent 架构设计.md]]"
links:
  - "[[Tool-Use]]"
  - "[[MCP]]"
  - "[[Agent-Loop]]"
  - "[[LLM-Call]]"
  - "[[验证机制]]"
tags:
  - 概念
  - Tool-Use
  - Agent框架
---
# Tools Call

## 定义
Tools Call 指 Agent 在一次 [[Agent-Loop]] 迭代中，由模型输出一个**可解析的工具调用请求**（通常带 name + arguments），宿主执行工具并把结果以 tool message 的形式回写到上下文，从而进入下一轮推理。

它是“推理（LLM Call）”与“行动（工具执行）”之间的结构化桥梁。

## 典型流水线
1) **工具描述/Schema 注入**：通过 tools 字段或 prompt 文本描述，把可用工具与参数结构告诉模型。
2) **模型路由**：模型选择工具并产出结构化调用（tool_calls）。
3) **宿主执行**：解析参数 -> 调用实现（shell/file/python/MCP）。
4) **结果回写**：把 stdout/stderr/结构化响应写入 messages，供下一轮推理。

## 工程上的核心取舍
- **结构化 tools 字段**：调用更可靠，但 tools 列表变化会破坏缓存前缀。
- **prompt 内工具描述**：更利于渐进式加载与缓存，但可靠性更多依赖模型理解与解析实现。
- **execute（控制台）vs MCP**：本地能力用控制台几乎零学习成本；远程复杂服务更适合 MCP（鉴权、协议、状态）。

## 安全护栏（必须显式设计）
Tools Call 的危险点在于：它把模型的“意图”变成真实的副作用。
常见护栏：
- **allowlist**：仅允许特定命令/目录/网络域名。
- **sandbox**：隔离文件系统、网络与凭据（容器/VM/最小权限）。
- **超时与输出截断**：避免挂死与上下文爆炸。
- **写操作确认**：涉及 file_write / destructive command 时需要二次确认或审批模式。
- **验证闭环**：用 [[验证机制]]（lint/test/verify）约束“做对了没有”，而不是只看模型回复。

## 相关页面
- [[Tool-Use]]：更泛化的“工具使用”概念。
- [[MCP]]：远程工具的协议层。
- [[LLM-Call]]：工具选择发生在模型调用内部。
