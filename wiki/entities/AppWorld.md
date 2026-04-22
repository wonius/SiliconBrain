---
title: AppWorld
type: entity
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/ACON.txt]
links:
  - [[ACON]]
  - [[上下文压缩]]
tags: [实体, 评估基准, LLM-Agent]
---

# AppWorld

## 定义与概述

AppWorld 是一个要求 15+ 交互步骤的多步 Agent 评估基准，用于测试 LLM Agent 在真实应用场景（邮件管理、日历、办公软件等）中的长时域规划和执行能力。在 ACON 论文中被用于验证上下文压缩的有效性。

## 在 ACON 中的角色

ACON 在 AppWorld 上测试上下文压缩效果：
- **无压缩基线**：GPT-4.1 在 AppWorld 上的 baseline 性能
- **ACON 压缩**：峰值 token 减少 26%，同时准确率保持或提升
- **蒸馏小模型**：Qwen3-14B 蒸馏后 AppWorld +32%

## 关键特征

- 需要 15+ 交互步骤（长时域任务）
- 异构工具和状态管理
- 真实生产力场景

## 来源

- [[ACON]]

---

*最后更新：2026-04-20*
