---
title: "CorefInst: Leveraging LLMs for Multilingual Coreference Resolution"
type: summary
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]
links: [[Coreference-Resolution], [Zero-Mention], [Instruction-Tuning], [Multilingual-NLP]]
tags: [coreference_resolution,multilingual,instruction_tuning,zero_mention,LLM]
---

# CorefInst: Leveraging LLMs for Multilingual Coreference Resolution

## 源信息

| 字段 | 内容 |
|------|------|
| 文件名 | CorefInst_anaphora_resolution_2509.17505.pdf |
| 类型 | 学术论文 / Academic Paper |
| 来源 | arXiv:2509.17505v1 [cs.CL] |
| 作者 | Tüba Pamay Arslan, Emircan Erol, Gülşen Eryiğit |
| 机构 | Istanbul Technical University, NLP Research Group |
| 发布日期 | 2025-09 |

## 一句话总结

CorefInst 是首个利用纯解码器 LLM（如 Llama 3.1）进行多语言共指消解的方法，通过指令微调和受控推理方法，同时处理显式提及和零形提及，平均超越当前最佳多语言共指消解模型 Corpipe 2pp。

## 核心观点

### 1. 共指消解的定义与挑战

**定义**：共指消解（Coreference Resolution, CR）是自然语言处理中的语义级任务，涉及检测和聚类文本中指向同一实体的提及（mentions）。

**两个阶段**：
1. **Mention Detection（提及检测）**：从文本中提取所有可能的指代性提及
2. **Coreference Linking（共指链接）**：将指向同一实体的提及收集到同一聚类中

**零形提及问题**：零形提及（Zero Mention）是指在原始句子中未明确表达的提及，源于省略代词语言（pro-drop languages）中的代词省略。

| 语言 | 示例句子 | 说明 |
|------|---------|------|
| 捷克语 | "(on) Odešel, ale (on) vrátil se" | 括号中的 "on"（他）被省略 |
| 中文 | "他走了但回来了" | 主语省略 |

### 2. 传统方法的局限

| 问题 | 影响 |
|------|------|
| 需要专门架构 | 不能直接利用快速发展的大模型 |
| 需要大量训练数据 | 训练成本高 |
| 泛化能力有限 | 难以适应新数据集、语言、任务和领域 |
| 主要针对英语 | 多语言支持有限 |

### 3. CorefInst 方法

**核心思想**：通过指令微调（Instruction Tuning）使纯解码器 LLM 适应多语言共指消解任务。

**五种指令集**：

| 指令集 | 特点 | 包含信息 |
|--------|------|---------|
| Inst#1 | 基础 | 语言聚焦、任务定义 |
| Inst#2 | 增加 | 错误分析 |
| Inst#3 | 增加 | 详细解释 |
| Inst#4 | 增加 | 核心/coherent 关键词 |
| Inst#5 | 最完整 | 零形提及处理 |

**关键发现**：仅使用 'coreferential' 关键词时，模型倾向于过度合并聚类（over-merge clusters）。因此需要结合 'coherent' 关键词来引导模型关注话语流程中的指代链接。

### 4. 数据处理方法

**输入格式**：
```
<an instruction, masked input sentences, output sentences>
```

**标记系统**：

| 标记 | 用途 |
|------|------|
| `<m>`, `</m>` | 显式提及的边界 |
| `</z>` | 零形提及的位置 |
| `#MASK` | 零形提及的共指关系占位符 |
| `@` | 零形提及的特殊标记 |
| `[MID]` | 帧分隔符 |

**帧机制**：将长文档分割成较小的段（称为帧），每个输入由两个连续的帧连接而成，以保留文档中的共指关系链。

## 关键结论

### 结论 1：LLM 超越专用架构

使用合适的指令集进行指令微调后，LLM 可以超越当前最佳的任务专用多语言共指消解模型。

| 模型 | 性能对比 |
|------|---------|
| CorefInst (Llama 3.1 全量微调) | 超越 Corpipe24-single 平均 2pp |
| 零形提及处理 | 在 pro-drop 语言上表现优异 |

### 结论 2：指令集选择的重要性

不同指令集对模型性能有显著影响，Inst#5（最完整的指令集）在多数语言上表现最佳。

## 相关页面

- [[Coreference-Resolution]] - 共指消解技术
- [[Zero-Mention]] - 零形提及概念
- [[Instruction-Tuning]] - 指令微调技术
- [[Multilingual-NLP]] - 多语言 NLP
