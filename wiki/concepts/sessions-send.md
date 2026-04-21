---
title: sessions_send
description: OpenClaw Agent间异步通信接口
type: concept
created: 2026-04-18
updated: 2026-04-19
aliases:
  - sessions_send
  - sessions-send
sources: [wiki/summaries/用OpenClaw构建跨境电商多Agent流水线.md]
links:
  - "[[OpenClaw]]"
  - "[[Multi-Agent]]"
tags: [概念, OpenClaw, 通信机制]
---

# sessions_send

## 定义

sessions_send 是 OpenClaw 框架中 Agent 之间通信的唯一数据总线接口。

## 工作机制

当大总管收到人类指令时：
1. 将指令拆解为多个子任务
2. 通过 sessions_send 将每个子任务发送到对应Agent的Session
3. 接收方Agent在独立Session上下文中执行
4. 完成后通过同一接口将结果回传

整个过程是**异步的**：大总管发出指令后不会阻塞等待，继续处理其他任务。

## 伪代码示例

```javascript
sessions_send({
  targetAgent: "voc-analyst",
  message: "请抓取亚马逊ASIN B0XXXXXX的所有1-3星评价，提炼前5个用户痛点",
  context: {
    category: "露营折叠床",
    marketplace: "amazon.com",
    priority: "high"
  }
});
```

## 注意事项

- sessions_send 只是消息传递机制，不保证接收方一定能成功执行
- 需要设计超时检测和失败重试逻辑
- 飞书存在Bot-to-Bot Loop Prevention，Agent间不能通过群聊@通信，必须走sessions_send

## 来源

- [[用OpenClaw构建跨境电商多Agent流水线]] - 主要来源

---
