---
title: BI-EVOL
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/AGENTGEN.txt]
links:
  - [[AGENTGEN]]
  - [[Inspiration Corpus]]
  - [[Agent Training]]
tags: [概念, Agent训练, 规划]
---

# BI-EVOL / Bidirectional Evolution

## 定义

BI-EVOL（Bidirectional Evolution，双向进化）是 AGENTGEN 中提出的任务生成方法，首次在 Agent 数据生成场景中同时向简单和困难两个方向演化种子规划任务，构建具有平滑难度曲线的任务集。

## 核心机制

### Easy-Evol（向简单方向进化）

简化目标条件，使任务更容易完成。

**动机**：当 Agent 在困难目标上表现不佳时，简单任务能提供学习信号，帮助 Agent 逐步建立能力。

### Hard-Evol（向困难方向进化）

增加目标条件的复杂度，延长完成任务的步骤数。

**动机**：提升 Agent 完成复杂规划任务的能力上限。

### 与单向进化的区别

| 方法 | 进化方向 | 任务集难度曲线 |
|------|---------|--------------|
| 单向进化（仅 Hard） | 仅向困难方向 | 不平滑，早期训练信号不足 |
| **BI-EVOL（双向）** | 同时向简单和困难方向 | **平滑**，早期和晚期均有有效训练信号 |

## 在 AGENTGEN 中的角色

```
1. LLM 生成随机种子任务（零样本）
2. BI-EVOL 双向演化：
   - Easy-Evol → 简单版本任务
   - Hard-Evol → 困难版本任务
3. 两者共同加入任务集
```

## 关键优势

- 首个在 Agent 训练数据生成中引入双向进化的方法
- 生成平滑难度曲线，避免了训练早期无有效信号的问题
- 在 Llama-3.1-8B 上实现 10 倍以上性能提升

## 来源

- [[AGENTGEN]]

---

*最后更新：2026-04-20*
