---
title: 在VPS上自托管Hermes Agent - 摘要
type: summary
created: 2026-04-20
updated: 2026-04-20
sources:
  - "[[raw/articles/在VPS上自托管Hermes Agent.md]]"
links:
  - "[[Hermes-Agent]]"
  - "[[自托管]]"
  - "[[供应商锁定]]"
  - "[[定时任务]]"
  - "[[上下文管理]]"
  - "[[安全加固]]"
  - "[[systemd]]"
  - "[[VPS]]"
tags:
  - 摘要
  - 自托管
  - Agent
  - 运维
  - VPS
---

# 在VPS上自托管Hermes Agent 摘要 / Self-host Hermes Agent on VPS Summary

## 源信息 / Source Information

| 字段 / Field | 内容 / Content |
|-------------|----------------|
| **文件名 / Filename** | 在VPS上自托管Hermes Agent.md |
| **类型 / Type** | 教程/指南 |
| **来源 / Origin** | Virtua.Cloud |
| **作者 / Author** | Virtua.Cloud |
| **发布日期 / Published Date** | 2026-03-19 |
| **处理日期 / Processed Date** | 2026-04-20 |
| **原始路径 / Raw Path** | [[raw/articles/在VPS上自托管Hermes Agent.md]] |

## 一句话总结 / One-Sentence Summary

这篇指南把 Hermes Agent 当作“长期在线的个人智能体”来部署：通过非 root 用户隔离 + UFW 入站最小化 + approval 模式 + Telegram 网关 + systemd 常驻，获得可持续运行、可迁移、抗供应商锁定的自托管 Agent。

## 核心观点 / Core Arguments

### 观点一：为什么要自托管（供应商锁定的反面教材）

文章用 2026-04-04 Anthropic 切断第三方智能体访问订阅（Claude Pro/Max）的事件说明：
- 把工作流押在单一供应商平台上，一次策略变化就会“归零”
- 只剩按 token API（重度用户可能贵 10x）、买企业套餐、或迁移到官方产品等选择

自托管的价值：
- 记忆/技能/会话都留在你自己的服务器上
- LLM 提供商可替换（支持 15+ 推理后端），降低迁移成本

### 观点二：VPS 相比笔记本的三点收益

- 7x24 在线（合盖不休眠）
- 手机随时通过消息网关交互（16 个平台）
- 状态/记忆跨会话持久化

### 观点三：最小可用部署步骤（从“能跑”到“能长期跑”）

1) 创建非 root 用户（隔离）
2) 配置 UFW：默认拒绝入站，仅放行 SSH（网关多为出站连接）
3) 安装 Hermes（推荐先审计安装脚本；或使用一键脚本）
4) 配置 LLM 提供商（OpenRouter/Nous Portal/OpenAI兼容端点）
5) 开启 approval_mode（服务器上建议 ask）
6) 配置 Telegram（token + allowed users 白名单）
7) 用 systemd user service 常驻网关（断开 SSH 也不掉）

### 观点四：安全护栏不是装饰品（这类 Agent 天生高危）

文章给出的“默认应启用”的护栏：
- 非 root 用户运行
- UFW 最小化入站
- .env 权限 600
- TELEGRAM_ALLOWED_USERS 白名单
- approval_mode: ask

以及额外建议：
- 定期审查智能体学习到的 skills（把它当服务器上将执行的代码审计）
- 监控 systemd/journal 日志排查异常

### 观点五：可恢复性（备份/导入）是“生产级”的分水岭

v0.9.0 起 Hermes 内置：
- `hermes backup`：对 `~/.hermes/` 做快照
- `hermes import <backup>`：迁移/恢复

并给出每天 cron 备份示例（但也提醒：同机备份无法防磁盘故障，最好异地）。

## 关键结论 / Key Conclusions

| 结论 / Conclusion | 重要性 / Importance | 来源依据 / Basis |
|-----------------|---------------------|-----------------|
| 自托管的核心收益不是“省钱”，而是把记忆/技能/会话从供应商平台中解耦，实现可迁移 | 高 | 断供事件 + 多后端支持论证 |
| systemd 常驻 + approval ask + 白名单，是“能长期跑”的最小安全底座 | 高 | 安装/安全章节与配置步骤 |
| 备份/导入把智能体从“实验”拉到“可恢复系统”层级 | 高 | v0.9.0 backup/import 部分 |

## 来源依据 / Sources

- [[raw/articles/在VPS上自托管Hermes Agent.md]] - 主要来源

## 相关页面 / Related Pages

- [[Hermes-Agent]] - Hermes Agent 概念
- [[定时任务]] - cron / systemd / 任务常驻与调度
- [[上下文管理]] - 长期运行时的上下文与记忆治理

---

*摘要生成时间 / Summary Generated：2026-04-20*
*处理者 / Processed by：LLM*
