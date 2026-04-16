---
title: Mobile-Task-Automation / 移动任务自动化
type: concept
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/AutoDroid_query_understanding_2308.15272.pdf]
links: [[AutoDroid], [LLM-Agent], [Android], [GUI]]
tags: [mobile,automation,task_completion,Android,LLM]
---

# Mobile-Task-Automation / 移动任务自动化

## 定义

移动任务自动化旨在使移动设备能够自动完成用户以自然语言描述的任务，通过与智能手机的图形用户界面（GUI）交互来实现。

## 任务定义

### 输入

- **自然语言任务描述**：用户用自然语言表达的任务请求
- **目标应用**：执行任务的移动应用

### 输出

- **UI 动作序列**：可在智能手机上执行的动作序列

### 示例

| 用户任务 | 目标应用 | 期望动作序列 |
|---------|---------|-------------|
| "在日历上创建一个明天 3 点的会议" | Calendar | 点击"新建" → 输入时间 → 输入标题 → 保存 |
| "给妈妈发一条消息说我到了" | Messages | 打开对话 → 输入消息 → 发送 |

## 核心概念

### UI State / UI 状态

移动设备屏幕上可见的控件布局，以 GUI 树的形式组织。

```
UI State:
├── Screen (main)
│   ├── Button[id=save]
│   ├── TextField[id=title]
│   ├── DatePicker[id=date]
│   └── TimePicker[id=time]
```

### UI Action / UI 动作

用户或 Agent 在设备屏幕上执行的操作。

| 动作类型 | 说明 | 参数 |
|---------|------|------|
| Click/Tap | 点击按钮或控件 | target_element |
| Input | 输入文本 | target_element, value |
| Swipe | 滑动屏幕 | direction, distance |
| Long Press | 长按 | target_element, duration |

## 方法分类

### 1. 开发者导向方法

商业产品采用的方法，如 Siri、Google Assistant。需要大量开发工作为每个新任务配置，难以扩展到任意任务。

### 2. 演示导向方法

通过人类演示来学习任务。需要大规模人工演示，难以泛化到新任务。

### 3. 强化学习方法

通过与环境交互学习最优策略。需要明确定义奖励函数，样本效率低。

### 4. LLM 驱动方法

利用 LLM 的语言理解和推理能力。代表系统：AutoDroid、AppManager。

## AutoDroid 方法

### 三大技术

| 技术 | 问题 | 解决方案 |
|------|------|---------|
| 功能性感知 UI 表示 | UI 信息冗长（40k tokens） | 简化 UI 描述 |
| 探索性记忆注入 | LLM 缺乏应用知识 | UI 转换图 |
| 多粒度查询优化 | API 成本高 | 基于知识的查询简化 |

### 离线阶段

1. UI 关系探索：随机探索应用，记录 UI 转换
2. 模拟任务合成：基于探索结果生成训练数据

### 在线阶段

1. 知识增强提示：结合记忆生成提示
2. 隐私过滤：替换敏感信息
3. 动作执行：解析、执行、验证 LLM 建议的动作

## 相关页面

- [[AutoDroid]] - AutoDroid 系统
- [[LLM-Agent]] - LLM Agent 概念
- [[GUI]] - GUI 概念
- [[Android]] - Android 系统
