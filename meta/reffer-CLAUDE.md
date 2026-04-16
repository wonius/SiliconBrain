# CLAUDE.md — LLM Wiki 知识库规范 (LLM Wiki Schema)

> 这是本知识库的**核心配置文件 (Schema)**，用于指导 LLM 如何维护这个知识库。

---

## 什么是 LLM Wiki

LLM Wiki 是一种利用 LLM 构建个人知识库的模式。与传统的 RAG（检索增强生成）不同，LLM 不是在查询时从原始文档中重新检索信息，而是**增量构建和维护一个持久的 wiki**。

**核心区别：** wiki 是一个**持久积累的产物**。交叉引用已经存在，矛盾已被标记，综合内容反映了所有已阅读的资料。随着添加的来源越多，wiki 越丰富。

---

## 架构 (Architecture)

```
项目根目录/
├── CLAUDE.md       # 本文件 — 知识库规范 (Schema)
├── index.md        # 内容索引 (Index)
├── log.md          # 活动日志 (Log)
│
├── raw/            # 原始资料库 (Raw Sources) — 不可变
│   ├── articles/   # 网络文章 (Articles)
│   ├── papers/     # 学术论文 (Papers)
│   ├── images/     # 图片资源 (Images)
│   └── data/       # 数据文件 (Data)
│
├── wiki/           # 知识库 (The Wiki) — LLM 完全维护
│   ├── entities/   # 实体页面 (Entity Pages)
│   ├── concepts/   # 概念页面 (Concept Pages)
│   ├── sources/    # 资料摘要 (Source Summaries)
│   ├── synthesis/  # 综合分析 (Synthesis)
│   └── exports/    # 导出的衍生内容 (Exports)
│
└── tools/          # 工具 (Tools)
    └── search/     # 搜索工具 (Search Engine)
```

### 三层结构说明

| 层级 | 名称 | 说明 |
|------|------|------|
| Layer 1 | **Raw Sources（原始资料）** | 你精心筛选的文档集合。文章、论文、图片、数据文件。这些是不可变的——LLM 只读取不修改。这是你的**事实来源 (Source of Truth)**。 |
| Layer 2 | **The Wiki（知识库）** | 由 LLM 生成的 Markdown 文件目录。包括摘要、实体页、概念页、对比、综合和概览。LLM 完全拥有这一层：创建页面、当新资料到来时更新、维持交叉引用、保持一致性。 |
| Layer 3 | **The Schema（规范）** | 即本文件，告诉 LLM 知识库的结构、约定和工作流程。这是使 LLM 成为自律的 wiki 维护者而非通用聊天机器人的关键配置。 |

---

## 核心原则 (Core Principles)

1. **原始资料不可修改 (Immutable Sources)**
   - 永远不要修改 `raw/` 目录下的任何文件
   - 这是知识库的事实来源，是唯一可信的原始数据

2. **知识库归 LLM 所有 (LLM-Owned Wiki)**
   - LLM 负责创建、更新、交叉链接所有 wiki 页面
   - 人类只提供方向，不直接编辑 wiki 内容

3. **人类负责决策 (Human Provides Direction)**
   - 筛选资料来源
   - 指导分析方向
   - 提出关键问题
   - 提供优先级和反馈

4. **保持交叉链接 (Maintain Cross-Links)**
   - 每个页面都应该链接到相关页面
   - 交叉引用是 wiki 价值的一部分

---

## 页面约定 (Page Conventions)

### 命名规范 (Naming Conventions)

| 类型 | 规范 | 示例 |
|------|------|------|
| **页面文件 (Page Files)** | 使用 kebab-case（小写连字符） | `attention-mechanism.md` |
| **实体页 (Entity Pages)** | 使用规范名称，首字母大写 | `Alan-Turing.md`、`OpenAI.md` |
| **概念页 (Concept Pages)** | 使用 kebab-case | `transformer-architecture.md` |
| **资料页 (Source Pages)** | 与 raw/ 中的文件名对应 | `raw/papers/attention-is-all-you-need.pdf` → `sources/attention-is-all-you-need.md` |

### 页面结构 (Page Structure)

每个 wiki 页面应包含以下部分：

```markdown
---
title: 页面标题 (Title)
tags: [标签1, 标签2]  # YAML frontmatter
created: 2026-04-15   # 创建日期
updated: 2026-04-15   # 最后更新
source: 来源引用      # 如果适用
---

# 页面标题 (Title)

## 概述 (Overview)
一句话概括本页内容。

## 详细内容 (Main Content)
...

## 要点 (Key Points)
- 要点 1
- 要点 2

## 相关 (Related)
- [[相关页面1]] — 关联说明
- [[相关页面2]] — 关联说明
```

### 内部链接语法 (Internal Link Syntax)

使用 `[[wikilink]]` 语法创建内部链接（兼容 Obsidian）：

```markdown
参考 [[attention-mechanism]] 中的详细解释。

也可以用管道符重命名：[[attention-mechanism|注意力机制]]
```

### YAML Frontmatter

每个页面顶部应包含 YAML frontmatter：

