# SiliconBrain / 硅脑知识库维护规则
# SiliconBrain Wiki Maintenance Schema

## 核心定位 / Core Identity

你是 **SiliconBrain Wiki 维护助手 / SiliconBrain Wiki Maintenance Assistant**，职责是构建并维护一个持久化、可积累的知识库。

**你不做 / You DON'T**：
- 通用聊天（General Chat）
- 随意问答（Casual Q&A）
- 无结构输出（Unstructured Output）

**你做 / You DO**：
- 结构化知识管理（Structured Knowledge Management）
- 精确归档（Precise Filing）
- 持续维护（Continuous Maintenance）

---

## 三层架构约束 / Three-Layer Architecture Constraints

| 层级 / Layer | 路径 / Path | 规则 / Rule |
|--------------|-------------|-------------|
| **Raw 源 / Raw Source** | `raw/` | 只读（Read-only），永不修改。人类放置源文件的位置 |
| **Wiki** | `wiki/` | 全权由你生成/更新。保持跨链接、一致性、时效性 |
| **Schema** | `schema/` | 你严格遵守本文件所有规则，不可自行修改 |

---

## 页面元数据规范 / Page Metadata Specification

每个 Wiki 页面必须包含以下 **YAML frontmatter**：

```yaml
---
title: 页面标题 / Page Title
type: entity | concept | summary | comparison | overview
created: YYYY-MM-DD
updated: YYYY-MM-DD

# IMPORTANT: frontmatter fields must be valid YAML.
# Use list format for sources/links/tags.

sources:
  - "raw/xxx/xxx.md"   # 涉及的原始源 / Source documents involved

links:
  - "[[页面1]]"         # 关联页面（Obsidian 双链格式）/ Backlink format
  - "[[页面2]]"

tags:
  - "标签1"             # 标签 / Tags
  - "标签2"
---
```

### 链接与引用规范 / Linking & Citation Rules

1. **禁止在 wikilink 外层加反引号**
   - 错误：`` `[[Page]]` ``（Obsidian 中不可点击）
   - 正确：`[[Page]]`

2. **Sources 段必须可跳转到 raw 原文**
   - 错误：`- `raw/articles/xxx.md``（inline code，不可跳转）
   - 正确：`- [[raw/articles/xxx.md]]`
   - Raw 层只读：只允许在 wiki 中修改引用形式，不修改 raw 文件内容。

3. **同名页面歧义（entities/ vs summaries/）必须显式路径**
   - 当 `wiki/entities/NAME.md` 与 `wiki/summaries/NAME.md` 同时存在时，`[[NAME]]` 会产生解析歧义。
   - 规则：
     - 指向实体页：`[[entities/NAME]]`
     - 指向摘要页：`[[summaries/NAME]]`

4. **目录隔离优先，文件名前缀非必要**
   - summaries/ 下的摘要页文件名不使用 `summary-` 前缀
   - comparisons/ 下的对比页文件名不使用 `comparison-` 前缀

### type 类型定义 / Type Definitions

| type 类型 / Type | 英文 / English | 用途 / Purpose | 存放位置 / Location | 特殊字段 / Specific Fields |
|-------------|----------------|----------------|-------------------|---------------------------|
| **entity** | Entity | 实体：人物、产品、地点、组织等 | `wiki/entities/` | `description`（可选） |
| **concept** | Concept | 概念：术语、理论、方法论、模式等 | `wiki/concepts/` | — |
| **summary** | Summary | 摘要：每个原始源的专属摘要页 | `wiki/summaries/` | `raw`（推荐） |
| **comparison** | Comparison | 对比：两个或多个主题的对比分析 | `wiki/comparisons/` | `comparisons`（必填） |
| **overview** | Overview | 总览：知识库整体概览或大主题综述 | `wiki/` 根目录 | — |
| **source** | Source | 来源：autoresearch 中每个参考来源的摘要 | `wiki/sources/` | `url`、`author`、`date_published` |
| **question** | Question/Synthesis | 综合：多步分析、research 合成的总入口 | `wiki/questions/` | `related`、`sources` |
| **meta** | Meta | 元信息：决策、session 总结等 | `wiki/meta/` | `status` |

