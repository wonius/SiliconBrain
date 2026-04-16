---
title: Coreference-Resolution / 共指消解
type: concept
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]
links: [[CorefInst], [Mention-Detection], [Zero-Mention], [Anaphora]]
tags: [NLP,coreference,natural_language_understanding,multilingual]
---

# Coreference-Resolution / 共指消解

## 定义

共指消解（Coreference Resolution, CR）是自然语言处理中的语义级任务，涉及检测和聚类文本中指向同一实体的提及（mentions）。

## 任务描述

输入：一段文本，包含多个可能指向同一实体的词语或短语。

输出：对文本中的每个提及进行聚类，同一实体的提及归入同一簇。

### 示例

```
输入："John went to the store. He bought an apple."

输出：
Cluster 1: {John, He}
Cluster 2: {the store, an apple}
```

## 两个阶段

### 1. Mention Detection / 提及检测

从文本中提取所有可能的指代性提及。

| 提及类型 | 示例 |
|---------|------|
| 代词 | he, she, it |
| 命名实体 | John, Microsoft |
| 名词短语 | the book, my car |

### 2. Coreference Linking / 共指链接

将指向同一实体的提及收集到同一聚类中。

## 特殊挑战：零形提及 / Zero Mention

零形提及是指在原始句子中未明确表达的提及，源于省略代词语言（pro-drop languages）中的代词省略。

| 语言 | 示例 | 说明 |
|------|------|------|
| 中文 | "他走了但回来了" | 主语"他"被省略 |
| 捷克语 | "Odešel, ale vrátil se" | 主语"on"被省略 |
| 土耳其语 | "geldi" | 主语"o"被省略 |

## 方法分类

| 方法 | 说明 |
|------|------|
| 传统神经方法 | 使用 encoder-only 模型（如 BERT） |
| LLM 方法 | 使用 decoder-only LLM（如 Llama）通过指令微调 |

## 评估指标

| 指标 | 说明 |
|------|------|
| MUC | 链路挖掘评分 |
| B³ | 提及对评分 |
| CEAFe | 最佳路径 F1 |
| CoNLL | 联合评估分数 |

## 相关页面

- [[CorefInst]] - CorefInst 方法
- [[Zero-Mention]] - 零形提及概念
- [[Mention-Detection]] - 提及检测
- [[Anaphora]] - 指代概念
