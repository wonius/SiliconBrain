---
title: OfficeBench
type: entity
created: 2026-04-20
updated: 2026-04-20
sources: [raw/papers/extracted/ACON.txt]
links:
  - [[ACON]]
  - [[上下文压缩]]
tags: [实体, 评估基准, LLM-Agent]
---

# OfficeBench

## 定义与概述

OfficeBench 是一个办公场景的多步 Agent 评估基准，测试 LLM Agent 在文档处理、邮件管理、工作流自动化等办公软件场景中的长时域规划和执行能力。在 ACON 论文中用于验证上下文压缩在不同场景的泛化性。

## 在 ACON 中的角色

ACON 在 OfficeBench 上测试上下文压缩效果：
- **峰值 token 减少**：24%
- **蒸馏后性能**：小模型蒸馏后提升 +20%

## 来源

- [[ACON]]

---

*最后更新：2026-04-20*
