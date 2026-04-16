---
title: SiliconBrain 知识库总览 / SiliconBrain Knowledge Base Overview
type: overview
created: 2026-04-16
updated: 2026-04-16
sources: []
links: [[LLM-Wiki模式]]
tags: [知识库,LLM,知识管理,Knowledge_Base]
---

# SiliconBrain 知识库总览 / Overview

## 核心思想 / Core Idea

SiliconBrain 是一个基于 **LLM Wiki 模式 / LLM Wiki Pattern** 构建的持久化知识积累系统（Persistent Knowledge Accumulation System）。与传统 **RAG（检索增强生成，Retrieval-Augmented Generation）** 的临时检索不同，本知识库让 LLM 增量构建和维护一个结构化的 Wiki，实现：

### 四大核心价值 / Four Core Values

| 价值 / Value | 英文 / English | 说明 / Description |
|-------------|----------------|-------------------|
| **知识可积累** | Knowledge Accumulation | 一次编译，持续更新，不重复发现 |
| **交叉引用预建立** | Pre-built Cross-References | 页面间链接天然存在，无需每次重建 |
| **矛盾自动检测** | Automatic Contradiction Detection | 新知识与旧结论的冲突被标记 |
| **维护成本趋零** | Near-zero Maintenance Cost | LLM 承担所有维护工作 |

## 三层架构 / Three-Layer Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│  raw/                        Raw Source Layer / 原始源层                │
│  ─────────────────────────────────────────────────────────────────────  │
│  • papers/          论文（只读）/ Academic Papers (Read-only)           │
│  • articles/        文章（只读）/ Articles (Read-only)                  │
│  • transcripts/     转录（只读）/ Transcripts (Read-only)              │
│  • books/          书籍章节（只读）/ Book Chapters (Read-only)          │
│  • assets/         图片附件（只读）/ Images & Attachments (Read-only)   │
└─────────────────────────────────────────────────────────────────────────┘
                                    ↓ LLM 读取 / LLM Reads
┌─────────────────────────────────────────────────────────────────────────┐
│  wiki/                       Wiki Maintenance Layer / Wiki 维护层        │
│  ─────────────────────────────────────────────────────────────────────  │
│  • entities/        实体页（人物/产品/地点）/ Entity Pages              │
│  • concepts/        概念页（术语/理论/方法）/ Concept Pages             │
│  • summaries/        摘要页（每个源的摘要）/ Summary Pages               │
│  • comparisons/      对比分析页 / Comparison Pages                       │
│  • index.md         内容索引 / Content Index                            │
│  • log.md          操作日志 / Operation Log                             │
│  • lint-reports/    健康检查报告 / Health Check Reports                 │
└─────────────────────────────────────────────────────────────────────────┘
                                    ↓ LLM 遵守 / LLM Follows
┌─────────────────────────────────────────────────────────────────────────┐
│  schema/                      Schema Rule Layer / 规则层                │
│  ─────────────────────────────────────────────────────────────────────  │
│  • LLM_WIKI_SCHEMA.md                                                  │
│                      LLM 行为指令集 / LLM Behavior Instructions           │
└─────────────────────────────────────────────────────────────────────────┘
```

## 核心操作 / Core Operations

### Ingest / 源摄入

当你添加新文档到 `raw/` 并要求 LLM 处理时：

| 步骤 / Step | 操作 / Operation | 说明 / Description |
|-------------|-----------------|-------------------|
| 1 | 读取源文件 / Read Source | LLM 读取 raw/ 下的源文件 |
| 2 | 提取信息 / Extract Info | 主题、实体、观点、关联 |
| 3 | 生成摘要 / Generate Summary | 创建 summaries/ 下的摘要页 |
| 4 | 更新实体 / Update Entities | 更新/创建 wiki/entities/ 页面 |
| 5 | 更新概念 / Update Concepts | 更新/创建 wiki/concepts/ 页面 |
| 6 | 检查对比 / Check Comparisons | 是否需要新的对比页 |
| 7 | 更新索引 / Update Index | 同步 wiki/index.md |
| 8 | 记录日志 / Log | 在 wiki/log.md 追加记录 |

### Query / 查询

当你向知识库提问时：

| 步骤 / Step | 操作 / Operation | 说明 / Description |
|-------------|-----------------|-------------------|
| 1 | 定位页面 / Locate Pages | LLM 先读 index.md 定位相关页面 |
| 2 | 理解知识 / Understand | 读取相关页面理解现有知识 |
| 3 | 合成答案 / Synthesize | 标注 [[链接]] 引用来源 |
| 4 | 归档价值 / Archive Value | 有价值的答案存入 Wiki |
| 5 | 记录日志 / Log | 在 wiki/log.md 记录这次查询 |

**关键原则 / Key Principle**：好的答案应该能被归档为新页面

### Lint / 健康检查

定期全库健康检查：

| 检查项 / Check | 说明 / Description |
|--------------|-------------------|
| 页面矛盾 / Contradictions | 同一主题在不同页面的声明是否一致 |
| 过时内容 / Staleness | 是否有被新源更新的旧结论 |
| 孤立页面 / Orphan Pages | 是否有没有任何入站链接的页面 |
| 缺失链接 / Missing Links | 是否有引用但未创建的页面 |
| 知识空白 / Knowledge Gaps | 是否有重要主题从未被探讨 |

## 适用场景 / Use Cases

| 场景 / Scenario | 英文 / English | 说明 / Description |
|-----------------|----------------|-------------------|
| **个人成长** | Personal Growth | 目标、健康、心理、自我提升 |
| **学术研究** | Academic Research | 深入研究领域，跨月积累 |
| **书籍阅读** | Book Reading | 章节摘要、人物关系、主题分析 |
| **团队知识库** | Team Wiki | 会议纪要、项目文档、沟通记录 |
| **竞品分析** | Competitive Analysis | 持续跟踪竞争对手动态 |

## 维护节奏 / Maintenance Rhythm

| 频率 / Frequency | 操作 / Operation | 说明 / Description |
|----------------|-----------------|-------------------|
| 新源到达 / New Source | Ingest | 单源摄入，保持参与度 |
| 有问题 / Question | Query | 探索知识库 |
| 每 10 次操作 / Per 10 Ops | Lint | 全库健康检查 |
| 每月 / Monthly | 回顾 / Review | 理解知识库演化轨迹 |

## 工具推荐 / Recommended Tools

| 工具 / Tool | 类型 / Type | 用途 / Purpose |
|------------|------------|----------------|
| **Obsidian** | 本地 IDE | 知识库 IDE，支持 Graph View、Marp、Dataview |
| **qmd** | 搜索工具 | 本地 Markdown 搜索引擎（规模增长后） |
| **Web Clipper** | 浏览器扩展 | 网页转 Markdown |

## 下一步 / Next Steps

1. 将源文档放入 `raw/` 对应目录
2. 说「请处理这个源」触发 Ingest
3. 开始提问，探索知识库
4. 定期执行 Lint 保持健康

## 相关页面 / Related Pages

- [[LLM-Wiki模式]] - LLM Wiki 模式详解
- [Schema 规则](../schema/LLM_WIKI_SCHEMA.md) - LLM 行为指令
- [[index]] - 知识库索引
- [[log]] - 操作日志