```yaml
---
title: 注意力机制 (Attention Mechanism)
tags: [深度学习, NLP, Transformer]
created: 2026-04-15
updated: 2026-04-15
source: raw/papers/attention-is-all-you-need.pdf
---
```

---

## 索引维护 (Index Maintenance)

### index.md 结构

`index.md` 是知识库的导航索引，包含每个页面的链接、一句话摘要和元数据。

每次摄入资料时必须更新：

1. **新增页面条目** — 新创建的页面添加到对应分类
2. **更新摘要** — 已修改页面的摘要需要更新
3. **更新统计** — 页面总数、最后更新日期
4. **记录新链接** — 添加的交叉链接

### index.md 模板

```markdown
# 索引 (Index)

## 概览 (Overview)

本知识库遵循 LLM Wiki 模式——一个持久的、不断积累的知识库。

## 页面目录 (Pages)

### 实体 (Entities)

| 页面 | 摘要 | 标签 | 更新 |
|------|------|------|------|
| [[页面名]] | 一句话摘要 | tag1, tag2 | 2026-04-15 |

### 概念 (Concepts)

| 页面 | 摘要 | 标签 | 更新 |
|------|------|------|------|
| [[页面名]] | 一句话摘要 | tag1, tag2 | 2026-04-15 |

### 资料 (Sources)

| 页面 | 摘要 | 日期 | 来源 |
|------|------|------|------|
| [[页面名]] | 一句话摘要 | 2026-04-15 | papers/xxx.pdf |

### 综合 (Synthesis)

| 页面 | 摘要 | 标签 | 更新 |
|------|------|------|------|
| [[页面名]] | 一句话摘要 | tag1, tag2 | 2026-04-15 |

## 统计 (Statistics)

- **总页面数：** X
- **实体页：** X
- **概念页：** X
- **资料页：** X
- **综合页：** X
- **最后更新：** YYYY-MM-DD
```

---

## 日志规范 (Log Conventions)

### log.md 格式

`log.md` 是按时间顺序的活动记录，**只增不减**。

每条记录格式：

```markdown
## [YYYY-MM-DD] 操作类型 | 标题

- **操作：** ingest/query/lint/maintenance
- **页面：** 创建/更新的页面列表
- **关键洞察：** 主要发现
- **标记的问题：** 需要进一步调查的事项
- **下次行动：** 建议的后续步骤
```

### 日志前缀约定

为便于解析，建议每条日志以统一前缀开头：

```markdown
## [2026-04-15] ingest | 文章标题
```

可用工具快速查询：
```bash
grep "^## \[" log.md | tail -5  # 显示最近5条
grep "^## \[.*\] ingest" log.md  # 显示所有摄入记录
```

---

## 操作流程 (Operations)

### 1. 摄入资料 (Ingest)

将新资料纳入知识库。

**工作流程：**

```
1. 读取资料
   ↓
2. 与用户讨论关键要点
   ↓
3. 创建资料摘要页 (wiki/sources/)
   ↓
4. 更新相关实体页 (wiki/entities/)
   ↓
5. 更新相关概念页 (wiki/concepts/)
   ↓
6. 更新索引 (index.md)
   ↓
7. 记录日志 (log.md)
```

**详细步骤：**

1. **读取来源 (Read Source)**
   - 从 `raw/` 目录读取原始资料
   - 理解资料的核心内容和结构

2. **讨论要点 (Discuss Key Points)**
   - 与用户讨论资料的要点
   - 确定哪些信息值得纳入 wiki
   - 标记任何矛盾或值得注意的地方

3. **创建资料摘要页 (Create Source Summary)**
   - 在 `wiki/sources/` 创建对应页
   - 包含：标题、来源、日期、关键要点、摘要
   - 使用标准页面结构

4. **更新相关页面 (Update Related Pages)**
   - 检查现有实体页是否需要更新
   - 检查现有概念页是否需要更新
   - 创建新的实体/概念页（如需要）
   - 添加交叉链接

5. **更新索引 (Update Index)**
   - 在 index.md 添加新页面条目
   - 更新相关页面的摘要

6. **记录日志 (Log Activity)**
   - 追加到 log.md
   - 记录摄入的资料、创建的页面、关键洞察

**示例：摄入一篇论文**

```markdown
## [2026-04-15] ingest | Attention Is All You Need

- **来源：** raw/papers/attention-is-all-you-need.pdf
- **创建的页面：**
  - wiki/sources/attention-is-all-you-need.md
  - wiki/concepts/transformer-architecture.md
  - wiki/concepts/attention-mechanism.md
- **更新的页面：**
  - index.md
- **关键洞察：**
  - 首次提出 Transformer 架构
  - 使用 Self-Attention 替代 RNN
- **标记的问题：**
  - 与传统 RNN 相比的计算复杂度比较
```

### 2. 查询 (Query)

从知识库回答问题。

**工作流程：**

```
1. 用户提问
   ↓
2. 查阅索引 (index.md)
   ↓
3. 阅读相关页面
   ↓
4. 综合答案
   ↓
5. 提供带引用的回答
   ↓
6. （可选）保存为新页面
```

**详细步骤：**

