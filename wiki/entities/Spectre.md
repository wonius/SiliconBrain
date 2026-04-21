---
title: Spectre /幽灵漏洞
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]'
links:
- '[[Side-Channel]]'
- '[[MicroWalk]]'
- '[[entities/ZeroLeak]]'
tags:
- security
- vulnerability
- microarchitecture
---
# Spectre / 幽灵漏洞

## 概述 / Overview

Spectre 是一种影响现代处理器的微架构侧信道漏洞家族，于 2018 年被披露。与 Meltdown 并称为 "幽灵/熔断" 漏洞，对整个行业产生深远影响。

## 漏洞类型 / Variant Types

### Spectre v1 (边界检查绕过)

- 条件分支预测训练
- 可通过 speculatively access 越界内存

### Spectre v2 (分支目标注入)

- 间接分支预测器 poisoning
- 需要 Spectre gadget

### 其他变体

- Spectre v3a ( speculative store bypass)
- Spectre v4 ( store buffer bypass)
- SpectreRSB ( Return Stack Buffer)

## 侧信道机制

利用处理器推测执行特性，通过时间差异推断敏感数据。

## 与 ZeroLeak 的关系

ZeroLeak 框架使用 Pitchfork、Spectector、KLEESpectre 等工具检测代码中的 Spectre gadgets，并利用 LLM 自动生成修复补丁。

## 相关实体 / Related Entities

- **[[ZeroLeak]]**: 自动化安全修复框架
- **[[MicroWalk]]**: 侧信道分析工具
- **[[Side-Channel]]**: 侧信道攻击类型

## 来源 / Sources

- [[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
