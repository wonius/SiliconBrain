---
title: SiliconBrain 知识库总览 / SiliconBrain Knowledge Base Overview
type: overview
created: 2026-04-16
updated: 2026-04-17
sources:
- '[[raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]]'
- '[[raw/papers/LLM-PlanningSurvey_planning_2402.02716.pdf]]'
- '[[raw/papers/AGENTGEN_planning_2408.00764.pdf]]'
- '[[raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]]'
- '[[raw/papers/AutoDroid_query_understanding_2308.15272.pdf]]'
links:
- '[[index]]'
- '[[log]]'
- '[[LLM-Agent-Planning]]'
- '[[Instruction-Tuning]]'
- '[[agentgen-vs-planning-survey]]'
- '[[cesar-vs-corefinst-instruction]]'
tags:
- overview
- knowledge-base
---
# SiliconBrain 知识库总览 / Overview

## 核心思想 / Core Idea

SiliconBrain 是一个基于 **LLM Wiki 模式 / LLM Wiki Pattern** 构建的持久化知识积累系统（Persistent Knowledge Accumulation System）。与传统 **RAG（检索增强生成，Retrieval-Augmented Generation）** 的临时检索不同，本知识库让 LLM 增量构建和维护一个结构化的 Wiki，实现：

### 四大核心价值 / Four Core Values

| 价值 / Value | 说明 / Description |
|-------------|-------------------|
| **知识可积累** | 一次编译，持续更新，不重复发现 |
| **交叉引用预建立** | 页面间链接天然存在，无需每次重建 |
| **矛盾自动检测** | 新知识与旧结论的冲突被标记 |
| **维护成本趋零** | LLM 承担所有维护工作 |

## 三层架构 / Three-Layer Architecture

```
raw/         → 原始源层 (只读)
    ↓
wiki/        → Wiki 维护层
    ↓
schema/      → 规则层
```

**wiki/** 目录结构：
- `entities/` - 实体页（人物/产品/地点）
- `concepts/` - 概念页（术语/理论/方法）
- `summaries/` - 摘要页（每个源的摘要）
- `comparisons/` - 对比分析页
- `index.md` - 内容索引
- `overview.md` - 知识库总览
- `log.md` - 操作日志
- `lint-reports/` - 健康检查报告

## 核心操作 / Core Operations

### Ingest / 源摄入

1. 读取源文件
2. 提取信息（主题、实体、观点、关联）
3. 生成摘要页
4. 更新/创建实体页
5. 更新/创建概念页
6. 检查是否需要对比页
7. 更新索引
8. 记录日志

### Query / 查询

1. 定位相关页面
2. 理解现有知识
3. 合成答案并标注引用
4. 归档有价值的内容
5. 记录这次查询

### Lint / 健康检查

- 页面矛盾检测
- 过时内容检测
- 孤立页面检测
- 缺失链接检测

## 当前覆盖论文 / Current Coverage

本知识库当前覆盖以下论文：

- **CESAR** - 多轮对话复合指令自动归纳
- **LLM-PlanningSurvey** - LLM Agent 规划能力综述
- **AGENTGEN** - 环境与任务自动生成增强规划
- **CorefInst** - 多语言共指消解的指令化方法
- **AutoDroid** - Android 任务自动化

## 相关页面 / Related Pages

- [[index]] - 知识库索引
- [[log]] - 操作日志
- [Schema 规则](../schema/LLM_WIKI_SCHEMA.md) - LLM 行为指令
