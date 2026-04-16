---
title: "AGENTGEN: Enhancing Planning Abilities for Large Language Model based Agent via Environment and Task Generation"
type: summary
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/AGENTGEN_planning_2408.00764.pdf]
links: [[LLM-Agent], [Instruction-Tuning], [Task-Decomposition], [AgentBoard]]
tags: [planning,LLM_agent,instruction_tuning,environment_generation,task_generation]
---

# AGENTGEN: Enhancing Planning Abilities for Large Language Model based Agent via Environment and Task Generation

## 源信息

| 字段 | 内容 |
|------|------|
| 文件名 | AGENTGEN_planning_2408.00764.pdf |
| 类型 | 学术论文 / Academic Paper |
| 来源 | arXiv:2408.00764v3 [cs.CL], KDD 2025 |
| 作者 | Mengkang Hu, Pu Zhao, Can Xu, Qingfeng Sun, Jianguang Lou, Qingwei Lin, Ping Luo, Saravan Rajmohan |
| 机构 | The University of Hong Kong, Microsoft Corporation |
| 发布日期 | 2024-08 (v3: 2025-02) |

## 一句话总结

AGENTGEN 通过自动生成多样化环境和任务来增强 LLM Agent 的规划能力，使用灵感语料库（Inspiration Corpus）和双向进化方法（BI-EVOL）生成 592 个环境和相应的规划任务，显著提升了 Llama-3.1-8B 的规划性能，甚至超越 GPT-3.5。

## 核心观点

### 1. Agent Training 的现状与问题

**背景**：Agent Training 是通过指令微调来增强 LLM 规划能力的重要方法。典型的 Agent Training 包含三个阶段：

1. 准备环境和规划任务
2. 合成专家级轨迹（使用 GPT-4 等先进 LLM）
3. 指令微调

**核心问题**：现有工作主要局限在于**依赖人工设计的规划和环境**：

| 问题 | 影响 |
|------|------|
| 设计成本高 | 创建多样化环境需要领域专家 |
| 任务定义复杂 | 需要构建具有渐进难度的任务集 |
| 规模受限 | 受限于人工成本，环境数量通常很少 |

### 2. AGENTGEN 框架设计

**核心思想**：利用 LLM 自动生成多样化环境和规划任务，从而扩展可用于 Agent Training 的数据和任务。

**两阶段架构**：
```
f: I → (T, E)
第一阶段：Ei = gE(i)  # 环境生成
第二阶段：Ti = gT(i, Ei)  # 任务生成
```

#### 2.1 环境生成

**Inspiration Corpus（灵感语料库）**：为解决 LLM 生成多样化环境困难的问题，构建了一个包含多样化文本片段的灵感语料库 D = {t₀, t₁, ..., tₙ}。

生成过程：
1. 从语料库中采样一个文本片段 tᵢ
2. 使用 LLM 基于该片段生成相关环境规范
3. 使用 LLM 将规范实现为代码（PDDL、Python 等）

#### 2.2 任务生成

**BI-EVOL（Bidirectional Evolution）双向进化方法**：

现有进化方法主要关注使指令变得更难。但 AGENTGEN 发现 LLM 即使在简单规划任务上也可能表现不佳。

因此，BI-EVOL 引入**双向进化**：

| 方向 | 方法 | 目的 |
|------|------|------|
| Easy-Evol（向易） | 简化目标条件 | 帮助在困难目标上表现不佳的 Agent 学习 |
| Hard-Evol（向难） | 复杂化目标条件 | 增加 Agent 完成任务的步数 |

**输出**：592 个环境，每个环境 20 个任务，共 7,246 条高质量轨迹

## 关键结论

### 结论 1：域内任务性能

| 模型 | 进步率 (PR) |
|------|-------------|
| AGENTGEN Llama-3.1-8B | 33.3 |
| GPT-3.5 | 25.0 |
| 提升幅度 | **+30.3** |

| 模型 | 进步率 (PR) | 成功率 (SR) |
|------|-------------|-------------|
| AGENTGEN Llama-3.1-70B | 81.5 | 58.3 |
| GPT-4 | 81.2 | 61.7 |
| 超越 | ✅ | 接近 |

### 结论 2：鲁棒性验证

| 模型 | 基础 PR | AGENTGEN PR | 提升 |
|------|---------|-------------|------|
| Llama-3-8B | 13.4 | 23.0 | **+9.6** |
| CodeLlama-7B | 8.2 | 18.1 | **+9.9** |
| Mistral-7B | 5.5 | 10.4 | **+4.9** |

## 相关页面

- [[LLM-Agent]] - LLM Agent 基础概念
- [[Instruction-Tuning]] - 指令微调技术
- [[Task-Decomposition]] - 任务分解方法
- [[AgentBoard]] - 规划能力评估基准