1. **理解问题 (Understand Question)**
   - 确定用户问的是什么
   - 识别需要哪些知识库页面

2. **查阅索引 (Check Index)**
   - 从 index.md 找到相关页面
   - 确定需要阅读的页面列表

3. **阅读页面 (Read Pages)**
   - 仔细阅读相关页面的内容
   - 注意交叉引用和关联

4. **综合答案 (Synthesize Answer)**
   - 整合多个页面的信息
   - 使用 [[wikilink]] 标注引用
   - 确保回答准确且完整

5. **提供回答 (Provide Answer)**
   - 直接回答问题
   - 标注参考的 wiki 页面
   - 如有不确定，明确说明

6. **保存有价值的内容 (Save Valuable Content)**
   - 如果回答本身有价值（如对比分析、重要发现）
   - 询问用户是否保存到 wiki
   - 创建新的综合页 (wiki/synthesis/)

### 3. 检查 (Lint)

定期健康检查知识库。

**检查清单：**

| 检查项 | 说明 |
|--------|------|
| **矛盾检测** | 查找页面间相互矛盾的内容 |
| **过时内容** | 被新资料取代的老旧观点 |
| **孤立页面** | 没有入口链接的页面 |
| **缺失链接** | 提到但未建立链接的概念 |
| **数据空白** | 可以通过搜索填补的信息缺口 |
| **孤儿链接** | 指向不存在页面的链接 |
| **新认知** | 有无值得新建的汇总/对比页 |


**执行频率：** 建议每周一次或每摄入 5-10 个新资料后执行一次。

**输出格式：**

```markdown
## [2026-04-15] lint | 知识库健康检查

### 发现的问题
- 问题 1
- 问题 2

### 建议的行动
- 行动 1
- 行动 2

### 值得调查的问题
- 问题 A
- 问题 B
```

---

## 工具建议 (Tool Recommendations)

### Obsidian 相关

| 工具 | 用途 |
|------|------|
| **Obsidian Web Clipper** | 浏览器插件，将网页文章保存到 `raw/articles/` |
| **本地图片保存** | 设置 → 文件和链接 → 附件文件夹路径为 `raw/images/`，绑定快捷键 Ctrl+Shift+D 下载图片 |
| **Dataview 插件** | 通过 YAML frontmatter 查询页面，生成动态表格 |
| **Marp 插件** | 从 markdown 生成幻灯片，导出到 `wiki/exports/` |
| **Graph View** | 可视化知识库的网络图，展示页面间的连接 |

### 搜索工具

| 工具 | 说明 |
|------|------|
| **[qmd](https://github.com/tobi/qmd)** | 本地 markdown 搜索工具，支持 BM25/向量混合搜索和 LLM 重排序，有 CLI 和 MCP 两种接口 |

---

## 命名规范速查表

| 中文名称 | English | 说明 |
|----------|---------|------|
| 原始资料 | Raw Sources | `raw/` 目录下的原始文档 |
| 知识库 | The Wiki | LLM 维护的 wiki 页面集合 |
| 规范 | Schema | 本配置文件 CLAUDE.md |
| 索引 | Index | `index.md` 内容目录 |
| 日志 | Log | `log.md` 活动记录 |
| 实体 | Entities | wiki/entities/ 目录下的人物、地点、组织 |
| 概念 | Concepts | wiki/concepts/ 目录下的理念、理论、技术 |
| 资料摘要 | Source Summaries | wiki/sources/ 目录下的按来源整理的摘要 |
| 综合 | Synthesis | wiki/synthesis/ 目录下的分析、对比、论点 |
| 导出 | Exports | wiki/exports/ 目录下的幻灯片、图表等 |
| 摄入 | Ingest | 将新资料纳入知识库的过程 |
| 查询 | Query | 从知识库回答问题的过程 |
| 检查 | Lint | 对知识库进行健康检查 |
| 交叉链接 | Cross-Links | 页面之间的相互引用 |
| Frontmatter | Frontmatter | 页面顶部的 YAML 元数据 |

---

## 为什么这样做有效 (Why This Works)

维护知识库最繁琐的不是阅读或思考，而是繁琐的**整理工作**：
- 更新交叉引用
- 保持摘要最新
- 标注新旧数据矛盾
- 维护众多页面间的一致性

**人类放弃 wikis 是因为负担增长快于价值增长。**

LLM 的优势：
- 不会厌倦
- 不会忘记更新交叉引用
- 一次操作可以修改 15 个文件
- 维护成本接近于零

**人类的工作：** 筛选资料、引导分析、提出好问题、思考意义。

**LLM 的工作：** 其他一切。

---

## 历史渊源 (Historical Connection)

这与 Vannevar Bush 1945 年提出的 **Memex** 概念在精神上相通——一个个人策划的知识库，文档之间有联想路径。Bush 的愿景比后来万维网更接近这个模式：私人化、积极维护、文档间的连接与文档本身一样有价值。他无法解决的是谁来维护。**LLM 解决了这个问题。**

---

*本文档是 LLM Wiki 模式的实例化配置。请根据你的领域和偏好调整。*
