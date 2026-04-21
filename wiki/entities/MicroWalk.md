---
title: MicroWalk / 微步分析
type: entity
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]'
links:
- '[[entities/ZeroLeak]]'
- '[[Spectre]]'
- '[[Side-Channel]]'
tags:
- security
- side-channel
- analysis-tool
---
# MicroWalk / 微步分析

## 概述 / Overview

MicroWalk 是一种动态侧信道分析工具，用于检测二进制文件中的信息泄漏问题。在 ZeroLeak 框架中，MicroWalk 负责发现和定位潜在侧信道泄漏点。

## 核心功能 / Core Features

### 动态二进制定分析

- 在运行时监控内存访问模式
- 检测非常量时间代码
- 识别信息泄漏路径

### 泄漏点定位

- 精确定位泄漏源头
- 提供修复建议
- 量化泄漏严重程度

## 在 ZeroLeak 中的应用

MicroWalk 与其他工具（Pitchfork、Spectector、KLEESpectre）配合，形成完整的检测-修复闭环：

1. MicroWalk 检测泄漏点
2. LLM 生成修复补丁
3. 验证修复效果

## 相关实体 / Related Entities

- **[[ZeroLeak]]**: 自动化安全修复框架
- **[[Spectre]]**: 微架构漏洞家族
- **[[Side-Channel]]**: 侧信道攻击类型

## 来源 / Sources

- [[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
