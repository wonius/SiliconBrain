---
title: MCP (Model Context Protocol)
description: 用于让 Agent 以标准化方式连接外部工具与数据源的协议（鉴权、工具发现、结构化调用）
type: concept
created: 2026-04-19
updated: 2026-04-19
sources: ["[[当整个团队开始 0 人工 Coding]]", "[[从 OpenClaw 看 Agent 架构设计]]"]
links:
  - "[[工具加载]]"
  - "[[Skill]]"
  - "[[OpenSpec]]"
tags: [概念, 工具, Agent架构, 协议]
---

# MCP (Model Context Protocol)

## 定义

MCP（Model Context Protocol）是一种让 Agent 以标准化方式连接外部工具与数据源的协议。

在这些文章语境里，它承担的是"工具连接层"：
- **知识库让 AI "知道"项目**（文档/规范/记忆）
- **Skills 让 AI "掌握"方法**（SOP/组合工具用法）
- **MCP 让 AI "连接"工具**（把 TAPD、Wiki、部署流水线、组件库等外部系统变成可调用的工具）

## 为什么需要 MCP

- **减少跨工具搬运**：让 AI 不再依赖人类复制粘贴（例如从需求平台/文档平台搬运到 IDE/CLI）。
- **结构化可控**：比"把工具说明写进 prompt"更稳定，调用格式、参数、权限可以协议化。
- **更适合动态工具**：工具集合会变，MCP 更像"可发现的工具目录"。

## 与 Tool Loading（工具加载）的关系

在 [[工具加载]] 的讨论里，MCP 常作为"远程工具"的一类：
- 本地能力：用 shell/execute（稳定、缓存友好）
- 远程能力：用 MCP（标准化接口、鉴权、动态发现）

## 与 OpenSpec / Skill 的关系

- [[OpenSpec]] 提供"研发契约"与变更流程（propose/apply/archive），确保规范与代码同步。
- [[Skill]] 是团队 SOP 的封装，解决"怎么做"的复用。
- MCP 负责把外部系统（需求、文档、部署、组件库等）接入 Agent 的工具箱。

## 来源

- [[当整个团队开始 0 人工 Coding]]
- [[从 OpenClaw 看 Agent 架构设计]]

---

*最后更新：2026-04-19*
