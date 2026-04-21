---
title: ConvSearch-R1 / 自驱动推理增强会话查询改写
type: entity
created: 2026-04-18
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/ConvSearch-R1_conversational_search_2505.15776.txt]]'
links:
- '[[Conversational-Search]]'
- '[[Query-Reformulation]]'
- '[[Self-Distillation]]'
- '[[Reasoning-Enhanced]]'
- '[[TopiOCQA]]'
tags:
- entity
- framework
- conversational-search
- query-rewriting
---

# ConvSearch-R1 / 自驱动推理增强会话查询改写

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | ConvSearch-R1 |
| **类型 / Type** | 框架 / Framework |
| **领域 / Domain** | 会话搜索 / Conversational Search |
| **来源 / Source** | 阿里巴巴通义实验室 / Alibaba Tongyi Lab |

## 定义与概述 / Definition & Overview

ConvSearch-R1 是首个自驱动会话查询改写框架，完全消除对外部 rewrite supervision 的依赖，使用强化学习直接通过检索信号优化改写，在 TopiOCQA 和 QReCC 上达到 SOTA。

## 核心机制 / Core Mechanisms

### 两阶段对齐框架 / Two-Stage Alignment Framework

1. **Self-Driven Policy Warm-Up (SDPWU)**
   - 利用模型的 few-shot 推理能力结合检索排序信号
   - 自蒸馏高质量改写数据，无需外部监督
   - 解决冷启动问题

2. **Retrieval-Guided RL (GRPO)**
   - 通过 Group Relative Policy Optimization 进一步对齐改写模型与 retriever
   - rank-incentive reward shaping 解决传统检索指标（如 Recall@K、NDCG@K）的稀疏性问题
   - 提供更平滑的学习信号

### 关键创新 / Key Innovation

- 完全消除对人工 rewrite 或外部蒸馏数据的依赖
- 仅依赖自蒸馏结合推理模式下的强化学习

## 性能表现 / Performance

| Dataset | Model | Improvement vs SOTA |
|---------|-------|---------------------|
| **TopiOCQA (dense retrieval)** | LLaMA3.2-3B | **+10.3% avg** all metrics |
| **TopiOCQA (dense retrieval)** | Qwen2.5-3B | **+10.7% avg** all metrics |
| **QReCC** | - | SOTA |

### 关键发现 / Key Finding

- 使用 3B 参数模型超越使用 7B 模型的前 SOTA
- 更成本高效，性能也更好

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[Conversational-Search]] | 领域 | 会话搜索任务 |
| [[Query-Reformulation]] | 技术 | 查询改写方法 |
| [[Self-Distillation]] | 技术 | 自蒸馏训练范式 |
| [[Reasoning-Enhanced]] | 技术 | 推理增强方法 |

### 相关实体 / Related Entities

| 关联实体 | 关系 | 说明 |
|---------|------|------|
| [[TopiOCQA]] | 评测基准 | 主要评估数据集之一 |
| [[QReCC]] | 评测基准 | 另一个评估数据集 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/extracted/ConvSearch-R1_conversational_search_2505.15776.txt]] | 论文全文，PyMuPDF 提取 |

---

*最后更新 / Last Updated：2026-04-21*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*