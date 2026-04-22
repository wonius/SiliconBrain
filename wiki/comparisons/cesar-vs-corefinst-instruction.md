---
title: CESAR vs CorefInst (Instruction-Centric Methods)
type: comparison
comparisons:
  - "CESAR"
  - "CorefInst"
comparisons_type: "mutual"
created: 2026-04-17
updated: 2026-04-17
sources:
- '[[raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]]'
- '[[raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]]'
links:
- '[[entities/CESAR]]'
- '[[entities/CorefInst]]'
- '[[Instruction-Tuning]]'
- '[[Compositional-Tasks]]'
- '[[Coreference-Resolution]]'
- '[[Zero-Mention]]'
- '[[entities/CESAR]]'
- '[[entities/CorefInst]]'
tags:
- comparison
- instruction-tuning
- dialog
- nlp
---
# CESAR vs CorefInst（指令中心方法对比）

## 对比结论
两者都通过“指令接口重构”提升任务表现，但目标空间不同：  
- [[CESAR]] 面向多轮对话的复合约束生成。  
- [[CorefInst]] 面向多语言共指（含零形提及）的结构化理解。

## 关键维度

| 维度 | CESAR | CorefInst |
|---|---|---|
| 任务类型 | 对话生成与指令遵循 | 多语言共指消解 |
| 主要方法 | 自动组合指令与任务映射 | 多套指令模板 + LLM 评估 |
| 代表收益 | 扩展到 InstructDial++ 大规模复合任务 | 在 CorefUD 上超越强基线 |
| 迁移潜力 | 对复杂交互型任务友好 | 对结构化 NLP 任务友好 |
| 主要风险 | 组合空间爆炸与评测复杂度 | 跨语言一致性与零形提及误差 |

## 相关页面
- [[CESAR]]
- [[CorefInst]]
- [[Instruction-Tuning]]
- [[Compositional-Tasks]]
- [[Coreference-Resolution]]
