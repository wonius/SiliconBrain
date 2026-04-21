---
title: AgentFold
type: entity
created: 2026-04-18
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AgentFold.txt]]'
links:
- '[[上下文折叠]]'
- '[[上下文管理]]'
- '[[Web-Agent]]'
- '[[Long-Horizon-Planning]]'
- '[[Fold-Generator]]'
tags:
- entity
- framework
- web-agent
- long-horizon
- context-folding
---

# AgentFold / 长程网页智能体

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | AgentFold |
| **类型 / Type** | 框架 / Framework |
| **领域 / Domain** | LLM 智能体 / LLM Agent |
| **来源 / Source** | 阿里巴巴通义实验室 / Alibaba Tongyi Lab |

## 定义与概述 / Definition & Overview

AgentFold 是长程网页智能体主动上下文管理框架，通过主动上下文折叠（Proactive Context Folding）机制，将上下文视为动态认知工作空间，在 100 轮交互后仅使用 7k tokens，实现 SOTA 性能。

## 核心创新 / Core Innovation

### 主动上下文折叠 / Proactive Context Folding

**核心洞察**：将上下文视为动态认知工作空间，主动雕塑，而非被动日志

**折叠操作（Folding Operation）**：
- **粒度凝缩（Granular Condensation）**：保留重要细粒度细节，将最新交互结晶为新状态摘要
- **深度整合（Deep Consolidation）**：将最新交互与一系列先前摘要融合，用单个抽象替换多个条目

**上下文分区**：
- 用户问题（不变）
- 多尺度状态摘要（代表长期记忆的多个折叠块）
- 最新交互（立即工作记忆的完整记录）

### Fold-Generator 数据生成

Fold-Generator 通过拒绝采样机制自动生成训练轨迹，基于开源 LLM 微调出 AgentFold，无需持续预训练或强化学习。

## 性能表现 / Performance

| Benchmark | AgentFold-30B-A3B | 对比 |
|-----------|-------------------|------|
| BrowseComp | **36.2%** | 超越 DeepSeek-V3.1-671B-A37B |
| BrowseComp-ZH | **47.3%** | 超越 OpenAI o4-mini |
| WideSearch | **62.1%** | SOTA |
| GAIA | **67.0%** | SOTA |

### 关键特性

- 仅使用简单监督微调（SFT），无需持续预训练或强化学习
- 30B 模型超越 671B 模型
- 上下文保持极简（7k tokens/100轮）
- 可扩展到 500 轮交互

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[上下文折叠]] | 技术 | AgentFold 的核心机制 |
| [[上下文管理]] | 上位 | 上下文管理模式 |
| [[Web-Agent]] | 领域 | 长程网页 Agent |
| [[Long-Horizon-Planning]] | 领域 | 长程规划能力 |
| [[Fold-Generator]] | 技术 | 训练数据生成 pipeline |

### 相关实体 / Related Entities

| 关联实体 | 关系 | 说明 |
|---------|------|------|
| [[BrowseComp]] | 评测基准 | 英文长程信息寻找基准 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/extracted/AgentFold.txt]] | 论文全文，PyMuPDF 提取 |

---

*最后更新 / Last Updated：2026-04-21*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
