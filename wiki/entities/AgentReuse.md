---
title: AgentReuse / 计划复用机制
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/PlanReuse_planning_2512.21309.pdf]]'
links:
- '[[LLM-Agent-Planning]]'
- '[[Task-Decomposition]]'
- '[[Memory-Augmented-Planning]]'
tags:
- planning
- latency-reduction
- plan-reuse
- semantic-cache
---
# AgentReuse / 计划复用机制

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | AgentReuse |
| **类型 / Type** | 框架 / Framework |
| **领域 / Domain** | LLM 智能体 / LLM Agent |
| **来源 / Source** | 中国科学技术大学 / University of Science and Technology of China |

## 定义与概述 / Definition & Overview

AgentReuse 是一个通过意图分类和关键参数识别实现 LLM 驱动的智能体计划复用框架，在真实数据集上达到 93% 有效复用率、F1 0.9718、准确率 0.9459，将延迟降低 93.12%。

## 核心机制 / Core Mechanism

### 三大挑战

1. **请求相似性定义**：关键参数不同但任务类型相同时应判定为相似
2. **关键参数识别**：需要语义感知的参数识别而非字符串匹配
3. **计划复用**：将非结构化文本计划转换为结构化执行计划

### 解决方案

AgentReuse 利用语义相似性和差异来评估请求相似性并实现计划复用：
- 通过意图分类将请求分类到不同类别
- 在类别内进行参数提取和相似性定义
- 移除关键参数后计算相似度
- 使用结构化格式存储计划，支持参数替换和复用

## 性能表现 / Performance

| 指标 | 数值 |
|------|------|
| 有效复用率 | **93%** |
| F1 分数 | 0.9718 |
| 准确率 | 0.9459 |
| 延迟降低 | **93.12%** |

### 成本分析

- VRAM: ~100 MB
- 每请求内存: <1 MB
- 每请求延迟: <10 ms

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[LLM-Agent-Planning]] | 领域 | LLM 智能体规划 |
| [[Task-Decomposition]] | 技术 | 任务分解 |
| [[Memory-Augmented-Planning]] | 技术 | 记忆增强规划 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/PlanReuse_planning_2512.21309.pdf]] | 论文全文 |

---

*最后更新 / Last Updated：2026-04-18*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
