---
title: "LLM-PlanningSurvey: Understanding the Planning of LLM Agents - A Survey"
type: summary
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/LLM-PlanningSurvey_planning_2402.02716.pdf]
links: [[Task-Decomposition], [Plan-Selection], [External-Module], [Reflection], [Memory-Augmented-Planning], [LLM-Agent]]
tags: [planning,LLM_agent,survey,task_decomposition,reflection]
---

# LLM-PlanningSurvey: Understanding the Planning of LLM Agents - A Survey

## 源信息

| 字段 | 内容 |
|------|------|
| 文件名 | LLM-PlanningSurvey_planning_2402.02716.pdf |
| 类型 | 综述论文 / Survey Paper |
| 来源 | arXiv:2402.02716v1 [cs.AI] |
| 作者 | Xu Huang, Weiwen Liu, Xiaolong Chen, Xingmei Wang, Hao Wang, Defu Lian, Yasheng Wang, Ruiming Tang, Enhong Chen |
| 机构 | University of Science and Technology of China, Huawei Noah's Ark Lab |
| 发布日期 | 2024-02-05 |

## 一句话总结

本文是首个系统性综述 LLM-Based Agents 规划能力的论文，提出了包含任务分解、多计划选择、外部模块辅助、反思与精炼和记忆增强五种方向的分类法。

## 核心观点

### 1. 规划问题形式化

**通用规划公式**：

给定时间步 t，环境为 E，动作空间为 A，任务目标为 g，时间步 t 的动作为 at ∈ A，规划过程可以表示为动作序列的生成：

```
p = (a0, a1, · · · , at) = plan(E, g; Θ, P)
```

- **Θ**：LLM 的参数
- **P**：任务的提示（Prompts）
- **p**：生成的动作序列（Plan）

**传统方法的局限**：

| 方法 | 问题 |
|------|------|
| 符号方法 (PDDL) | 需要将自然语言问题转换为符号建模，需要领域专家；缺乏错误容忍度 |
| 强化学习 (RL) | 需要大量与环境交互的样本；在数据收集昂贵或耗时的场景中不实用 |

### 2. LLM 规划的五种方向

#### 2.1 任务分解 / Task Decomposition

将复杂任务分解为多个子任务，然后依次为每个子任务进行规划。

```
g0, g1, · · · , gn = decompose(E, g; Θ, P)
pi = (ai0, ai1, · · · , aim) = sub-plan(E, gi; Θ, P)
```

代表方法：HuggingGPT、ProgPrompt

#### 2.2 多计划选择 / Multi-plan Selection

引导 LLM 生成多种替代计划，然后使用与任务相关的搜索算法选择一个计划执行。

```
P = p1, p2, · · · , pn = plan(E, g; Θ, P)
p* = select(E, g, P; Θ, F)
```

代表方法：CoT、ReAct

#### 2.3 外部模块辅助规划 / External Module-Aided Planning

利用外部规划器来提升规划过程的效率和可行性，LLM 主要扮演任务形式化的角色。

```
h = formalize(E, g; Θ, P)
p = plan(E, g, h; Φ)
```

#### 2.4 反思与精炼 / Reflection and Refinement

通过反思和精炼来提升规划能力。鼓励 LLM 反思失败，然后精炼计划。

```
p0 = plan(E, g; Θ, P)
ri = reflect(E, g, pi; Θ, P)
pi+1 = refine(E, g, pi, ri; Θ, P)
```

#### 2.5 记忆增强规划 / Memory-Augmented Planning

通过额外的记忆模块增强规划，其中存储有价值的信息（如常识知识、过去经验、领域知识等）。

```
m = retrieve(E, g; M)
p = plan(E, g, m; Θ, P)
```

## 五种方向的对比

| 方向 | 核心机制 | 优势 | 局限 |
|------|---------|------|------|
| Task Decomposition | 分而治之 | 处理复杂多步任务 | 子任务间可能存在依赖 |
| Multi-plan Selection | 生成+选择 | 提高规划多样性 | 需要有效的搜索算法 |
| External Module | 外部规划器 | 利用成熟规划算法 | 外部模块可能不可用 |
| Reflection | 反思+迭代 | 自我纠正错误 | 迭代可能不收敛 |
| Memory-Augmented | 记忆检索 | 利用历史知识 | 记忆检索质量影响大 |

## 关键结论

### 结论 1：五种方向的互联性

五个方向是相互关联而非互斥的，通常涉及多种技术的并发采用。例如，反思机制可以与任务分解结合，记忆增强可以与多计划选择协同工作。

### 结论 2：现有方法的分类

| 方法 | 类别 | 核心思想 |
|------|------|---------|
| CoT | Multi-plan Selection | 通过思维链引导推理 |
| ReAct | Multi-plan Selection | 结合推理和行动的搜索策略 |
| HuggingGPT | Task Decomposition | 连接多个AI模型 |
| ProgPrompt | Task Decomposition | 任务分解为可执行程序 |
| Visual ChatGPT | Memory-Augmented | 结合视觉信息的记忆 |

### 结论 3：未来研究方向

1. 更高效的规划算法
2. 更好的任务分解策略
3. 更准确的知识检索
4. 更鲁棒的反思机制

## 相关页面

- [[Task-Decomposition]] - 任务分解方法
- [[Plan-Selection]] - 多计划选择方法
- [[External-Module]] - 外部模块辅助规划
- [[Reflection]] - 反思与精炼方法
- [[Memory-Augmented-Planning]] - 记忆增强规划
- [[LLM-Agent]] - LLM Agent 基础概念
