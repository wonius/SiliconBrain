---
title: Intent-Classification / 意图分类
type: concept
created: 2026-04-21
updated: 2026-04-21
sources:
- '[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]'
links:
- '[[AgentReuse]]'
- '[[Slot-Filling]]'
- '[[Dialogue-System]]'
tags:
- 概念
- NLP
- 对话系统
- 意图识别
---

# Intent-Classification / 意图分类

## 定义

意图分类（Intent Classification）是自然语言处理中的核心任务，旨在将用户输入分类到预定义的意图类别中，如"查询"、"预订"、"播放"等。

## 在 AgentReuse 中的作用

AgentReuse 利用意图分类来解决请求相似性定义问题：

1. **类别内检索**：在统一意图类别内检索可复用计划
2. **减少搜索空间**：通过意图分类缩小检索范围
3. **语义差异利用**：利用不同请求间的语义差异识别关键参数

## 技术方法

| 方法 | 说明 |
|------|------|
| BERT-base-chinese | 中文意图分类常用模型 |
| 槽位填充 | 与意图分类联合进行参数识别 |
| 规则匹配 | 简单场景下的快速分类 |

## 与相关概念的关系

- **意图分类** vs **槽位填充**：两者通常联合进行
- **意图分类** vs **实体识别**：意图是话语目的，实体是话语中的具体信息

## 相关页面

- [[AgentReuse]] - 使用意图分类的计划复用框架
- [[Slot-Filling]] - 槽位填充

---

*最后更新：2026-04-21*
