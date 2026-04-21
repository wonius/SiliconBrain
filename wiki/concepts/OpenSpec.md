---
title: OpenSpec
description: 腾讯团队研发的研发契约体系，AI 和人共同遵守的规范，实现 0 人工 Coding 的核心框架
type: concept
created: 2026-04-18
updated: 2026-04-18
sources: [wiki/summaries/当整个团队开始-0-人工Coding.md]
links:
  - "[[CodeBuddy]]"
  - "[[Skill]]"
tags: [概念, 研发, 规范]
---

# OpenSpec

## 定义

OpenSpec 是一套机器和人都能理解的"研发契约"。本质上，OpenSpec 是让 AI 和人一起把建筑图纸画清楚，图纸审批通过后，AI 施工队就能根据这份唯一的、标准的图纸，全自动、高质量地完成施工。

## 核心指令

| 指令 | 作用 | 说明 |
|------|------|------|
| /opsx:propose | 生成规划文档 | 先生成 proposal.md、design.md、tasks.md，禁止直接写大段业务代码 |
| /opsx:apply | AI 按图施工 | 读取 tasks.md，结合 design.md 和 proposal.md，跨文件批量生成/修改代码 |
| /opsx:archive | 归档到主干 | 将规范增量合并到 openspec/specs/ 主目录，清空变更草稿 |

## 三指令的核心原则

**propose 阶段**：人审批通过后 AI 才能执行，确保质量
**apply 阶段**：AI 按规划执行，人只做 Code Review
**archive 阶段**：规范与代码同步更新，没有"僵尸 Wiki"

## 项目结构

```
项目根目录/
└── openspec/
    ├── config.yaml              ← 项目配置（技术栈、规范风格、业务背景）
    ├── specs/                   ← 归档区：系统功能的"活文档"
    │   └── [功能名称]/
    │       └── spec.md
    └── changes/                 ← 工作区：进行中的变更提案
        └── [任务名称]/
            ├── proposal.md      ← 为什么做、做什么
            ├── design.md        ← 怎么做
            ├── tasks.md         ← AI 的施工清单
            └── specs/           ← 变更增量
```

## 与传统开发对比

| 传统方式 | OpenSpec |
|----------|----------|
| 工程师脑子装着模糊想法，零散指令 | AI 和人一起画清楚建筑图纸 |
| 设计工具和编码工具之间数据隔离 | OpenSpec 作为唯一事实来源 |
| 方案写进 Wiki 就再没更新过 | 规范与代码同步，"活体文档" |

## 相关概念

- [[CodeBuddy]] - 与 OpenSpec 配合的 AI Coding 工具
- [[Skill]] - 团队 SOP 的标准化封装
- [[MCP]] - 工具连接层

## 来源

- [[当整个团队开始 0 人工 Coding]] - 主要参考

---

*最后更新：2026-04-18*