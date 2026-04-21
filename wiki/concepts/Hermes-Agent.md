---
title: Hermes Agent
description: Nous Research 的开源自托管个人智能体；支持多网关/工具调用/技能学习，并强调可迁移性与反供应商锁定
type: concept
created: 2026-04-20
updated: 2026-04-20
sources:
  - "[[在VPS上自托管Hermes Agent]]"
links:
  - "[[定时任务]]"
  - "[[上下文管理]]"
  - "[[记忆系统]]"
tags:
  - 概念
  - 自托管
  - Agent
  - VPS
---

# Hermes Agent

## 定义

Hermes Agent 是 Nous Research 开发的开源（MIT）智能体项目，目标是把“持续在线 + 可执行工具 + 可积累技能与记忆”的个人智能体能力，部署在你自己的服务器上。

## 为什么强调自托管

- 将工作流建立在单一供应商平台上，会遇到策略变更导致的“断供风险”。
- 自托管把会话、记忆、技能留在你自己的 VPS 上，底层 LLM 提供商可替换。

## 关键能力（按文章摘要）

- 多推理后端（15+）与可切换提供商
- 多消息网关（16 个平台）
- 支持 approval mode（在危险操作前要求确认）
- systemd 持久化运行
- 备份/导入（v0.9.0 起）

## 来源

- [[在VPS上自托管Hermes Agent]]

---

*最后更新：2026-04-20*
