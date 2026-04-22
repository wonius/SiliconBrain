---
title: AutoDroid - LLM-Powered Task Automation in Android
type: summary
created: 2026-04-17
updated: 2026-04-21
sources: [raw/papers/extracted/AutoDroid.txt]
links:
  - [[LLM Agent]]
  - [[Mobile Task Automation]]
  - [[Memory-Augmented Planning]]
  - [[UI Representation]]
tags: [摘要, LLM-Agent, 移动自动化, 记忆增强]
---

# AutoDroid - LLM-Powered Task Automation in Android 摘要

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | AutoDroid_query_understanding_2308.15272.pdf |
| **类型 / Type** | 论文 / Academic Paper |
| **来源 / Origin** | arXiv:2308.15272v4 (cs.AI), ACM MobiCom 2024 |
| **作者 / Author** | Hao Wen, Yuanchun Li, Guohong Liu, Shanhui Zhao, Tao Yu et al. (Tsinghua University, Notre Dame, Microsoft Research) |
| **发布日期 / Published Date** | 2024-03-09 (v4) |
| **处理日期 / Processed Date** | 2026-04-21 |
| **原始路径 / Raw Path** | `raw/papers/extracted/AutoDroid.txt` |

## 一句话总结 / One-Sentence Summary

AutoDroid 通过功能感知 UI 表示、探索式记忆注入和多粒度查询优化三大组件，实现 90.9% 动作准确率和 71.3% 任务成功率，超越 GPT-4 powered 基线 36.4% 和 39.7%。

## 核心观点 / Core Arguments

### 观点一 / Argument 1

**现有移动任务自动化方法受限于语言理解能力和人工配置成本，无法扩展到开放长尾应用生态。** 开发者配置方法（如 Siri、Google Assistant）需要为每个新任务注册 intent，扩展性差。示教方法和强化学习方法需要大量人类演示或明确定义奖励函数。由于缺乏扩展性，即使在最流行的应用中，支持的自动化任务也寥寥无几。

### 观点二 / Argument 2

**AutoDroid 将任务理解分解为三层问题：UI 表示、知识整合、查询优化。** (1) UI 表示层：将 GUI 状态和动作转换为包含丰富结构化信息的文本格式，帮助 LLM 理解界面并做出精确交互决策。(2) 知识整合层：AutoDroid 随机探索目标应用并从中提取 UI 转换图，通过 LLM 分析转换图，将原始信息转换为任务完成知识，然后通过注入预见的操作到提示中。(3) 成本优化层：通过基于应用知识的多粒度查询策略降低 LLM 查询成本。

### 观点三 / Argument 3

**AutoDroid 超越 GPT-4 powered 基线，验证了动态应用分析 + 领域知识注入的有效性。** 在 158 个任务（13 个开源应用）的基准测试中，AutoDroid 实现了 90.9% 动作准确率和 71.3% 任务成功率，相比 GPT-4 powered 基线分别提升 36.4% 和 39.7%。关键发现：性能提升来自 UI 表示和记忆注入的组合，而非单一模块。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| **90.9% 动作准确率** | 高 | 原文："precisely generate actions with an accuracy of 90.9%" |
| **71.3% 任务成功率** | 高 | 原文："complete tasks with a success rate of 71.3%" |
| **超越 GPT-4 powered 基线**：+36.4%（动作准确率）、+39.7%（任务成功率） | 高 | 原文："outperforming the GPT-4-powered baselines by 36.4% and 39.7%" |
| **158 tasks benchmark from 13 apps** | 中 | 原文："a new benchmark with 158 common tasks from 13 open-source common mobile apps" |
| **关键增益来自 UI 表示 + 记忆注入协同** | 中 | 原文：性能提升来自两者组合，非单一模块 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Mobile Task Automation]] | concept | 更新 | 补充了 LLM-first 自动化实现路径（UI表示+记忆注入+查询优化三层） |
| [[Memory-Augmented Planning]] | concept | 更新 | 补充了 App exploration memory（从 UI 转换图提取任务完成知识） |
| [[UI Representation]] | concept | 新增 | 功能感知 UI 表示方法，连接 GUI 和 LLM |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[AutoDroid]] | entity | 更新 | 更新为 v2 格式，补充三大组件机制 |
| [[Yuanchun Li]] | entity | 新增 | 清华大学 AIR 实验室，第一作者 |
| [[ACM MobiCom 2024]] | entity | 新增 | AutoDroid 被接收的会议 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** `[[Mobile Task Automation]]` 的三层优化框架（UI 表示→知识整合→查询优化）
- **丰富了** `[[Memory-Augmented Planning]]` 在移动场景的具体实现（App UI 转换图探索）

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 对比 / Contrasts | 传统开发者配置方法 | AutoDroid 无需人工配置 intent，通过动态分析自动化 |
| 扩展 / Extends | [[Memory-Augmented Planning]] | 移动场景下的具体记忆注入实现 |
| 互补 / Complements | [[Agent Training]] | AutoDroid 的记忆注入类比 AGENTGEN 的轨迹数据，均解决"知识供给"问题 |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增 1 个（UI Representation）；更新 2 个（Mobile Task Automation、Memory-Augmented Planning） |
| 新增实体 / New Entities | 新增 2 个（AutoDroid、Yuanchun Li） |
| 深化理解 / Deepened Understanding | 补充了 2 个方面（三层优化框架、UI 转换图探索） |

## 可进一步探索的问题 / Further Exploration Questions

1. **UI 大幅改版时记忆快速失效**：如何设计增量探索机制应对应用版本变化？
2. **记忆跨应用复用边界**：AutoDroid 的 UI 转换图是否可在相似应用间迁移？
3. **延迟-成功率权衡**：实时场景下如何在延迟和成功率间取得平衡？

## 摘录原文 / Notable Quotes

> "AutoDroid is able to precisely generate actions with an accuracy of 90.9%, and complete tasks with a success rate of 71.3%, outperforming the GPT-4-powered baselines by 36.4% and 39.7%."
> — AutoDroid Abstract

> "The key insight is to combine the commonsense knowledge of LLMs and domain-specific knowledge of apps through automated dynamic analysis."
> — AutoDroid Abstract

## 来源依据 / Sources

- `raw/papers/extracted/AutoDroid.txt` - 主要来源（PyMuPDF 提取）

## 相关页面 / Related Pages

- [[Mobile Task Automation]] - 移动任务自动化
- [[Memory-Augmented Planning]] - 记忆增强规划
- [[UI Representation]] - 功能感知 UI 表示

---

*摘要生成时间 / Summary Generated：2026-04-21*
*处理者 / Processed by：LLM (wiki-ingest v2)*
