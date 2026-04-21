---
title: CLAUDE-md
description: Claude Code的规则文件层次结构
type: concept
created: 2026-04-18
updated: 2026-04-18
sources: [wiki/summaries/用好Agent最重要的技巧不是Skills是这四个字.md]
links:
  - "[[约束先行]]"
  - "[[Claude-Code]]"
tags: [概念, Claude Code, 规则体系]
---

# CLAUDE.md

## 定义

CLAUDE.md 是 Claude Code 的规则文件层次结构，从全局到项目到目录的穿透式约束体系。

## 四层结构

| 层级 | 文件 | 作用 |
|------|------|------|
| 最顶层 | 全局CLAUDE.md | 用户目录下，无论什么项目都加载，最高原则 |
| 第二层 | 项目级CLAUDE.md | 某项目文件夹下才加载，项目宪法 |
| 第三层 | 规范文档/设计文档 | 目录结构、命名规范 |
| 最底层 | 记忆文件 | Auto Memory、对话记录 |

## 设计原则

约束从上往下穿透，一层管一层。没有规矩的工作空间不动手。

## 来源

- [[用好Agent最重要的技巧不是Skills是这四个字]] - 主要来源

---
