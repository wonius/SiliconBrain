---
title: FAISS / Facebook AI 相似度搜索
type: entity
created: 2026-04-21
updated: 2026-04-21
sources:
- '[raw/papers/extracted/PlanReuse_planning_2512.21309.txt]'
links:
- '[[AgentReuse]]'
- '[[Embedding]]'
tags:
- 实体
- 工具库
- 向量检索
- Facebook
---

# FAISS / Facebook AI 相似度搜索

## 定义

FAISS（Facebook AI Similarity Search）是由 Meta（原 Facebook）开发的开源相似度搜索库，提供高效的向量相似度搜索和聚类功能，支持十亿级规模的搜索。

## 在 AgentReuse 中的应用

AgentReuse 使用 FAISS 的 IndexFlatIP 索引进行高效的相似度搜索：
- 将用户请求向量化后存入 FAISS 索引
- 在意图类别内进行相似度检索
- 支持毫秒级的相似请求查找

## 核心特性

| 特性 | 说明 |
|------|------|
| 索引类型 | IndexFlatIP, IndexIVF, IndexHNSW 等多种 |
| 规模支持 | 十亿级向量 |
| 相似度度量 | 内积、余弦相似度等 |
| 部署选项 | CPU/GPU 支持 |

## 相关页面

- [[AgentReuse]] - 计划复用框架，使用 FAISS 进行相似度搜索

---

*最后更新：2026-04-21*
