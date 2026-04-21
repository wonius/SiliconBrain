---
title: Auto Memory
description: Claude Code 的自动记忆机制：协作过程中把偏好、项目架构、决策等写入项目级 memory 目录，供新会话检索与加载
type: concept
created: 2026-04-19
updated: 2026-04-19
sources: ["[[Claude Code悄悄学会了做梦]]"]
links:
  - "[[Claude-Code]]"
  - "[[Auto-Dream]]"
  - "[[记忆系统]]"
tags: [概念, AI记忆, Claude]
---

# Auto Memory

## 定义

Auto Memory 是 Claude Code 的自动记忆系统：在你与 Claude 协作的过程中，Claude 会把它判断为"未来可能有用"的信息写入本地的项目级 memory 目录（按项目隔离）。

文章把它类比为助理随手记备忘录：勤快但会累积噪音。

## 典型记录内容

- 你偏好的代码风格/工程约定
- 你使用的框架与项目结构
- 重要决策、deadline、错误排查结论等

## 典型问题（为什么需要 Auto Dream）

1. **相对时间会过期**："昨天"、"下周"在一个月后失去指向。
2. **矛盾记录并存**：方案 A 和方案 B 同时存在，Agent 无法判定应信哪条。
3. **项目完结后的过时信息**：历史笔记继续占用注意力，反而降低判断质量。

这些问题会让记忆系统从"让 Claude 更懂你"退化为"噪音库"。

## 与 Auto Dream 的关系

[[Auto-Dream]] 的作用就是对 Auto Memory 进行后台巩固：合并重复、解决矛盾、修正日期、删除过时内容，并维护索引。

## 来源

- [[Claude Code悄悄学会了做梦]]

---

*最后更新：2026-04-19*
