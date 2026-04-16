---
title: CESAR: Automatic Induction of Compositional Instructions for Multi-turn Dialogs
type: summary
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]
links: [[Instruction-Tuning], [InstructDial], [Compositional-Tasks], [Multi-Turn-Dialogue]]
tags: [multiturn_dialogue,instruction_tuning,compositional_tasks,dialog_systems,LLM]
---

# CESAR: Automatic Induction of Compositional Instructions for Multi-turn Dialogs

## 源信息

| 字段 | 内容 |
|------|------|
| 文件名 | CESAR_multiturn_dialogue_2311.17376.pdf |
| 类型 | 学术论文 / Academic Paper |
| 来源 | arXiv:2311.17376v1 [cs.CL] |
| 作者 | Taha Aksu, Devanmanyu Hazarika, Shikib Mehri, Seokhwan Kim, Dilek Hakkani-Tür, Yang Liu, Mahdi Namazifar |
| 机构 | National University of Singapore, Amazon Alexa AI |
| 发布日期 | 2023-11-29 |

## 一句话总结

CESAR 提出了一种无需人工干预即可自动组合生成复杂对话指令的框架，通过将多种对话任务统一为结构化格式，在 InstructDial++ 基准上实现了 154 个任务和 450k 数据的规模化训练。

## 核心观点

### 1. 指令微调与组合任务的差距

**背景**：指令微调（Instruction Tuning）是当前大语言模型（LLMs）在多任务场景下表现突出的关键技术。然而，这些方法在处理**组合任务（Compositional Tasks）**——即需要同时满足多个约束条件的任务——时存在明显不足。

**问题**：当用户指令涉及多个约束条件时（如"生成一个以 'Hello' 开头、以 'Goodbye' 结尾、且包含关键词 'apple' 的回复"），公开可用的模型（如 DialT0）明显落后于闭源模型（如 ChatGPT）。

根本原因：
1. 组合任务的指数级增长：N 个原子任务可以产生 O(N²) 甚至更多的组合方式
2. 人工标注成本高：为每个组合编写合适的指令需要大量人工投入
3. 组合可能产生无效任务：简单拼接不同任务的指令可能生成无意义的组合

### 2. CESAR 框架的设计原理

**统一格式**：将所有对话任务转换为文本到文本的格式 `ICΛ − ψ`
- `IC` = 指令（Instruction + Context）
- `Λ` = 对话组件的多重集（Multiset of Dialog Components）
- `ψ` = 输出任务

**结构化对话组件**：
- **C**（Context）：对话上下文
- **S**（State）：对话状态
- **E**（Evidence）：相关证据
- **A**（Action）：动作/约束
- **R**（Response）：回复

**自动组合**：通过定义良好的组合规则，自动生成有效的组合任务

**关键定义**：
- **n-D Task**：当 |Λ| = n 时，该任务为 n-D Task
- **原子任务（Atomic Task）**：0-D 或 1-D 任务
- **组合任务（Compositional Task）**：n ≥ 2 的 n-D 任务

### 3. InstructDial++ 基准的构建

**规模**：

| 指标 | 数值 |
|------|------|
| 数据集数量 | 63+（原48 → 新65+） |
| 原子任务数 | 86 个 |
| 组合任务数 | 68 个 |
| 数据点数量 | 450k |

**新增内容**：
- 15 个新数据集
- 42 个新原子任务
- 基于 CESAR 框架的结构化任务定义

## 关键结论

### 结论 1：组合任务训练的重要性

在相同数据规模下，经过组合任务训练的模型（Compositional Model）始终优于仅在原子任务上训练的模型（Baseline Model）。这一优势在 12K 到 100K 的不同数据规模下均保持一致。

### 结论 2：规模化组合数据的可行性

CESAR 框架证明了无需人工干预即可规模化生成组合任务数据的可行性。通过程序化地组合对话组件，理论上可以生成任意复杂的组合任务。

### 结论 3：ChatGPT vs 公开模型的差距

在简单组合任务上，ChatGPT 已经能够产生满意的结果，而公开可用的 DialT0 模型则表现挣扎。这表明公开模型需要额外的资源来提升复杂对话任务的表现。

## 方法论

### 对话组件定义

| 组件 | 符号 | 描述 | 示例 |
|------|------|------|------|
| 上下文 | C | 对话历史 | 用户和助手的往来对话 |
| 状态 | S | 对话状态 | 对话摘要、说话人意图等 |
| 证据 | E | 相关证据 | 检索到的知识、人物设定等 |
| 动作 | A | 动作/约束 | 话语风格、对话行为等 |
| 回复 | R | 助手回复 | 回复话语 |

### 任务格式

**输入格式**：`ICΛ = IC {g(λ1),...,g(λm)}`
- `I`：任务指令
- `C`：对话上下文
- `Λ`：对话组件的多重集

**输出格式**：`ψ ∈ {S,E,A,R}`

### 任务组合规则

CESAR 定义了特定规则来确定哪些任务可以安全组合。例如：
- 可以组合 `beginswith_controlled_generation` 和 `keyword_controlled_generation` 生成 ICAA-R 任务
- 避免了可能产生无效或矛盾指令的组合

## 实验设置

### 使用模型

| 模型 | 类型 | 说明 |
|------|------|------|
| ChatGPT (gpt-3.5-turbo-16k-0613) | 闭源 | 基准对比 |
| T0-3B | 公开 | 下游任务混合训练 |
| DIAL-T0 | 公开 | 基于 T0-3B，在 InstructDial 上微调 |
| CESAR-FLAN-xxl | 公开 | 基于 FLAN-xxl，在 InstructDial++ 上微调 |

### 评估任务

**原子任务**：Begins With Generation, Ends With Generation, Keyword Controlled Generation, Emotion Prediction

**组合任务**：2-D 组合任务、3-D 组合任务

## 相关页面

- [[Instruction-Tuning]] - 指令微调技术
- [[Compositional-Tasks]] - 组合任务概念
- [[Multi-Turn-Dialogue]] - 多轮对话系统
- [[InstructDial]] - 对话指令基准
