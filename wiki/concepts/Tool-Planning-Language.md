---
title: Tool Planning Language
type: concept
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/CATP-LLM.txt]
links:
  - [[CATP-LLM]]
  - [[CAORL]]
  - [[Non-Sequential Planning]]
tags: [概念, 工具调用, 工具规划, 编码]
---

# Tool Planning Language / TPL 工具规划语言

## 定义

Tool Planning Language（TPL）是 CATP-LLM 提出的工具规划表示语言，将工具和依赖建模为可训练的 token，将任意结构（包含非顺序分支）的工具规划编码为 token 序列，使 LLM 通过预测 token 序列即可生成多样化工具规划。

## 核心设计

### Anything as Token

将工具 `[T] = {[t1], [t2], ...}` 和依赖 `hDi = {hd1i, hd2i, ...}` 建模为 token：
- 每个 token 对应一个可训练的嵌入向量
- 新工具/依赖通过添加新 token 即可扩展
- 支持大规模工具集（通过 token 化实现）

### Plan as Sequence

将任意工具规划（DAG 结构）编码为 token 序列：

**顺序规划示例**：`[tool_A] → [tool_B] → [tool_C]`

**非顺序规划示例**：`[tool_A] [tool_B]` → `[hdependency_1i] [tool_C]`

### Special Tokens

用特殊 token 标注规划的结构信息（并行分支、依赖关系等），帮助 LLM 生成复杂拓扑结构的规划。

## 与现有方法的对比

| 方法 | 表示方式 | 非顺序规划支持 | 局限性 |
|------|---------|-------------|--------|
| HuggingGPT | JSON 格式 + 自然语言演示 | 有限 | LLM 难以理解非线性 JSON |
| ControlLLM | JSON-like 格式 | 有限 | 同上 |
| **TPL（CATP-LLM）** | **Token 序列** | **原生支持** | 可训练嵌入，适合并行 |
| ToolkenGPT | 工具 token | 不支持依赖 | 仅支持顺序规划 |

## 为什么自然语言不足以表达非顺序规划

1. LLM 在理解和生成逻辑非线性内容时存在困难（已有研究证明）
2. 自然语言描述非线性依赖关系冗长且容易歧义
3. Token 序列提供了一种 LLM 原生理解的结构化表示

## 来源

- [[CATP-LLM]]

---

*最后更新：2026-04-20*
