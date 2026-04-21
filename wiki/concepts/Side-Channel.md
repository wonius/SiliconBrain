---
title: Side-Channel / 侧信道攻击
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]'
links:
- '[[Spectre]]'
- '[[MicroWalk]]'
- '[[LLM-Agent-Security]]'
tags:
- security
- side-channel
- cryptography
---
# Side-Channel / 侧信道攻击

## 概述 / Overview

侧信道攻击是一种通过观测系统物理实现特性（而非算法本身）获取敏感信息的攻击方法。常见侧信道包括时间、功耗、电磁辐射、声音等。

## 攻击类型 / Attack Types

### 时间攻击 (Timing Attacks)

- 利用操作时间差异推断密钥
- 经典案例：Manger's attack on RSA
- 非常量时间代码是主要漏洞

### 功耗分析 (Power Analysis)

- DPA (Differential Power Analysis)
- SPA (Simple Power Analysis)
- 通过功耗曲线推断加密密钥

### 电磁攻击 (EM Attacks)

- 近场电磁辐射分析
- 可在隔离环境下实施

## 微架构侧信道

### Spectre/Meltdown 家族

- 利用处理器推测执行
- 绕过内存隔离
- 影响所有现代处理器

### 防御方法

- 恒定时间编程
- 硬件隔离
- 编译器辅助防御

## 相关概念 / Related Concepts

- **[[Spectre]]**: 微架构漏洞
- **[[MicroWalk]]**: 分析工具
- **[[LLM-Agent-Security]]**: LLM 安全

## 来源 / Sources

- [[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
