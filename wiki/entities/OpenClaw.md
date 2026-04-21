---
title: OpenClaw
description: 2026 年爆火的 AI Agent 产品，通过 SOUL.md/TOOLS.md/MEMORY.md 等文件实现上下文工程管理
type: entity
created: 2026-04-18
updated: 2026-04-18
sources: [wiki/summaries/从-OpenClaw-看-Agent-架构设计.md]
links:
  - "[[上下文工程]]"
  - "[[Skill]]"
  - "[[上下文管理]]"
tags: [实体, AI工具, Agent]
---

# OpenClaw

## 定义

OpenClaw 是 2026 年爆火的 AI Agent 产品，其设计对 Agent 架构有重要参考价值。

## 上下文工程

OpenClaw 的爆火出圈除了将手机即时应用与 Agent 结合外，它的上下文工程管理也非常有创新。使用文件系统作为上下文（如 SOUL.md/TOULS.md/MEMORY.md 等）。

## 内存落盘机制

OpenClaw 采用更复杂的压缩策略：在压缩之前先进行记忆落盘，让模型把重要信息写入磁盘上的 .md 文件，然后分阶段渐进压缩。落盘的记忆文件跨会话存活，下次可加载。

## 四大文件

| 文件 | 作用 |
|------|------|
| SOUL.md | Agent 的灵魂定义 |
| TOOLS.md | 工具定义和使用说明 |
| MEMORY.md | Agent 的记忆 |
| AGENTS.md | 给 Agent 看的项目指南 |

## 与 Claude Code 对比

| 维度 | Claude Code | OpenClaw |
|------|-------------|----------|
| 触发时机 | ~83.5% | 软阈值 + 硬阈值 |
| 压缩方式 | 一次性生成摘要 | 记忆落盘 → 分阶段压缩 |
| 跨会话保留 | 无 | 有（记忆文件） |

## 相关概念

- [[上下文工程]] - OpenClaw 的核心创新
- [[上下文管理]] - 压缩策略分析
- [[Skill]] - 工具组织方式

## 来源

- [[从 OpenClaw 看 Agent 架构设计]] - 主要参考

---

*最后更新：2026-04-18*