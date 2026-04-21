---
title: TOOLRET-Benchmark / 工具检索基准
type: entity
created: 2026-04-21
updated: 2026-04-21
sources:
- '[raw/papers/extracted/WebAgent-tool.txt]'
links:
- '[[Tool-Retrieval]]'
- '[[IR-Models]]'
- '[[ToolRet]]'
tags:
- 实体
- 基准评测
- 工具检索
- IR模型
---

# TOOLRET-Benchmark / 工具检索基准

## 定义

TOOLRET 是一个用于评估检索模型工具检索能力的大规模基准，包含 7.6K 检索任务和 43K 工具语料库。

## 基准设计

| 指标 | 数值 |
|------|------|
| 检索任务数 | 7.6K |
| 工具语料库 | 43K |
| 数据来源 | AI会议工具使用智能体基准、AppBench、ToolLens、HuggingFace |

## 评估设置

- 五种 IR 模型类型
- 多种实验设置
- 标准化检索任务格式

## 核心发现

即使在传统 IR 基准表现优秀的检索模型（如 NV-embedd-v1），在 TOOLRET 上 nDCG@10 仅 33.83，揭示了：
1. 术语重叠低
2. 任务转移问题

## 相关页面

- [[Tool-Retrieval]] - 工具检索概念
- [[IR-Models]] - 信息检索模型
- [[ToolRet]] - TOOLRET 论文

---

*最后更新：2026-04-21*