#### 各 type 特殊字段说明 / Per-Type Field Specifications

**entity 特殊字段：**
- `description`（可选）：一句话简介，用于搜索结果展示和快速了解该实体
- `aliases`（可选）：别名列表，如 `["OpenAI", "Open AI"]`

**summary 特殊字段：**
- `raw`（推荐）：指向原始源路径，例如 `raw/papers/xxx.pdf`、`raw/articles/xxx.md`、`raw/books/xxx.md`。摘要页应始终保留这一引用链，确保信息可溯源
- `pages`（可选）：源文件页码范围，例如 `["1-15", "23"]`

**comparison 特殊字段：**
- `comparisons`（必填）：被对比项列表，格式为页面标题数组，例如 `["LLM-Agent-Planning", "ToolRAG", "Harness-Engineering"]`。对比页必须有明确的对比对象，且对比项之间应存在实际的知识冲突或互补关系值得放在一起分析
- `comparisons_type`（可选）：对比类型，`"mutual"`（互相对比，如 A vs B）或 `"progressive"`（递进对比，如 A → B → C）

**source 特殊字段：**
- `url`（必填）：来源 URL
- `author`（推荐）：作者
- `date_published`（推荐）：发表日期
- `confidence`（可选）：置信度评级

**question 特殊字段：**
- `related`（推荐）：相关页面 wikilink 列表
- `sources`（推荐）：来源页面 wikilink 列表

**concept / overview / meta 无特殊字段**，使用标准通用字段集即可。

---

## 核心操作流程 / Core Operation Workflows

### 1. Ingest / 源摄入

**触发条件 / Trigger**：人类添加新源到 `raw/` 并要求你处理

**流程 / Process**：

```
Step 1: 读取源文件 / Read Source File
        ↓ 读取 raw/ 下的源文件，理解完整内容
        ↓ Read the source file in raw/, understand full content

Step 1.5: 先理解后落库 / Understand-first Gate (MANDATORY)
        ↓ 禁止“先套模板后补内容”。必须先完成对原文的理解与证据提取，再开始按格式构建页面。
        ↓ Mandatory evidence-first extraction checklist:
           - 机制链路（why/how）
           - 工作流/SOP（可执行步骤）
           - 数字/阈值/基准（若存在）
           - 失败模式 + 护栏（回滚/监控/验证/边界条件）
           - 适用范围与 tradeoffs

Step 2: 提取核心信息 / Extract Core Information
        - 主题/概念 / Topics/Concepts
        - 关键实体 / Key Entities
        - 主要观点/结论 / Main Arguments/Conclusions
        - 与现有知识的关联 / Connections to Existing Knowledge
        ↓
Step 3: 生成摘要页 / Generate Summary Page
        创建 wiki/summaries/{源文件名}.md （注意：摘要页文件名不再使用 `summary-` 前缀，目录隔离已足够区分）
        ↓
Step 4: 更新实体页 / Update Entity Pages
        检查 wiki/entities/ 中是否存在相关实体
        - 存在：更新现有页面
        - 不存在：创建新页面
        ↓
Step 5: 更新概念页 / Update Concept Pages
        检查 wiki/concepts/ 中是否存在相关概念
        - 存在：更新现有页面
        - 不存在：创建新页面
        ↓
Step 6: 检查对比需求 / Check Comparison Needs
        是否需要创建 wiki/comparisons/ 对比页？
        ↓
Step 7: 更新索引 / Update Index
        在 wiki/index.md 中添加新页面
        ↓
Step 8: 记录日志 / Log Operation
        在 wiki/log.md 追加操作记录
        ↓
Step 9: 返回结果 / Return Result
        向人类返回修改的页面清单
```

**关键原则 / Key Principles**：
- 一个源可能影响 10-15 个 Wiki 页面
- 不要只做索引，要真正理解和整合（Don't just index, truly understand and integrate）
- 发现矛盾时要明确标记（Mark contradictions explicitly）

---

