---
title: ToolCaller / 代码使用框架
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolCaller_tool_usage_2406.12276.pdf]]'
links:
- '[[Tool-Use]]'
- '[[Code-Use]]'
- '[[Tool-Retrieval]]'
- '[[CODENAV]]'
- '[[ToolEval]]'
- '[[M&M]]'
tags:
- tool-use
- code-use
- agent
- retrieval
---
# ToolCaller / 代码使用框架

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | ToolCaller |
| **类型 / Type** | 框架 / Framework |
| **领域 / Domain** | LLM 工具使用 / LLM Tool Use |
| **来源 / Source** | 学术研究 |

## 定义与概述 / Definition & Overview

ToolCaller 提出 Code-Use 范式，让 LLM Agent 直接检索并调用代码库中的代码片段来解决用户查询，无需预先注册工具，实现从 Tool-Use 到 Code-Use 的范式跨越。

## 核心创新 / Core Innovation

### Code-Use 超越 Tool-Use 的局限

传统 Tool-Use 需要预先注册工具并提供签名和文档，而 Code-Use 允许 LLM 直接在真实代码库中发现和使用工具，无需人工干预工具注册流程。

### 多环境交互框架

CODENAV 采用单 Agent、多环境设置，支持：
- 文件系统检索
- 代码执行
- 终端操作

### 源码访问优于签名匹配

实验表明，在检索结果中包含源代码比仅提供函数签名或文档字符串能显著提升代码使用性能。

## 性能表现 / Performance

CODENAV 在 M&M's、ToolEval、BAPI-BANK 三个基准上接近 Tool-Use 上限，同时：
- 无需繁琐的工具注册流程
- 可处理复杂多步查询
- 支持执行错误恢复
- 支持迭代搜索

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[Tool-Use]] | 演进 | 从注册工具到直接使用代码的范式演进 |
| [[Code-Use]] | 技术 | 直接使用代码库而非注册工具的范式 |
| [[Tool-Retrieval]] | 技术 | 工具检索相关 |
| [[CODENAV]] | 实现 | 代码导航框架 |

### 相关实体 / Related Entities

| 关联实体 | 关系 | 说明 |
|---|---|---|
| [[ToolEval]] | 评估基准 | 评估基准 |
| [[M&M]] | 评估基准 | 评估基准 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/ToolCaller_tool_usage_2406.12276.pdf]] | 论文全文 |

---

*最后更新 / Last Updated：2026-04-18*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
