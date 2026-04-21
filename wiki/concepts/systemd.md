---
title: systemd
description: Linux 的系统与服务管理器；在自托管 Agent 中用于把网关/服务做成可重启、可开机自启的常驻进程
type: concept
created: 2026-04-20
updated: 2026-04-20
sources:
  - "[[在VPS上自托管Hermes Agent]]"
links:
  - "[[VPS]]"
  - "[[Hermes-Agent]]"
  - "[[安全加固]]"
tags:
  - 概念
  - 运维
  - Linux
---

# systemd

## 定义

systemd 是 Linux 常见的 init/system manager，用于管理服务的启动、停止、开机自启与崩溃重启。

在自托管智能体语境下，把 `hermes gateway` 这类长运行进程交给 systemd，可以获得：
- 断开 SSH 后仍运行
- 崩溃自动重启
- 统一日志（journalctl）

## 来源

- [[在VPS上自托管Hermes Agent]]

---

*最后更新：2026-04-20*
