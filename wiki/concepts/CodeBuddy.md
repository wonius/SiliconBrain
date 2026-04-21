---
title: CodeBuddy
description: 文章中提到的 AI Coding 工具/体系：知识库 + MCP + Skill 三位一体，让 AI 从"打字员"升级为"施工队长"
type: concept
created: 2026-04-19
updated: 2026-04-19
sources: ["[[当整个团队开始 0 人工 Coding]]"]
links:
  - "[[OpenSpec]]"
  - "[[MCP]]"
  - "[[Skill]]"
tags: [概念, AI研发, 工具链]
---

# CodeBuddy

## 定义

在《[[当整个团队开始 0 人工 Coding]]》这篇文章里，CodeBuddy 指的是一套面向团队的 AI Coding 体系/工具（可能包含 CLI/IDE 形态），用于承载并执行 OpenSpec 流程。

它的定位不是"更聪明的模型"，而是让 AI 具备工程化上下文与可执行能力的"施工系统"。

## 三大机制

文章给出的三大机制是：

1. **知识库**：让 AI "知道"项目（理解现有功能、规范、术语、历史决策）。
2. **[[MCP]]**：让 AI "连接"工具（需求平台、文档平台、部署平台、组件库等）。
3. **[[Skill]]**：让 AI "掌握"方法（把团队 SOP 封装成可复用技能）。

一句话：知识库解决"知道什么"，Skill 解决"怎么做"，MCP 解决"怎么连"。

## 与 OpenSpec 的关系

CodeBuddy 作为执行载体，与 [[OpenSpec]] 的 propose/apply/archive 流程绑定：
- propose 产出 proposal/design/tasks/specs 增量
- apply 按 tasks 清单跨文件施工
- archive 合并规范到 specs，避免"僵尸 Wiki"

## 来源

- [[当整个团队开始 0 人工 Coding]]

---

*最后更新：2026-04-19*
