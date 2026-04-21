---
title: CzechAnaphora / 捷克语回指消解评测
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/CzechAnaphora_anaphora_resolution_2506.18091.pdf]]'
links:
- '[[Coreference-Resolution]]'
- '[[Instruction-Tuning]]'
- Prompt-Engineering
- Morphologically-Rich-Languages
tags:
- anaphora-resolution
- czech
- fine-tuning
- prompting
- morphologically-rich
---
# CzechAnaphora / 捷克语回指消解评测

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | CzechAnaphora |
| **类型 / Type** | 数据集 / Dataset |
| **领域 / Domain** | 自然语言处理 / NLP |
| **来源 / Source** | 马萨里克大学 NLP 中心 / Masaryk University NLP Centre |

## 定义与概述 / Definition & Overview

CzechAnaphora 是一个基于布拉格依存树库（PDTBC 1.0）构建的捷克语回指消解数据集，包含 56,207 个句子，用于研究形态丰富语言中的回指消解问题。

## 核心发现 / Core Findings

### 微调 vs 提示工程

| 方法 | 最佳模型 | 准确率 |
|------|----------|--------|
| 提示工程 | Mistral Large 2 (三样本) | 74.5% |
| 微调 | mT5-large | **88%** |

### 关键洞察

- mT5-large微调模型（88%）显著优于最佳提示模型（74.5%）
- 即使mT5-base（580M）也优于所有提示LLM
- 语法性回指比文本性回指更容易处理
- 先行语距离对准确率无显著影响

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[Coreference-Resolution]] | 领域 | 共指消解任务 |
| [[Instruction-Tuning]] | 技术 | 任务特定微调方法 |
| Prompt-Engineering | 技术 | 提示工程方法 |
| Morphologically-Rich-Languages | 领域 | 形态丰富语言 |

### 相关实体 / Related Entities

| 关联实体 | 关系 | 说明 |
|---|---|---|
| [[Prague-Dependency-Treebank]] | 数据来源 | 布拉格依存树库 |
| [[mT5]] | 微调基底 | 多语言T5模型 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/CzechAnaphora_anaphora_resolution_2506.18091.pdf]] | 论文全文 |

---

*最后更新 / Last Updated：2026-04-18*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
