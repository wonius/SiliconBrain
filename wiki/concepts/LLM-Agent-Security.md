---
title: LLM-Agent-Security / LLM智能体安全
type: concept
created: 2026-04-18
updated: 2026-04-18
sources:
- '[[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]'
links:
- '[[Tool-Use]]'
- '[[Code-Generation]]'
- '[[Side-Channel]]'
tags:
- security
- llm-agent
- vulnerability
---
# LLM-Agent-Security / LLM智能体安全

## 概述 / Overview

LLM-Agent-Security 是研究 LLM Agent 在安全关键场景中应用的概念，涵盖工具使用安全、代码生成安全、提示注入防御等维度。主要挑战包括：

- 工具调用可能引入安全漏洞
- LLM 生成的代码可能存在缺陷
- 恶意提示可能导致越权操作

## 核心问题 / Core Issues

### 工具使用安全

- 工具注册和调用验证
- 权限控制和最小特权原则
- 工具输出安全性检查

### 代码生成安全

- 敏感信息泄露防护
- 密码学和侧信道漏洞
- 自动化安全补丁生成

### 侧信道防护

- 非常量时间代码检测
- Spectre/Meltdown 类漏洞
- 微架构侧信道攻击

## 相关概念 / Related Concepts

- **[[Tool-Use]]**: 工具使用框架
- **[[Code-Generation]]**: 代码生成
- **[[Side-Channel]]**: 侧信道攻击

## 来源 / Sources

- [[raw/papers/ZeroLeak_tool_usage_2308.13062.pdf]]
---

*此页面由 SiliconBrain Wiki System 自动生成*
