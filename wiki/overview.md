---
title: SiliconBrain 知识库总览 / SiliconBrain Knowledge Base Overview
type: overview
created: 2026-04-16
updated: 2026-04-21
sources: []
links:
  - [[index]]
  - [[log]]
tags:
  - overview
  - knowledge-base
---
# SiliconBrain 知识库总览 / Overview

## 核心思想 / Core Idea

SiliconBrain 是一个基于 **LLM Wiki 模式 / LLM Wiki Pattern** 构建的持久化知识积累系统（Persistent Knowledge Accumulation System）。与传统 **RAG（检索增强生成，Retrieval-Augmented Generation）** 的临时检索不同，本知识库让 LLM 增量构建和维护一个结构化的 Wiki，实现：

### 四大核心价值 / Four Core Values

|| 价值 / Value | 说明 / Description |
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

## 知识库规模 / Knowledge Base Scale

|| 指标 | 数量 |
|------|------|------|
| 原始论文 | `raw/papers/` | 35 篇 |
| 原始文章 | `raw/articles/` | 15 篇 |
| 原始书籍 | `raw/books/` | 5 篇 |
| 实体页 | `wiki/entities/` | 61 个 |
| 概念页 | `wiki/concepts/` | 121 个 |
| 摘要页 | `wiki/summaries/` | 50 个 |
| 对比页 | `wiki/comparisons/` | 3 个 |
| Wiki 总行数 | — | ~14,287 行 |

## 主题分布 / Theme Distribution

本知识库目前围绕以下核心主题分布（按概念页 tags 统计）：

### 🤖 Agent 规划与执行（最密集）
核心概念：`[[LLM-Agent-Planning]]`、`[[Task-Decomposition]]`、`[[Long-Horizon-Planning]]`、`[[Plan-Reuse]]`、`[[Agent-Loop]]`、`[[ReAct]]`、`[[Plan-and-Execute]]`

### 🔧 工具与规划
核心概念：`[[ToolRAG]]`、`[[Tool-Retrieval]]`、`[[Tool-Use]]`、`[[Tool-Call]]`、`[[Tools-Call]]`、`[[Cost-Aware-Tool-Planning]]`

### 💬 多轮对话与共指消解
核心概念：`[[Conversational-Search]]`、`[[Dialogue-State-Tracking]]`、`[[Coreference-Resolution]]`、`[[Query-Reformulation]]`、`[[Intent-Classification]]`

### ⚙️ Agent 架构与 Harness
核心概念：`[[Harness-Engineering]]`、`[[显式控制面]]`、`[[约束先行]]`、`[[Agent编排]]`、`[[验证机制]]`、`[[恢复路径]]`

### 🧠 上下文与记忆工程
核心概念：`[[上下文工程]]`、`[[上下文管理]]`、`[[上下文折叠]]`、`[[Auto-Memory]]`、`[[Auto-Dream]]`、`[[记忆系统]]`、`[[记忆巩固]]`

### 📦 Claude Code / OpenClaw 生态
核心概念：`[[Claude-Code]]`、`[[OpenClaw]]`、`[[Loop]]`、`[[定时任务]]`、`[[Skill]]`、`[[Agentic-Loop]]`

### 🎯 Agent 训练与评估
核心概念：`[[Instruction-Tuning]]`、`[[RLHF]]`、`[[Self-Distillation]]`、`[[Multi-Stage-Verification]]`、`[[ToolEval]]`

### 🌍 跨学科与前沿探索
涵盖：语言学（`[[Grice-Maxims]]`）、哲学（`[[道家设计]]`、`[[儒家对齐]]`、`[[创造力]]`）、跨境电商多 Agent 场景（`[[跨境电商]]`）、GEO/SEO 优化等

## 设计亮点 / Design Highlights

1. **三层架构约束清晰**：raw/wiki/schema 各司其职，LLM 拥有 wiki 层，人类拥有策源权
2. **Understand-first Gate**：强制先理解再格式化的流程设计优秀
3. **同名歧义显式路径规则**：`[[summaries/NAME]]` / `[[entities/NAME]]` 的解决方案合理
4. **Hygiene Gate**：编码污染检测、路径映射校验等工程卫生门禁很实用
5. **log 作为 append-only 时间线**：设计合理，便于追溯

## 相关页面 / Related Pages

- [[index]] - 知识库索引
- [[log]] - 操作日志
- [Schema 规则](../schema/LLM_WIKI_SCHEMA.md) - LLM 行为指令
