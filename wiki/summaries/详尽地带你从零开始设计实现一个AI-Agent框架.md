---
title: 详尽地带你从零开始设计实现一个AI Agent框架 - 摘要
type: summary
created: 2026-04-18
updated: 2026-04-20
sources:
- '[[raw/articles/详尽地带你从零开始设计实现一个AI Agent框架.md]]'
links:
- '[[ReAct]]'
- '[[Plan-and-Execute]]'
- '[[Reflection]]'
- '[[Agent-Loop]]'
- '[[上下文工程]]'
- '[[Tools-Call]]'
- '[[LLM-Call]]'
tags:
- 摘要
- Agent框架
- 工程实践
- 理论实践结合
---
# 详尽地带你从零开始设计实现一个AI Agent框架 摘要 / AI Agent Framework Implementation Summary

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | 详尽地带你从零开始设计实现一个AI Agent框架.md |
| **类型 / Type** | 文章 |
| **来源 / Origin** | 腾讯技术工程 |
| **作者 / Author** | yabohe |
| **发布日期 / Published Date** | 2026-04-13 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | [[raw/articles/详尽地带你从零开始设计实现一个AI Agent框架.md]] |

## 一句话总结 / One-Sentence Summary

从 ReAct / Plan-and-Execute / Reflection 三大 Agent 模式出发，解释一个可运行 Agent 框架的最小闭环：[[Agent-Loop]] 串联 [[LLM-Call]]（推理）、[[Tools-Call]]（行动）与 [[上下文工程]]（信息组织/压缩/安全护栏），并用约 279 行代码给出一套“能跑起来”的极简实现。

## 核心观点 / Core Arguments

### 观点一：Agent 三大理论模式

**ReAct 模式**（2022 年 Yao 等人提出）：推理（Reasoning）+ 执行（Acting）+ 观察（Observation）三步循环，CoT 提升推理能力，ReAct 补充外部世界交互反馈。

**Plan-and-Execute 模式**（2023 年 LangChain 提出）：先制定完整分步计划，再逐步执行，适合复杂长期任务，缺点是缺乏动态调整能力。

**Reflection 模式**：通过语言反馈强化 Agent（Reflexion 论文）、迭代反馈改进（Self-Refine 论文）、外部工具验证后自我修正（CRITIC 论文）。

### 观点二：Agent 框架三大部分（以及真正的“工程变量”）

| 部分 | 说明 | 为什么它是变量 |
| --- | --- | --- |
| [[LLM-Call]] | API 调用层（模型选择、参数、缓存、重试） | 单次调用的成本/延迟/缓存命中率，决定了系统上限与稳定性 |
| [[Tools-Call]] | 外部工具使用（Function Call / MCP / execute / 代码执行） | “能做什么”与“会不会做错”取决于工具清单、schema、权限与护栏 |
| [[上下文工程]] | 规则、文档、状态、记忆、压缩与任务隔离 | 这是智能差异最大的来源：信息是否在场，直接决定决策质量 |

文章在这里给了两个很关键的行业共识：
1) **文件系统是上下文的一部分**（例如 OpenClaw 用 SOUL.md/TOOLS.md/MEMORY.md 持久化关键知识）
2) **代码/可执行动作是通用的行动空间**（CodeAct 思路：让 Agent 通过写代码来完成复杂操作）

把这两点合起来看：真正决定“Agent 是否可用”的，往往不是模型，而是上下文与行动空间被工程化得有多好。

### 观点三：极简 Agent 框架实现（可复用的“最小闭环”拆解）

[[Agent-Loop]] 的关键不是“while 循环本身”，而是它把一次迭代（turn）拆成**可观测、可插拔**的 4 段：
1) [[LLM-Call]]：拿到“下一步行动”（文本或 tool_calls）
2) 解析 tool_calls：把模型输出变成可执行的结构化请求
3) [[Tools-Call]] 执行：在宿主机上产生真实副作用/结果
4) 回写消息：把工具结果追加到 messages，成为下一轮推理的输入

文章给出的极简实现（约 279 行）包含：
- **4 个工具**：shell_exec、file_read、file_write、python_exec
- **工具注册表**：name → {function, schema}（用 OpenAI Tools schema 让模型能结构化调用）
- **System Prompt**：声明工具与 ReAct 风格
- **Loop 终止条件**：LLM 返回无 tool_calls 的文本则退出
- **安全上限**：MAX_TURNS（文中代码存在笔误：段落写“20 轮”，但注释处出现 “MAX_TURNS=200”，应以代码常量 MAX_TURNS=20 为准）

