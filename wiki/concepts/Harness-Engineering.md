---
title: Harness Engineering
description: 通过将团队规范编码为可验证的规则和脚本，让 Agent 在执行过程中自我验证的工程方法论
type: concept
created: 2026-04-18
updated: 2026-04-18
sources: [wiki/summaries/Qoder-工程实践-Harness-Engineering-指南.md]
links:
  - "[[Agent编排]]"
  - "[[验证机制]]"
  - "[[上下文管理]]"
tags: [概念, Agent工程, 质量保障]
---

# Harness Engineering

## 定义

Harness Engineering 是一种让 Agent 可靠产出的工程方法论，核心思想是：**与其教 Agent 怎么做，不如让它自己验证做得对不对**。

类比：仓库是 Agent 的操作系统，就像 CPU 没有操作系统是一块高速芯片，LLM 不知道你的 internal/types/ 不能 import internal/config/，Harness 就是给 Agent 装的"操作系统"。

## 核心原则

1. **仓库是唯一的事实来源**：Aone 里的讨论、钉钉会议上的口头约定、架构师脑子里的蓝图，对 Agent 来说都不存在。不在仓库里，Agent 就看不见。

2. **AGENTS.md 是地图不是手册**：控制在 ~100 行，只做索引和指路，详细内容放在 docs/ 目录里按需加载。

3. **约束的粒度**：Harness 不规定"你必须用这个设计模式"，它只管架构边界——高层可以 import 低层，反过来不行。

4. **人的角色转变**：从"写出正确的代码"变成"设计出让 Agent 能可靠产出正确代码的环境"。

## 验证机制

| 类型 | 说明 |
|------|------|
| lint-deps | 层级依赖检查，core/ 不能 import ui/ |
| lint-quality | 质量规则检查，禁止 console.log、单文件不超过 500 行 |
| verify | 端到端功能验证，不是"函数返回值对不对"而是"用户执行这个操作，最终结果对不对" |

## 协调者-执行者架构

核心原则：**中等复杂度以上的任务，协调者绝不写代码**。

- 协调者（Coordinator）：只管规划、委派、汇总，一行代码都不碰
- 执行者（子代理）：每次从干净上下文开始，精确 prompt，干完就释放

## 自我进化

Harness 能从 Agent 的失败中学习：
- 验证失败被结构化保存到 harness/trace/failures/
- Critic 脚本分析模式找出根因
- Refiner 更新规则

## 相关概念

- [[Agent编排]] - 协调者-执行者分离的子代理架构
- [[验证机制]] - 分层验证体系
- [[上下文管理]] - 与 Harness 的关系

## 来源

- [[Qoder 工程实践：Harness Engineering 指南]] - 主要参考

---

*最后更新：2026-04-18*