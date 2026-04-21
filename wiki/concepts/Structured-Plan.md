---
title: Structured-Plan / 结构化计划
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]'
links:
- '[[AgentReuse]]'
- '[[Plan-Reuse]]'
tags:
- 概念
- LLM智能体
- 计划生成
- 序列化
---

# Structured-Plan / 结构化计划

## 定义

结构化计划是将非结构化的自然语言计划文本转换为具有明确定义字段的可执行步骤结构。

## AgentReuse 的结构化格式

```
Step: 步骤编号
Description: 步骤描述
Container: 容器镜像
Input: 输入参数
Dependency: 依赖关系
Output: 输出结果
```

## 优势

1. **可执行性**：明确的步骤和依赖关系
2. **参数替换**：支持关键参数的动态替换
3. **复用性**：结构化格式便于复用和修改

## 与相关概念的关系

- **结构化计划** vs **自然语言计划**：结构化具有明确定义，可执行
- **结构化计划** vs **代码生成**：结构化计划是代码生成的前置步骤

## 相关页面

- [[AgentReuse]] - 使用结构化计划的计划复用框架
- [[Plan-Reuse]] - 计划复用概念

---

*最后更新：2026-04-21*