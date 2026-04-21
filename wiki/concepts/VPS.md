---
title: VPS
description: Virtual Private Server，用于长期在线运行服务/智能体；在自托管 Agent 语境下提供 7x24 在线与可控运行环境
type: concept
created: 2026-04-20
updated: 2026-04-20
sources:
  - "[[在VPS上自托管Hermes Agent]]"
links:
  - "[[Hermes-Agent]]"
  - "[[systemd]]"
  - "[[安全加固]]"
tags:
  - 概念
  - 运维
  - 自托管
---

# VPS

## 定义

VPS（Virtual Private Server）是提供公网可访问、可长期在线运行的虚拟服务器。

在自托管智能体语境下，它的价值主要来自：
- 7x24 在线（笔记本合盖/休眠问题被消除）
- 可控的网络与权限边界（非 root 用户、iptables/UFW 等）
- 可持久化运行（systemd）

## 来源

- [[在VPS上自托管Hermes Agent]]

---

*最后更新：2026-04-20*
