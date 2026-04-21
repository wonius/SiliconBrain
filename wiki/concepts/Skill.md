---
title: Skill
description: 将多个工具的调用方法内聚在一起、按功能维度组织的标准化操作流程（SOP）
type: concept
created: 2026-04-18
updated: 2026-04-18
sources: [wiki/summaries/从-OpenClaw-看-Agent-架构设计.md]
links:
  - "[[工具查找]]"
  - "[[CodeBuddy]]"
  - "[[OpenSpec]]"
tags: [概念, 工具, SOP]
---

# Skill

## 定义

Skill 的本质是：将多个工具的调用方法内聚在一起，按功能维度组织，而非按接口维度罗列。

## 接口维度 vs 功能维度

| 维度 | 组织方式 | 搜索空间 |
|------|----------|----------|
| 接口维度（传统工具列表） | 20 个独立工具 | 20 个选项 |
| 功能维度（Skill） | 3 个技能（内含组合用法） | 3 个选项 |

## Skill 是工具调用知识的 Cache

就像 CPU 缓存把频繁访问的内存数据放在更快的存储中一样，Skill 把频繁使用的工具调用知识预先组织好，避免每次都从头搜索和学习。

## Skill 的价值

1. **搜索空间压缩**：从 20 个选项到 3 个选项
2. **避免重复探索**：Agent 不用每次都重新发现已知方法
3. **自我优化**：Agent 可以在首次完成新类型任务后，自动整理成 Skill

## SKILL.md 的结构

以 openspec-installer 为例：
- frontmatter：元数据（name、description、version、tags）
- 正文：分步 SOP（Standard Operating Procedure）
- 脚本：自动化安装脚本
- 模板：配置模板

## 相关概念

- [[工具查找]] - Skill 是功能维度的工具查找
- [[CodeBuddy]] - Skill 的执行环境
- [[OpenSpec]] - 类似的规范封装体系

## 来源

- [[从 OpenClaw 看 Agent 架构设计]] - 主要参考

---

*最后更新：2026-04-18*