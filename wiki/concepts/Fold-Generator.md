---
title: Fold-Generator / 折叠数据生成器
description: AgentFold 的训练数据生成 pipeline，通过拒绝采样机制自动生成展示情境动作和战略性上下文管理交互的轨迹数据
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AgentFold.txt]]'
links:
- '[[AgentFold]]'
- '[[上下文折叠]]'
- '[[Agent-Training]]'
tags:
- 概念
- 数据生成
- 轨迹数据
- Agent训练
---

# Fold-Generator / 折叠数据生成器

## 定义 / Definition

Fold-Generator 是 AgentFold 的训练数据生成 pipeline，通过拒绝采样机制自动生成展示情境动作和战略性上下文管理交互的轨迹数据。

## 核心机制 / Core Mechanism

### 问题 / Problem

训练 AgentFold 需要展示以下能力的轨迹数据：
- 情境动作（situational action）
- 战略性上下文管理（strategic context curation）

此类数据在公开数据集中尚不存在。

### 解决方案 / Solution

Fold-Generator 通过以下步骤生成训练数据：
1. **拒绝采样（Rejection Sampling）**：生成多个候选轨迹，筛选高质量样本
2. **多候选生成**：不只依赖单一轨迹，而是生成多个候选
3. **质量筛选**：选择展示正确折叠行为的轨迹

### 技术细节

即使最先进的 LLM 也无法可靠地通过提示工程生成 AgentFold 的结构化多部分响应：
- 需要系列拒绝采样机制
- 基于开源 LLM 微调 AgentFold

## 与其他数据生成方法的对比 / Comparison

| 方法 | 生成策略 | 适用场景 |
|------|---------|---------|
| AGENTGEN | LLM 生成任务/轨迹 | Agent 环境训练 |
| **Fold-Generator** | 拒绝采样生成折叠轨迹 | 上下文管理训练 |
| 示教学习 | 人类演示 | 简单任务 |

## 关键特性 / Key Features

1. **自动化**：无需人工标注折叠行为
2. **拒绝采样**：通过多候选筛选保证质量
3. **结构化**：生成符合 AgentFold 格式的训练数据

## 相关实体 / Related Entities

- [[AgentFold]] - 使用 Fold-Generator 训练的框架

## 来源依据 / Sources

- [[raw/papers/extracted/AgentFold.txt]] - 论文全文，PyMuPDF 提取

---

*最后更新 / Last Updated：2026-04-21*