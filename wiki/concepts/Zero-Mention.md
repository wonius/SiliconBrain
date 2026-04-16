---
title: Zero-Mention / 零形提及
type: concept
created: 2026-04-16
updated: 2026-04-16
sources: [raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]
links: [[Coreference-Resolution], [Pro-Drop-Language], [CorefInst], [Mention-Detection]]
tags: [NLP,coreference,linguistics,multilingual,zero_pronoun]
---

# Zero-Mention / 零形提及

## 定义

零形提及（Zero Mention），也称零代词（Zero Pronoun），是指在原始句子中未明确书写或表达，但根据语法规则可以推断出的指代性提及。源于省略代词语言（Pro-drop Languages）中的代词省略现象。

## 语言学背景

### 省略代词语言 / Pro-drop Languages

允许在句子中省略主语代词的语言，因为动词形式已经隐含了主语信息。

| 语言 | 系属 | 主语省略示例 |
|------|------|-------------|
| 中文 | 汉藏语系 | "他走了" → "走了" |
| 日语 | 黏着语 | "私が食べる" → "食べる" |
| 西班牙语 | 罗曼语 | "Yo como" → "Como" |
| 捷克语 | 斯拉夫语 | "(on) Odešel" → "Odešel" |
| 土耳其语 | 突厥语 | "Ben geliyorum" → "geliyorum" |

### 非省略代词语言

英语、德语等不允许省略主语代词。

## 识别挑战

### 1. 形态学线索

动词变位形式可能暗示主语。例如捷克语：
- odešel（他离开了）- 男性单数过去式
- odešla（她离开了）- 女性单数过去式

### 2. 话语线索

根据上下文推断省略的提及：
```
中文对话：
A: "谁去吃饭？"
B: "我去。"  (省略"我")
```

### 3. 世界知识

利用常识推理省略的提及：
```
"John 打开门。___ 很重。" → "It" (门)
```

## CorefInst 的解决方案

**标记表示法**：

| 标记 | 用途 | 示例 |
|------|------|------|
| `<m>`, `</m>` | 显式提及边界 | `<m>John</m>` |
| `</z>` | 零形提及位置 | "Odešel, ale </z> vrátil se" |
| `#MASK` | 共指关系占位符 | `#MASK@` (零形提及) |

**示例**：
```
输入：Odešel, ale (on) vrátil se. (他离开了，但他回来了。)

标记后：
<m>Odešel</m>#MASK, ale </z>@MASK vrátil se.
```

## 相关页面

- [[Coreference-Resolution]] - 共指消解概念
- [[CorefInst]] - CorefInst 方法
- [[Pro-Drop-Language]] - 省略代词语言
- [[Mention-Detection]] - 提及检测
