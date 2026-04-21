---
title: TopiOCQA
type: entity
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/ConvSearch-R1_conversational_search_2505.15776.txt]]'
links:
- '[[ConvSearch-R1]]'
- '[[Conversational-Search]]'
- '[[Query-Reformulation]]'
tags:
- entity
- benchmark
- conversational-search
---

# TopiOCQA / 会话搜索评测基准

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | TopiOCQA |
| **类型 / Type** | 评测基准 / Benchmark |
| **领域 / Domain** | 会话搜索 / Conversational Search |

## 定义与概述 / Definition & Overview

TopiOCQA 是一个用于评估会话查询改写（CQR）任务的对话搜索基准数据集，包含多轮对话场景中的上下文相关查询。

## 在 ConvSearch-R1 中的应用

ConvSearch-R1 在 TopiOCQA 上取得了显著提升：
- 使用 LLaMA3.2-3B 和 Qwen2.5-3B 作为 backbone
- 平均提升 10.3% 和 10.7% across all metrics
- 超越使用 7B 模型的前 SOTA

## 相关实体 / Related Entities

| 关联实体 | 关系 | 说明 |
|---------|------|------|
| [[ConvSearch-R1]] | 研究者 | 在 TopiOCQA 上验证方法 |
| [[QReCC]] | 基准对比 | 另一个会话搜索基准 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/extracted/ConvSearch-R1_conversational_search_2505.15776.txt]] | 论文全文，PyMuPDF 提取 |

---

*最后更新 / Last Updated：2026-04-21*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*