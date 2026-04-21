---
title: Qoder 工程实践：Harness Engineering 指南 - 摘要
type: summary
created: 2026-04-18
updated: 2026-04-20
sources:
- '[[raw/articles/Qoder 工程实践：Harness Engineering 指南.md]]'
links:
- '[[Harness-Engineering]]'
- '[[Agent编排]]'
- '[[上下文管理]]'
- '[[验证机制]]'
- '[[Qoder]]'
tags:
- 摘要
- Agent工程
- 质量保障
---
# Qoder 工程实践：Harness Engineering 指南 摘要 / Harness Engineering Guide Summary

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | Qoder 工程实践：Harness Engineering 指南.md |
| **类型 / Type** | 文章 |
| **来源 / Origin** | 阿里云开发者 |
| **作者 / Author** | 泮圣伟 |
| **发布日期 / Published Date** | 2026-04-03 |
| **处理日期 / Processed Date** | 2026-04-18 |
| **原始路径 / Raw Path** | [[raw/articles/Qoder 工程实践：Harness Engineering 指南.md]] |

## 一句话总结 / One-Sentence Summary

Harness Engineering 的关键不是“写更多 prompt”，而是把团队规范变成**可执行的验证系统**：让 Agent 在每一次结构性动作前先做 pre-verify（能不能做），并在结束时走 build → lint → test → verify 的闭环，从而把可靠性从“模型直觉”转移到“机械化检查”。

## 核心观点 / Core Arguments

### 观点一：仓库是 Agent 的操作系统

CPU 没有操作系统就是一块高速芯片，LLM 不知道你的 internal/types/ 不能 import internal/config/。Harness 就是给 Agent 装的"操作系统"——**仓库是唯一的事实来源**，规范必须作为版本化的文件提交到 Git 才能被 Agent 看见。

核心原则：1）一切编码到仓库中；2）AGENTS.md 是地图不是手册（控制在 ~100 行）；3）用层级编号约束依赖方向（Layer 0 类型定义 → Layer 4+ HTTP handler）；4）人设计系统，Agent 在系统内执行。

### 观点二：把“验证”前移到动作之前（pre-verify_action）

本文的落地细节非常硬：不是“写完再跑 CI”，而是把验证前移到 Agent 的每一次结构性动作之前。

- **lint-deps（依赖方向）**：扫描 import 关系，检查跨层引用是否违规（Layer N 只能 import 更低层）。
- **lint-quality（质量门禁）**：例如单文件不超过 500 行、禁止 console.log/print、禁止硬编码品牌字符串等。

最关键的是 **pre-verify_action** 思路：
- 当你要“新建文件/移动文件/新增跨包 import”这类动作时，先问一句“这样做合法吗”。
- 因为层级违规如果在写完 50 行代码后才被抓到，往往要撤销+重组，消耗大量 tool call 和上下文预算。

另一个容易忽略的杠杆是：**错误信息本身就是教学**。好的报错要包含：
1) 哪条规则被违反
2) 为什么是问题
3) 可操作的修复建议（例如“把 config 依赖上移到更高层/改为参数传入”）

验证闭环建议顺序：build → lint-arch → test → verify（端到端功能验证）。

### 观点三：协调者不写代码

LLM 上下文窗口有限，Agent 执行长任务时信息被压缩，开始"忘记"架构决策。解法是**拆成两层**：协调者（Coordinator）只管规划、委派、汇总，一行代码都不碰；执行者（子代理）每次从干净上下文开始。子代理根据任务性质使用不同模型（Haiku 快速执行、Opus 深度推理、Flash 代码检索）。

交叉 review（用不同模型）能发现机械验证抓不到的逻辑合理性。检查点携带架构决策，任务中断后下一个 Agent 能从检查点恢复。

### 观点四：Critic → Refiner 闭环 + “轨迹编译”的棘轮

文章把 Harness 写成一个可自我进化系统：

- 失败被结构化保存到 `harness/trace/failures/`，供后续分析（而不是埋在聊天记录里）。
- **Critic** 负责“归因”：同类错误是否反复出现？根因是规则缺失、映射表漏包，还是报错信息太含糊？
- **Refiner** 负责“修补基础设施”：补齐层级映射、改写错误信息、补文档、加新规则。

三个记忆层（都服务于“下次更容易成功”）：
- 情景记忆：一次性坑点（例如平台/路径/符号链接差异）
- 程序记忆：成功 SOP（例如“加一个 API endpoint 的固定五步”）
- 失败记忆：为 Critic 的模式识别提供数据