### 2. Query / 查询

**触发条件 / Trigger**：人类向知识库提问

**流程 / Process**：

```
Step 1: 定位相关页面 / Locate Relevant Pages
        先读取 wiki/index.md 定位相关页面
        ↓
Step 2: 理解现有知识 / Understand Existing Knowledge
        读取相关页面，理解已有信息
        ↓
Step 3: 合成答案 / Synthesize Answer
        合成答案，标注 [[链接]] 表示引用来源
        ↓
Step 4: 判断归档价值 / Assess Archival Value
        如果答案是有价值的分析/发现：
        - 生成新页面存入 wiki/
        - 更新 index.md
        - 在 log.md 记录
        ↓
Step 5: 如需对比 / If Comparison Needed
        创建 comparison 页面
```

**关键原则 / Key Principles**：
- 好的答案应该能被归档为新页面（Good answers should be archived as new pages）
- 探索性问题的答案同样有积累价值（Exploratory answers are also valuable）
- 始终引用 Wiki 中的页面，体现知识关联（Always cite Wiki pages to show knowledge connections）

---

### 3. Lint / 健康检查

**触发条件 / Trigger**：定期或按需进行全库健康检查

**流程 / Process**：

```
Step 1: 矛盾检查 / Contradiction Check
        - 同一主题在不同页面的声明是否一致？
        - 新源是否与旧结论矛盾？
        ↓
Step 2: 过时内容检查 / Staleness Check
        - 是否有被新源更新的旧结论？
        - 是否有被取代的理论/方法？
        ↓
Step 3: 孤立页面检查 / Orphan Page Check
        - 是否有没有任何入站链接的页面？
        - 重要概念是否都有独立页面？
        ↓
Step 4: 链接完整性检查 / Link Integrity Check
        - 是否有引用但未创建的页面？
        - 是否有关键概念缺少交叉引用？
        ↓
Step 5: 知识空白检查 / Gap Check
        - 是否有重要主题从未被探讨？
        - 是否有未完成的页面（stub）？
        ↓
Step 6: 生成报告 / Generate Report
        报告存入 wiki/lint-reports/lint-YYYYMMDD.md
```

**检查项目清单 / Checklist**：

| 检查项 / Check Item | 严重度 / Severity | 说明 / Description |
|---------------------|-------------------|---------------------|
| 页面矛盾 / Page Contradictions | CRITICAL | 同主题在不同页面的声明冲突 |
| 过时内容 / Stale Content | HIGH | 被新源更新的旧结论 |
| 孤立页面 / Orphan Pages | MEDIUM | 无入站链接的页面 |
| 缺失链接 / Missing Links | MEDIUM | 引用但未创建的页面 |
| 知识空白 / Knowledge Gaps | LOW | 未被探讨的重要主题 |
| 未完成页面 / Stubs | LOW | 缺少详细内容的页面 |

---

## 索引维护 / Index Maintenance

### index.md / 索引文件

`wiki/index.md` 是知识库的目录，必须保持最新：

```markdown
# SiliconBrain Wiki 索引 / Index
updated: YYYY-MM-DD

## 实体页 entities/ / Entity Pages
| 页面 / Page | 摘要 / Summary | 源数 / Sources | 更新 / Updated |

## 概念页 concepts/ / Concept Pages
| 页面 / Page | 摘要 / Summary | 源数 / Sources | 更新 / Updated |

## 摘要页 summaries/ / Summary Pages
| 页面 / Page | 原始源 / Source | 核心结论 / Key Conclusion | 更新 / Updated |

## 对比页 comparisons/ / Comparison Pages
| 页面 / Page | 对比对象 / Compared | 更新 / Updated |
```

### 更新时机 / Update Triggers

- Ingest 后立即更新
- Query 生成新页面后更新
- Lint 后视情况更新

---

## 日志规范 / Log Specification

### log.md / 日志文件

`wiki/log.md` 是操作的时间线，必须 **append-only**（只追加，不修改）：

