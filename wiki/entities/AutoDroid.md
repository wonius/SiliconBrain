---
title: AutoDroid
type: entity
created: 2026-04-17
updated: 2026-04-21
sources:
- '[[raw/papers/extracted/AutoDroid.txt]]'
links:
- '[[Mobile-Task-Automation]]'
- '[[Memory-Augmented-Planning]]'
- '[[UI-Representation]]'
- '[[LLM-Agent-Planning]]'
tags:
- entity
- system
- mobile-automation
---

# AutoDroid / LLM驱动的Android任务自动化

## 基本信息 / Basic Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **英文名 / English Name** | AutoDroid |
| **类型 / Type** | 系统 / System |
| **领域 / Domain** | 移动端任务自动化 / Mobile Task Automation |
| **来源 / Source** | 清华大学 AIR 实验室、Notre Dame、Microsoft Research |
| **发表 / Publication** | ACM MobiCom 2024 |

## 定义与概述 / Definition & Overview

AutoDroid 是首个 LLM 驱动的 Android 任务自动化系统，通过功能感知 UI 表示、探索式记忆注入和多粒度查询优化三大组件，在无需人工配置 intent 的情况下实现跨应用任务自动化。

## 核心机制 / Core Mechanisms

### 三层优化架构 / Three-Layer Architecture

1. **UI 表示层（UI Representation）**
   - 将 GUI 状态和动作转换为包含丰富结构化信息的文本格式
   - 帮助 LLM 理解界面并做出精确交互决策

2. **知识整合层（Memory Injection）**
   - 随机探索目标应用并提取 UI 转换图
   - LLM 分析转换图，将原始信息转换为任务完成知识
   - 通过注入预见的操作到提示中增强规划

3. **成本优化层（Query Optimization）**
   - 基于应用知识的多粒度查询策略
   - 降低 LLM 查询成本

## 性能表现 / Performance

| 指标 | 数值 | 对比 |
|------|------|------|
| 动作准确率 | **90.9%** | 超越 GPT-4 powered 基线 +36.4% |
| 任务成功率 | **71.3%** | 超越 GPT-4 powered 基线 +39.7% |
| 测试任务数 | 158 | 来自 13 个开源应用 |
| 关键发现 | 性能提升来自 UI 表示 + 记忆注入协同，非单一模块 |

## 重要关联 / Important Relationships

### 相关概念 / Related Concepts

| 关联概念 | 关系 | 说明 |
|---|---|---|
| [[Mobile-Task-Automation]] | 领域 | 移动端任务自动化 |
| [[Memory-Augmented-Planning]] | 技术 | 探索式记忆注入机制 |
| [[UI-Representation]] | 技术 | 功能感知 UI 表示方法 |

## 来源依据 / Sources

| 源文件 | 具体引用 |
|--------|----------|
| [[raw/papers/extracted/AutoDroid.txt]] | 论文全文，PyMuPDF 提取 |

---

*最后更新 / Last Updated：2026-04-21*
*本页面由 LLM 自动维护 / Auto-maintained by LLM*
