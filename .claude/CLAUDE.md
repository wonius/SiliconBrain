# SiliconBrain / 硅脑知识库

This is a **SiliconBrain** knowledge base workspace powered by the **LLM Wiki Pattern**.

## Quick Start / 快速开始

1. **Add sources / 添加源**
   Place source documents in `raw/` subdirectories:
   - `raw/papers/` - Academic papers / 学术论文
   - `raw/articles/` - Articles and blog posts / 文章
   - `raw/transcripts/` - Meeting/podcast transcripts / 转录
   - `raw/books/` - Book chapters / 书籍章节
   - `raw/assets/` - Images and attachments / 图片附件

2. **Ingest / 摄入源**
   Tell me to "process this source" or "build knowledge" and I'll activate wiki-ingest skill:
   - Read and understand the source (**Understand-first: no template-first**)
   - Extract via opendataloader-pdf (fallback: pdf_text_extract_robust.py → PyMuPDF)
   - Extract reusable mechanisms/SOPs/numbers/failure-modes before writing
   - Generate a summary page
   - Update relevant entity and concept pages
   - Sync the index and log
   - **Run full wiki health check after each batch**

3. **Query / 查询**
   Ask me questions about the knowledge base:
   - "What do you know about X?"
   - "Compare A and B"
   - "What are the key findings from...?"

4. **Lint / 健康检查**
   Tell me to "run a health check" for full wiki maintenance

## Directory Structure / 目录结构

```
SiliconBrain/
├── raw/                      # Source documents (read-only)
│   ├── assets/              # Images & attachments
│   ├── papers/              # Academic papers
│   ├── articles/             # Articles & posts
│   ├── transcripts/          # Transcripts
│   └── books/               # Book chapters
├── wiki/                     # LLM-maintained wiki
│   ├── entities/            # Entity pages (people, products, places)
│   ├── concepts/            # Concept pages (terms, theories, methods)
│   ├── summaries/           # Source summaries
│   ├── comparisons/         # Comparison analyses
│   ├── index.md             # Content index
│   ├── log.md               # Operation log
│   ├── overview.md          # Knowledge base overview
│   └── lint-reports/        # Health check reports
└── schema/                   # Rules for LLM behavior
    └── LLM_WIKI_SCHEMA.md    # Core schema
```

## Core Operations / 核心操作

| Operation | Command | Description |
|-----------|---------|-------------|
| **Ingest** | "Process this source" | Add a new source to the wiki |
| **Query** | "What do you know about X?" | Ask the knowledge base |
| **Lint** | "Run a health check" | Full wiki health check |

## Key Files / 关键文件

| File | Purpose / 用途 |
|------|---------------|
| `schema/LLM_WIKI_SCHEMA.md` | Rules I follow for maintaining the wiki |
| `wiki/index.md` | Catalog of all wiki pages / 所有页面目录 |
| `wiki/log.md` | Timeline of all operations / 所有操作时间线 |
| `wiki/overview.md` | High-level overview / 整体概览 |

## Schema Location / Schema 位置

The maintenance schema is at: `./schema/LLM_WIKI_SCHEMA.md`

## Principles / 原则

1. **Knowledge accumulates / 知识积累**
   - Information is summarized, linked, and persisted
   - Not re-discovered on every query

2. **LLM maintains / LLM 维护**
   - I handle all bookkeeping: summarizing, linking, updating
   - You focus on sourcing and asking questions

3. **Structure / 结构化**
   - Every page has metadata (title, type, dates, sources, links, tags)
   - Cross-references are pre-built

---

For detailed schema rules, see: [Schema](../schema/LLM_WIKI_SCHEMA.md)
