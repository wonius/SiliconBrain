---
title: Claude Code
description: Anthropic 开发的 AI Coding 工具，支持追加式上下文、/loop 定时调度、Auto-Dream 记忆整理等特性
type: entity
created: 2026-04-18
updated: 2026-04-18
sources: [wiki/summaries/从-OpenClaw-看-Agent-架构设计.md, wiki/summaries/Claude-Code创始人力荐-loop命令.md, wiki/summaries/Claude-Code悄悄学会了做梦.md]
links:
  - "[[上下文管理]]"
  - "[[Auto-Memory]]"
  - "[[Auto-Dream]]"
  - "[[Loop]]"
tags: [实体, AI工具, Anthropic]
---

# Claude Code

## 定义

Claude Code 是 Anthropic 开发的 AI Coding 工具，是目前最流行的通用 Agent 产品之一。

## 核心特性

### 追加式上下文

Claude Code 采用追加式上下文模式，在上下文使用率达到约 83.5% 时自动触发压缩：优先裁剪工具输出，LLM 生成结构化摘要前置到新会话开头，最近几轮对话原样保留。

### 四层记忆架构

| 层级 | 名称 | 说明 |
|------|------|------|
| 第一层 | CLAUDE.md | 手写的指令文件，最高权限 |
| 第二层 | Auto-Memory | Claude 工作过程中自己记的笔记，按项目隔离 |
| 第三层 | Session Memory | 单次对话内的上下文，对话结束就没了 |
| 第四层 | Auto-Dream | 后台的记忆巩固层，定期整理优化 |

### /loop 定时调度

Claude Code 之父认为最强大的两个命令之一，支持：
- **Cron 模式**：定时调度，指定"干什么"和"隔多久"
- **Agentic-Loop 模式**：自主迭代，自己规划、执行、验证、修正

### Auto-Dream

Claude Code 悄悄学会了做梦——通过 Orient → 搜集 → 巩固 → 修剪四步，在后台自动整理记忆文件。

## 相关概念

- [[上下文管理]] - 追加式上下文和压缩机制
- [[Auto-Memory]] - 第二层记忆
- [[Auto-Dream]] - 第四层记忆
- [[Loop]] - 定时调度命令

## 来源

- [[从 OpenClaw 看 Agent 架构设计]] - 上下文分析
- [[Claude Code创始人力荐！/loop命令]] - /loop 命令详解
- [[Claude Code悄悄学会了做梦]] - Auto-Dream 详解

---

*最后更新：2026-04-18*