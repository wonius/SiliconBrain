---
title: Tool-Retrieval / 工具检索
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ToolCaller_tool_usage_2406.12276.pdf]]'
- '[[raw/papers/ToolRAG_tool_usage_2510.11536.pdf]]'
links:
- '[[Tool-Use]]'
- '[[ToolRAG]]'
- '[[CODENAV]]'
- '[[Retrieval-Augmented]]'
tags:
- concept
- tool-use
- retrieval
- rag
---
# Tool-Retrieval / 工具检索

## 定义
Tool-Retrieval 是解决大规模工具选择问题的技术方案，通过检索机制从候选工具库中动态获取与当前任务相关的工具子集，避免上下文窗口溢出。

## 核心动机
当可用工具数量超过 LLM 上下文窗口容量时，无法将所有工具描述同时输入。需要：
1. **实时检索**：根据任务描述找到相关工具
2. **动态组合**：支持灵活的工具组合
3. **成本控制**：减少不必要的工具调用

## 技术路径

### 1. 语义相似度检索
```python
query_embedding = encode(task_description)
tool_embeddings = encode(tool_descriptions)
relevant_tools = top_k(similarity(query_embedding, tool_embeddings))
```

### 2. 混合检索
- BM25 稀疏检索 + 密集向量检索
- 重排序 (Re-ranking) 精排

### 3. 层级检索
- 工具分类 → 子类检索
- 减少首轮候选集

## 应用场景

| 场景 | 解决方案 |
|---|---|
| API 平台（如 RapidAPI） | [[ToolRAG]] |
| 代码库工具 | [[CODENAV]] |
| 多领域工具集 | 领域自适应检索 |

## 与相关概念的关系

- **Tool-Retrieval** vs **Tool-RAG**：Tool-RAG 是 Tool-Retrieval 的一种实现
- **Tool-Retrieval** vs **Code-Retrieval**：检索对象不同（工具描述 vs 源码片段）

## 相关页面
- [[Tool-Use]]
- [[ToolRAG]]
- [[CODENAV]]
- [[Retrieval-Augmented]]
