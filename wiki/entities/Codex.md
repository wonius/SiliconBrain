---
title: Codex
type: entity
created: 2026-04-19
updated: 2026-04-19
sources:
- '[[raw/books/Claude Code和Codex的Harness设计哲学.pdf]]'
links:
- '[[显式控制面]]'
- '[[Harness-Engineering]]'
- '[[Claude-Code]]'
- '[[Agent主循环]]'
tags:
- 实体
- AI工具
- Agent工程
---
# Codex

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | Codex |
| **类型 / Type** | AI Coding System |
| **领域 / Domain** | Agent Harness Engineering |
| **来源 / Source** | 《Claude Code和Codex的Harness设计哲学》 |

## 定义与概述 / Definition & Overview

在本知识库语境中，Codex 被归纳为“显式控制层优先”的 harness 路线代表，强调将规则、工具和状态做成结构化、可审计系统。

## 核心特征 / Core Characteristics

| 特征 / Characteristic | 说明 / Description |
|----------------------|-------------------|
| **控制面结构化** | instruction 以 fragment 方式注入，强调来源和边界 |
| **工具契约化** | 工具以 schema 与参数约束定义，不依赖隐式约定 |
| **策略显式化** | approval/exec policy 作为可解析、可评估的策略层 |
| **状态基础设施化** | thread/rollout/state 构成持久会话与审计基础 |

## 重要关联 / Important Relationships

### 相关实体 / Related Entities

| 关联实体 / Related Entity | 关系 / Relationship | 说明 / Description |
|--------------------------|---------------------|-------------------|
| [[Claude-Code]] | 对照对象 | 同为 AI coding harness，但秩序安放层不同 |

### 相关概念 / Related Concepts

| 关联概念 / Related Concept | 关系 / Relationship | 说明 / Description |
|--------------------------|---------------------|-------------------|
| [[显式控制面]] | 核心机制 | 将控制规则制度化、结构化 |
| [[Harness-Engineering]] | 上位方法 | 两者都属于 harness engineering 实践 |

## 来源依据 / Sources

| 源文件 / Source File | 具体引用 / Specific Reference |
|---------------------|----------------------------|
| [[raw/books/Claude Code和Codex的Harness设计哲学.pdf]] | “Codex 更接近从结构化控制层出发…把 instruction fragment、thread、approval policy、tool schema 等显式化” |

## 相关页面 / Related Pages

- [[Claude-Code和Codex的Harness设计哲学]] - 源摘要
- [[显式控制面]] - 核心概念
- [[Claude-Code]] - 对照实体

---

*最后更新 / Last Updated：2026-04-19*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
