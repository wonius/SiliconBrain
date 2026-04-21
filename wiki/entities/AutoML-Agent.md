---
title: AutoML-Agent
type: entity
created: 2026-04-21
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AutoML-Agent.txt]]'
links:
- '[[Multi-Agent]]'
- '[[AutoML]]'
- '[[Retrieval-Augmented-Planning]]'
- '[[Multi-Stage-Verification]]'
tags:
- entity
- framework
- automl
- multi-agent
---

# AutoML-Agent / 多智能体全流程AutoML框架

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | AutoML-Agent |
| **类型 / Type** | 框架 / Framework |
| **领域 / Domain** | 自动机器学习 / AutoML |
| **来源 / Source** | DeepAuto.ai, KAIST |
| **发表 / Publication** | ICML 2025 |

## 定义与概述 / Definition & Overview

AutoML-Agent 是首个覆盖从数据检索到模型部署全流程的多智能体 LLM 框架，通过检索增强规划策略和多阶段验证在 7 个下游任务上实现高成功率。

## 核心架构 / Core Architecture

### 多智能体协作体系

- **Manager Agent**：核心协调者，协调四个专门 Agent 并行执行子任务
- **Prompt Agent**：指令解析，提取 ML 相关需求
- **Data Agent**：数据处理，数据检索和预处理
- **Model Agent**：模型开发，模型选择和训练
- **Operation Agent**：操作执行，部署和验证

### 三大核心技术

1. **检索增强规划（Retrieval-Augmented Planning）**
   - 根据给定任务描述检索相关知识
   - 生成多个候选计划
   - 促进探索（exploration）

2. **角色特定分解（Role-Specific Decomposition）**
   - 使 LLM Agent 辨别步骤间的全局（流水线级）和局部（过程级）关系

3. **基于提示的执行（Prompting-Based Execution）**
   - 利用 LLM 的上下文学习能力
   - 无需额外训练即可增强搜索效率

## 性能表现 / Performance

| 指标 | 数值 |
|------|------|
| 下游任务 | 7 |
| 数据集 | 14 |
| 框架类型 | 首个端到端全流程 AutoML |

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[Multi-Agent]] | 技术 | 多智能体协作架构 |
| [[AutoML]] | 领域 | 自动机器学习 |
| [[Retrieval-Augmented-Planning]] | 技术 | 检索增强规划策略 |
| [[Multi-Stage-Verification]] | 技术 | 多阶段验证机制 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/extracted/AutoML-Agent.txt]] | 论文全文，PyMuPDF 提取 |

---

*最后更新 / Last Updated：2026-04-21*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
