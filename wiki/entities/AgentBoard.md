---
title: AgentBoard / AgentBoard 评估基准
type: entity
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/AGENTGEN_planning_2408.00764.pdf]
links: [[AGENTGEN], [LLM-Agent], [Planning-Task], [Success-Rate], [Progress-Rate]]
tags: [evaluation,benchmark,planning,LLM_agent]
---

# AgentBoard / AgentBoard 评估基准

## 基本信息

| 字段 | 内容 |
|------|------|
| 类型 | 评估基准 / Evaluation Benchmark |
| 领域 | LLM Agent 规划能力评估 |
| 相关论文 | [[summary-AGENTGEN]] |
| 提出时间 | 2024 |

## 评估任务

### 域内任务 (In-Domain Tasks)

基于 PDDL 实现的规划任务：

| 任务 | 描述 | 示例 |
|------|------|------|
| Blocksworld | 积木世界 - 通过移动积木达到目标配置 | 将 A 放在 B 上 |
| Gripper | 抓取世界 - 在不同房间之间移动物体 | 将球从 Room1 移到 Room2 |
| Tyreworld | 轮胎世界 - 模拟更换汽车轮胎 | 移除破胎，更换新胎 |
| Barman | 调酒师 - 模拟混合鸡尾酒 | 正确混合配料 |

### 域外任务 (Out-of-Domain Tasks)

使用其他编程语言实现的规划任务：

| 任务 | 描述 | 环境类型 |
|------|------|---------|
| Alfworld | 日常家居任务 | 文本冒险游戏 |
| BabyAI | 自然语言指令执行 | 网格世界 |
| Jericho | 交互式小说游戏 | 文本命令 |

## 评估指标

### Success Rate (SR) / 成功率

完成完整任务的比率。rt = 1 当且仅当进步率达到 1。

### Progress Rate (PR) / 进步率

衡量与目标状态相似度的指标，范围 [0, 1]：

```
rt = f(st, g) → [0, 1]
```

- r0 = 0：初始状态
- rt = 1：达到目标状态

## 相关页面

- [[summary-AGENTGEN]] - 详细介绍
- [[LLM-Agent]] - LLM Agent 概念
- [[Success-Rate]] - 成功率指标
- [[Progress-Rate]] - 进步率指标