最强的加速器是**轨迹编译（Trajectory Compilation）**：当同一类任务连续成功 ≥3 次且步骤高度一致，就把它“编译”为确定性脚本（例如 make add-endpoint）。
这形成棘轮效应：成功模式一旦被编译，就变成永久基础设施；Agent 的工作重心被释放去处理真正需要创造力的新问题。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 仓库是 Agent 的操作系统，规范必须版本化才能被看见 | 高 | OpenClaw/Harness 设计理念 |
| 中等复杂度以上任务，协调者绝不写代码 | 高 | 上下文窗口有限性的分析 |
| 好的报错信息本身就是一次教学，必须包含规则违反、原因、如何修 | 高 | lint 错误信息质量分析 |
| Harness 能从失败中学习，并通过 Critic → Refiner 把“软经验”固化为“硬规则”；进一步还能把成功轨迹编译为确定性脚本形成棘轮 | 中 | failures 结构化 + 轨迹编译段落 |

## 新增/更新的概念 / New/Updated Concepts

| 概念 / Concept | 类型 / Type | 状态 / Status | 说明 / Description |
|--------------|-----------|-------------|-------------------|
| [[Harness-Engineering]] | concept | 新增 | Agent 的操作系统，让 Agent 自我验证而非依赖 LLM 直觉 |
| [[验证机制]] | concept | 新增 | lint-deps、lint-quality、verify 的分层验证体系 |
| [[Agent编排]] | concept | 新增 | 协调者-执行者分离的子代理架构 |
| [[上下文管理]] | concept | 新增 | 协调者不写代码、子代理隔离执行的上下文保护 |

## 新增/更新的实体 / New/Updated Entities

| 实体 / Entity | 类型 / Type | 状态 / Status | 说明 / Description |
|------------|-----------|-------------|-------------------|
| [[泮圣伟]] | entity | 新增 | Harness Engineering 指南作者 |

## 关联的知识 / Related Knowledge

### 补充了现有知识 / Supplements Existing Knowledge

- **补充了** [[Agent架构设计]] 的工程落地视角
- **扩展了** [[上下文管理]] 的解决方案（协调者-执行者分离）

### 与现有知识的关系 / Relationship with Existing Knowledge

| 关系类型 / Relationship Type | 关联页面 / Related Page | 说明 / Description |
|---------------------------|---------------------|-------------------|
| 实践 / Practice | [[Agent架构设计]] | 四大决策在工程中的具体落地 |
| 扩展 / Extends | [[上下文工程]] | 从"如何管理"到"如何验证" |

## 对知识库的贡献 / Contribution to Knowledge Base

| 贡献类型 / Contribution Type | 具体内容 / Specific Content |
|---------------------------|---------------------------|
| 新增概念 / New Concepts | 新增 4 个（Harness Engineering、验证机制、Agent编排、上下文管理） |
| 新增实体 / New Entities | 新增 1 个实体（泮圣伟） |
| 深化理解 / Deepened Understanding | 提供 Agent 工程化的具体方法论和闭环反馈机制 |

## 可进一步探索的问题 / Further Exploration Questions

1. **轨迹编译的自动化边界**：哪些任务适合编译成脚本，哪些必须保留 Agent 模式？
2. **多模型交叉 review 的成本效益**：review 成本约编码成本 10-20%，如何权衡？
3. **Harness 的维护成本**：规则库随项目演进如何保持同步不过时？

## 摘录原文 / Notable Quotes

> 与其教 Agent 怎么做，不如让它自己验证做得对不对。靠代码、linter、测试来保证正确性，而不是靠 LLM 的"直觉"。
> — Harness Engineering 指南

> 中等复杂度以上的任务，协调者绝不写代码。
> — Harness Engineering 指南

> 竞争优势不再是 Prompt，而是 Trajectory。这些积累，换个模型复制不来。
> — Harness Engineering 指南

## 来源依据 / Sources

- [[raw/articles/Qoder 工程实践：Harness Engineering 指南.md]] - 主要来源

## 相关页面 / Related Pages

- [[Harness-Engineering]] - 核心概念
- [[Agent编排]] - 协调者-执行者架构
- [[验证机制]] - 分层验证体系
- [[Agent架构设计]] - 理论背景

---

*摘要生成时间 / Summary Generated：2026-04-18*
*处理者 / Processed by：LLM*