这套最小闭环的价值在于：你可以在不引入完整框架（LangChain/LangGraph 等）的前提下，先把“可运行 + 可观测 + 有上限”做出来，再逐步增加：日志、权限、审批、验证、任务隔离与记忆。

### 观点四：Agent 框架选择建议

- 快速出原型 → LangChain
- RAG 应用 → LlamaIndex
- 多 Agent 协作 → AutoGen 或 CrewAI
- 复杂流程控制 → LangGraph
- .NET 生态 → Semantic Kernel

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| ReAct / Plan-and-Execute / Reflection 是 Agent 常见的三种基础模式，但它们最终都要落到同一个 [[Agent-Loop]] 闭环（推理→行动→回写） | 高 | 理论模式 + 工程实现对应关系 |
| [[上下文工程]] 才是“可用性”的最大变量：规则/文档/状态/记忆是否在场，比模型参数更决定成败 | 高 | 文章对 OpenClaw/Manus/Claude Skills 经验的引用与归纳 |
| Tools 权限一旦放开（读写文件 + shell + 代码执行），Agent 的“能力上限”极高，但同样需要显式的安全护栏与验证闭环 | 高 | 文中“为所欲为”的警示段 + 工具清单 |
| 极简实现的价值不是复刻 279 行，而是抽象出可扩展的接口：工具注册、解析、执行、回写、上限与可观测性 | 中 | 代码结构拆解 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[ReAct]] | concept | 新增 | 推理+执行+观察三步循环，Agent 基础模式 |
| [[Plan-and-Execute]] | concept | 新增 | 先计划后执行模式，适合复杂长期任务 |
| [[Reflection]] | concept | 新增 | 通过反馈和自我反思改进的 Agent 模式 |
| [[Agent-Loop]] | concept | 新增 | While 循环驱动的 LLM 推理与工具调用 |
| [[上下文工程]] | concept | 新增 | 系统性组织/筛选/压缩上下文以提升决策质量 |
| [[Tools-Call]] | concept | 新增 | 模型触发的工具调用与结果回写机制 |
| [[LLM-Call]] | concept | 新增 | Agent 与模型 API 的一次交互调用（成本/缓存/可靠性关键变量） |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[yabohe]] | entity | 新增 | 腾讯程序员，Agent 框架实践者 |

## 关联的知识 / Related Knowledge

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 基础 / Foundation | [[Agent架构设计]] | 本文提供工程实现，上文提供架构分析 |
| 扩展 / Extends | [[上下文管理]] | 上下文工程包含上下文管理 |
| 实践 / Practice | [[Harness-Engineering]] | 工程化的 Agent 框架 |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增 6 个（ReAct、Plan-and-Execute、Reflection、Agent Loop、上下文工程、Tools Call） |
| 新增实体 / New Entities | 新增 1 个实体（yabohe） |
| 深化理解 / Deepened Understanding | 理论+代码实现，Agent 框架的完整视图 |

## 可进一步探索的问题 / Further Exploration Questions

1. **Context Engineering 的最佳实践**：CLAUDE.md、AGENTS.md 如何有效组织？
2. **极简框架的改进方向**：健壮性、安全性、功能性、优雅性如何平衡？
3. **多 Agent 协作**：如何设计 Agent 之间的通信和协调机制？

## 摘录原文 / Notable Quotes

> Agent 应用中上下文工程大有可为（仍有很大优化空间）。
> — 详尽地带你从零开始设计实现一个 AI Agent 框架

> Agent 框架设计的核心就是在 Agent Loop 这个 While 循环中设计如何管理上下文。
> — 详尽地带你从零开始设计实现一个 AI Agent 框架

> 代码库（本质也是文件）也将逐渐成为上下文工程的一部分，代码库越简单上下文越清晰，Agent 则越智能。
> — 详尽地带你从零开始设计实现一个 AI Agent 框架

## 来源依据 / Sources

- [[raw/articles/详尽地带你从零开始设计实现一个AI Agent框架.md]] - 主要来源

## 相关页面 / Related Pages

- [[Agent-Loop]] - Agent 运行的核心机制
- [[ReAct]] - 推理+执行+观察模式
- [[上下文工程]] - Agent 智能的核心
- [[Tools-Call]] - 外部工具使用
- [[Agent架构设计]] - 架构理论背景

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