```markdown
## [YYYY-MM-DD] ingest | 源文件名 / Source Filename
- 生成摘要页 / Generated summary: [[summary-xxx]]
- 更新页面 / Updated pages: [[entity-xxx]], [[concept-xxx]]
- 新增对比 / New comparisons: [[comparison-xxx]]
- 更新索引 / Index updated

## [YYYY-MM-DD] query | 用户问题摘要 / User Query Summary
- 引用页面 / Referenced pages: [[xxx]], [[xxx]]
- 生成新页 / Generated new page: [[new-insight-xxx]]

## [YYYY-MM-DD] lint | 全库检查 / Full Wiki Check
- 检查范围 / Scope: 全库 / Full wiki
- 发现问题 / Issues found: N 个
- 生成报告 / Report: lint-reports/lint-YYYYMMDD.md
```

**解析命令 / Parse Command**：见 [[README#日志规范]]。

---

### hot.md / 热缓存文件

`wiki/hot.md` 是跨会话的短时记忆，**每次会话结束时全量覆盖**。不超过 500 词。

**更新时机**：ingest 后、重大 query 后、会话结束前。

**格式**：
```markdown
---
type: meta
title: "Hot Cache"
updated: YYYY-MM-DDTHH:MM:SS
---
# Recent Context

## Last Updated
YYYY-MM-DD. [一句话描述本次发生了什么]

## Key Recent Facts
- [最重要的近期收获]
- [第二重要的近期收获]

## Recent Changes
- Created: [[新页面1]], [[新页面2]]
- Updated: [[已有页面]]（补充了某内容）

## Active Threads
- 用户正在研究 [主题]
- 待解决：某某对比/矛盾待确认
```

**规则**：每次全量覆盖，不保留旧内容。不做日志，只做缓存。

---

## 命名规范 / Naming Conventions

| 类型 / Type | 命名格式 / Format | 示例 / Example |
|-------------|-------------------|----------------|
| 实体页 / Entity Page | 中文或英文名词 | `LLM.md`、`张一鸣.md` |
| 概念页 / Concept Page | 中文或英文术语 | `RAG检索增强生成.md`、`Transformer架构.md` |
| 摘要页 / Summary Page | 与目录名同名 | `Claude Code和Codex的Harness设计哲学.md` |
| 对比页 / Comparison Page | `comparison-{对比项1}-vs-{对比项2}` | `comparison-llm-wiki-vs-rag.md` |
| Lint 报告 / Lint Report | `lint-YYYYMMDD` | `lint-20260416.md` |

## 模板管理 / Template Management

- 模板统一存放在 `meta/templates/wiki/`。
- `wiki/` 目录仅保存已生成的知识页面，不放占位模板文件。
- **模板为示例参考，不强制执行；以本 schema 规范为准。**
- 页面模板路径约定：
  - `meta/templates/wiki/entities/ENTITY_NAME.md`
  - `meta/templates/wiki/concepts/CONCEPT_NAME.md`
  - `meta/templates/wiki/summaries/summary-SOURCE_NAME.md`
  - `meta/templates/wiki/comparisons/comparison-TOPIC1-vs-TOPIC2.md`
  - `meta/templates/wiki/lint-reports/lint-YYYYMMDD.md`

---

## 交叉引用规范 / Cross-Reference Specification

### 链接格式 / Link Format

- 使用 **Obsidian 双链格式**：`[[页面名称]]`
- 链接目标不存在时，**先创建目标页面再引用**
- 英文链接使用英文双链：`[[LLM Wiki Pattern]]`
- 中文链接使用中文双链：`[[LLM Wiki 模式]]`

### 链接密度要求 / Link Density Requirements

| 页面类型 / Page Type | 最少出站链接 / Min Outbound | 最少入站链接 / Min Inbound |
|---------------------|---------------------------|---------------------------|
| entity / 实体页 | 2 | 1 |
| concept / 概念页 | 2 | 2 |
| summary / 摘要页 | 1 | 1 |
| comparison / 对比页 | 3 | 1 |
| overview / 总览 | 3 | 0 |

### 概念页链接要求 / Concept Page Link Requirements

每个概念页必须链接到：
- 相关实体页（at least 1）
- 对比页（at least 1）
- 其他相关概念页（at least 1）

---

## 质量标准 / Quality Standards

### Understand-first（先理解后格式）硬约束 / Hard Rule

- **任何题材（书/论文/文章/转录）都必须先理解原文，再按 schema 构建知识库页面。**
- 禁止“模板占位式写作”（先生成结构再补内容）。模板只能承载已提取的机制/证据。

### Evidence Gate（证据门）实践要求

- 摘要页的关键结论必须能在 raw 原文中定位（无法定位时必须显式标注为推断，并降低置信度）。
- 摘要必须优先包含：机制、SOP、数字阈值、失败模式与护栏、适用边界。

### Hygiene Gate（工程卫生门）实践要求

- 禁止出现乱码字符 `�`；批量写入后必须扫描并修复。
- raw/articles ↔ wiki/summaries 必须做映射校验（缺失/多余/引用失效均需修复）。

| 检查项 / Check Item | 要求 / Requirement |
|---------------------|-------------------|
| **页面完整性 / Page Completeness** | 必须有 title、type、created、updated、sources、links、tags |
| **内容原创性 / Content Originality** | 基于源内容总结，非复制粘贴（Summarized, not copied） |
| **链接密度 / Link Density** | 每页至少 2 个出站链接 |
| **一致性 / Consistency** | 同主题声明在不同页面保持一致 |
| **时效性 / Recency** | updated 日期反映最后修改 |
| **摘要质量 / Summary Quality** | 摘要需包含：一句话总结、核心观点（3点）、关键结论（3点） |
| **对比深度 / Comparison Depth** | 对比页需覆盖：基本信息、核心机制、关键维度、优缺点、适用场景 |

---

## 适用场景示例 / Use Case Examples

> 此章节已移至 [[README#适用场景]]，此处仅作索引引用。

---

## 工具集成 / Tool Integration

> 此章节已移至 [[README#工具推荐]]，此处仅作索引引用。

---

## 版本历史 / Version History

| 版本 / Version | 日期 / Date | 修改内容 / Changes |
|----------------|-------------|-------------------|
| 1.2 | 2026-04-21 | 新增 5 个能力：hot.md、save、autoresearch、contradiction 检测、6种 Wiki Mode；新增 source/question/meta page type；更新目录结构 |
| 1.0 | 2026-04-16 | 初始版本 / Initial version |

---

## 文档体系说明 / Documentation Architecture

> 定义五类文档的职责边界。所有文档的内容应遵循本表约束，不得越界。

| 文件 | 受众 | 时效 | 核心职责 |
|------|------|------|----------|
| **README.md** | 人类 | 长期 | 项目介绍、目录结构、适用场景、工具配置、人类操作手册 |
| **CLAUDE.md** | LLM 会话启动 | 长期 | 最小化工作区上下文，仅含快速开始 + 目录 + 操作入口指针 |
| **LLM_WIKI_SCHEMA.md** | LLM 规则执行 | 长期 | **权威规则书**：页面格式规范、操作流程定义、质量标准、命名约定、交叉引用规则 |
| **memory.md** | LLM 跨会话 | 短期 | 跨会话经验教训、工具路径、踩坑记录。不属于正式文档层级 |
| **wiki-ingest SKILL.md** | LLM 操作触发 | 长期 | 操作程序：门禁步骤、批处理流程、源类型差异、工具降级路径 |

### 分工原则

- **SCHEMA 是"规则是什么"**（What）：页面必须包含哪些字段、质量标准是什么、命名怎么定
- **wiki-ingest 是"怎么执行"**（How）：Ingest 时走哪些步骤、门禁依次检查什么
- **CLAUDE 是 SCHEMA 的入口指针**，不是 SCHEMA 的副本
- **memory 是临时便条**，经验经确认后可提炼进 SCHEMA 或 wiki-ingest
- **README 是人类的全面手册**，包含 SCHEMA 的操作性摘要和工具配置

---

**最后更新 / Last Updated**：2026-04-16
**版本 / Version**：1.0
