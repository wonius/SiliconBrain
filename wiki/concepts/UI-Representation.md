---
title: UI-Representation / 功能感知UI表示
description: 将 GUI 状态和动作转换为包含丰富结构化信息的文本格式，帮助 LLM 理解界面并做出精确交互决策
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AutoDroid.txt]]'
links:
- '[[AutoDroid]]'
- '[[Mobile-Task-Automation]]'
- '[[Memory-Augmented-Planning]]'
tags:
- 概念
- 移动自动化
- UI理解
- LLM-界面交互
---

# UI-Representation / 功能感知UI表示

## 定义 / Definition

功能感知 UI 表示是 AutoDroid 提出的 UI 编码方法，将 GUI 状态和动作转换为包含丰富结构化信息的文本格式，帮助 LLM 理解界面并做出精确交互决策。

## 核心思想 / Core Idea

### 问题 / Problem

移动端任务自动化的核心挑战是让 LLM 理解复杂的 GUI 界面：
- UI 元素类型多样（按钮、输入框、列表项等）
- 元素功能难以从视觉特征推断
- 需要将语义信息传递给 LLM

### 解决方案 / Solution

功能感知 UI 表示通过结构化文本格式编码 UI 信息：
- **元素类型**：按钮、输入框、文本、列表等
- **元素功能**：可交互性、状态信息、层级关系
- **动作可行性**：哪些元素可以点击、输入、滑动

## 在 AutoDroid 中的应用 / Application in AutoDroid

AutoDroid 的 UI 表示层将 GUI 状态和动作转换为文本格式：
1. **原始问题**：开发者配置方法需要为每个新任务注册 intent，扩展性差
2. **AutoDroid 方法**：自动分析应用 UI，将结构化信息传递给 LLM
3. **效果**：90.9% 动作准确率，超越 GPT-4 powered 基线 +36.4%

## 关键发现 / Key Finding

AutoDroid 的性能提升来自 UI 表示和记忆注入的组合，而非单一模块。这说明：
- UI 表示是必要条件，但不是充分条件
- 需要与知识整合（记忆注入）配合使用

## 相关实体 / Related Entities

- [[AutoDroid]] - 提出功能感知 UI 表示的系统

## 来源依据 / Sources

- [[raw/papers/extracted/AutoDroid.txt]] - 论文全文，PyMuPDF 提取

---

*最后更新 / Last Updated：2026-04-21*