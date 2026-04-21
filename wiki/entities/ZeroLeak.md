---
title: ZeroLeak / 零泄漏
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]'
links:
- '[[LLM-Agent-Security]]'
- '[[MicroWalk]]'
- '[[Spectre]]'
- '[[Side-Channel]]'
tags:
- security
- llm
- vulnerability-repair
---
# ZeroLeak / 零泄漏

## 概述 / Overview

ZeroLeak 是首个利用 LLM (GPT-4、PaLM-2、LLaMA 等) 自动修复微架构侧信道漏洞的综合研究框架。该框架证明了 LLM 在安全关键代码生成领域的巨大潜力。

## 核心成果 / Key Results

| LLM | 修复率 | 相对成本 |
|-----|--------|----------|
| GPT-4 | 97% | $1.34/33 leaks |
| GPT-3.5 | 62% | 19x lower cost |
| PaLM-2 | 56% | - |
| LLaMA2 | 35% | - |

## 工具链 / Toolchain

ZeroLeak 构建了完整的自动化流程：

1. **MicroWalk**: 检测二进制文件泄漏
2. **Pitchfork/Spectector/KLEESpectre**: Spectre 检测
3. **LLM**: 自动生成安全补丁

## 研究意义 / Significance

- 首次系统证明 LLM 可用于安全关键代码生成
- 实现了 cents/leak 级别的修复成本
- 为自动化代码安全修复开辟新方向

## 相关实体 / Related Entities

- **[[MicroWalk]]**: 侧信道分析工具
- **[[Spectre]]**: 微架构漏洞
- **[[LLM-Agent-Security]]**: LLM 安全概念

## 来源 / Sources

- [[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
