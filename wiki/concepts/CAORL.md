---
title: CAORL
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/CATP-LLM.txt]
links:
  - [[CATP-LLM]]
  - [[Cost-Aware Tool Planning]]
  - [[Non-Sequential Planning]]
tags: [概念, 强化学习, 工具规划, 成本感知]
---

# CAORL / Cost-Aware Offline Reinforcement Learning

## 定义

CAORL（Cost-Aware Offline Reinforcement Learning）是 CATP-LLM 提出的成本感知离线强化学习算法，基于 TPL 语言微调 LLM，在每个决策点感知规划质量和执行成本，以优化性能-成本的权衡。

## 核心机制

### 上下文增强（Context Augmentation）

CAORL 引入上下文增强机制，在 LLM 决策时注入输入数据对执行成本的影响信息。具体而言：
- 在规划过程中，将当前累计执行成本注入 LLM 的上下文
- 使 LLM 能够感知当前规划的成本状态
- 例如：当成本已过高时，选择更便宜的工具而非更强大的工具

### 专用奖励模型

CAORL 使用专用奖励模型，引导 LLM：
- **最大化规划性能**：任务完成质量
- **最小化执行成本**：执行时间和内存消耗

### 细粒度感知

与粗粒度 RL 方法（如 TRICE、RLTF）相比，CAORL 的关键区别在于：
- **粗粒度 RL**：仅在规划执行完成后接收反馈（稀疏奖励）
- **CAORL**：在每个决策点（每添加一个工具时）都能感知规划质量

## 在 CATP-LLM 中的位置

```
CATP-LLM
├── TPL（工具规划语言）
│   └── 将规划编码为 token 序列
└── CAORL（成本感知离线 RL）
    ├── 上下文增强（成本感知）
    ├── 专用奖励模型（性能+成本权衡）
    └── 细粒度决策反馈（每步感知）
```

## 关键指标

- 顺序规划 QoP 提升：1.02x-1.41x（2%-41%）
- 非顺序规划 QoP 提升：1.92x-5.99x（92%-499%）
- Llama2-7B 超越 GPT-4 在 QoP 指标上

## 来源

- [[CATP-LLM]]

---

*最后更新：2026-04-20*
