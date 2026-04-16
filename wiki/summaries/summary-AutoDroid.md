---
title: "AutoDroid: LLM-powered Task Automation in Android"
type: summary
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/AutoDroid_query_understanding_2308.15272.pdf]
links: [[Mobile-Task-Automation], [LLM-Agent], [Memory-Augmented-Planning]]
tags: [mobile_automation,task_automation,LLM_agent,Android,memory_augmented]
---

# AutoDroid: LLM-powered Task Automation in Android

## 源信息

| 字段 | 内容 |
|------|------|
| 文件名 | AutoDroid_query_understanding_2308.15272.pdf |
| 类型 | 学术论文 / Academic Paper |
| 来源 | arXiv:2308.15272v4 [cs.AI], ACM MobiCom 2024 |
| 作者 | Hao Wen, Yuanchun Li, Guohong Liu, Shanhui Zhao, Tao Yu, Toby Jia-Jun Li, Shiqi Jiang, Yunhao Liu, Yaqin Zhang, Yunxin Liu |
| 机构 | Tsinghua University, University of Notre Dame, Microsoft Research |
| 发布日期 | 2024-03 |

## 一句话总结

AutoDroid 是一个利用 LLM 和动态应用分析实现任意 Android 应用任务自动化的系统，通过功能性感知 UI 表示、探索性记忆注入和多粒度查询优化三项关键技术，在 158 个常见任务上实现了 90.9% 的动作准确率和 71.3% 的任务成功率。

## 核心观点

### 1. 移动任务自动化的现状

**定义**：移动任务自动化旨在通过语音实现免提用户交互与智能手机交互。输入是自然语言描述的任务，输出是可执行在智能手机上完成任务的 UI 动作序列。

**现有方法的问题**：

| 方法 | 问题 |
|------|------|
| 开发者导向 | 需要大量开发工作为每个新任务配置 |
| 演示导向 | 需要大规模人工演示 |
| 学习导向 | 需要定义明确的奖励函数 |

**核心瓶颈**：由于缺乏可扩展性，即使在最流行的应用中，目前也只支持很少的自动化任务。

### 2. AutoDroid 的关键洞察

**核心思想**：将 LLM 的常识知识与应用的领域特定知识通过自动化动态分析相结合，使系统能够处理任意未见过的任务而无需人工努力。

**三大技术挑战**：

| 挑战 | 问题 | 解决方案 |
|------|------|---------|
| GUI 表示 | LLM 无法直接处理 GUI；UI 信息冗长（约 40k tokens） | 功能感知 UI 表示方法 |
| 知识整合 | LLM 缺乏应用特定知识和经验 | 探索性记忆注入 |
| 成本优化 | LLM 查询成本高 | 多粒度查询优化 |

### 3. 系统架构

#### 3.1 离线阶段

**UI 关系探索**：
1. 随机探索器：通过随机点击探索应用
2. UI 转换图 (UTG)：记录 UI 状态转换
3. 记忆生成器：从 UTG 提取任务知识

**模拟任务合成**：基于探索结果生成模拟任务-动作对，增强记忆。

#### 3.2 在线阶段

1. **知识增强器**：基于任务、UI 状态描述和记忆生成提示
2. **提示生成器**：整合任务、UI 状态和应用记忆
3. **隐私过滤器**：替换提示中的敏感信息
4. **动作执行器**：解析、执行和验证动作

## 关键结论

### 结论 1：任务完成性能

| 指标 | 数值 | 说明 |
|------|------|------|
| 动作准确率 | 90.9% | 每个动作的选择准确率 |
| 任务成功率 | 71.3% | 完整任务完成率 |

### 结论 2：与基线对比

| 对比项 | 改进幅度 |
|--------|---------|
| 任务完成率提升 | 36.4% - 39.7% |
| LLM 查询成本降低 | 51.7% |

## 相关页面

- [[Mobile-Task-Automation]] - 移动任务自动化
- [[LLM-Agent]] - LLM Agent 概念
- [[Memory-Augmented-Planning]] - 记忆增强规划
