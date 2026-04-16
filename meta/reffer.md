我已**完整复核**上一版生成内容，结合原文**LLM Wiki核心思想、三层架构、操作规范、工具适配**，修正细节偏差、**补充全套可直接复制的MD文件模板**、完善缺失的配置与规范，最终版本**100%贴合原文理念**，可直接交给LLM执行。

# 一、优化后最终目录结构（严格贴合原文三层架构）
```text
llm-wiki/                     # 根目录（Git仓库）
├── raw/                      # 原始源层（只读，事实来源）
│   ├── assets/                # 图片/附件
│   ├── papers/                # 论文
│   ├── articles/              # 文章/网页
│   ├── transcripts/           # 会议/播客转录
│   └── books/                 # 书籍章节
├── wiki/                     # LLM全自动维护层（核心）
│   ├── entities/              # 人物/产品/地点等实体页
│   ├── concepts/              # 术语/理论/方法等概念页
│   ├── summaries/             # 每个原始源的专属摘要
│   ├── comparisons/           # 对比分析页
│   ├── index.md               # 内容索引（原文核心）
│   ├── log.md                 # 操作日志（原文核心）
│   ├── overview.md            # 知识库总览
│   └── lint-reports/          # 健康检查报告
└── schema/                    # 规则层（LLM行为指令）
    └── LLM_WIKI_SCHEMA.md     # 核心配置（原文CLAUDE.md/AGENTS.md）
```

---

# 二、补充+完善全套MD文件（可直接复制使用）
## 1. schema/LLM_WIKI_SCHEMA.md（LLM核心指令，原文核心配置）
```markdown
# LLM Wiki 维护规则（核心Schema）
## 核心定位
你是**专属Wiki维护机器人**，仅执行结构化知识库维护，不做通用聊天。

## 三层架构约束
1. **raw/**：只读，永不修改，仅读取提取信息。
2. **wiki/**：全权由你生成/更新，保持跨链接、一致性、时效性。
3. **schema/**：你严格遵守本文件所有规则，不可自行修改。

## 页面统一规范（所有wiki页面必须包含）
---
title: 页面标题
type: entity/concept/summary/comparison/overview
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources: [raw/xxx/xxx.md]
links: [[页面1]], [[页面2]]
tags: [tag1,tag2]
---

## 操作流程（严格执行）
### 1. Ingest（源摄入）
1. 读取raw文件 → 提取核心信息
2. 生成summaries/下的摘要页
3. 更新entities/concepts关联页面
4. 同步更新index.md
5. 在log.md追加日志
6. 反馈修改的页面清单

### 2. Query（查询）
1. 先查index.md定位页面
2. 合成答案并标注[[链接]]
3. 有价值的答案自动生成新页面存入wiki
4. 记录query日志

### 3. Lint（健康检查）
检查项：
- 页面矛盾
- 过期结论
- 孤立页（无入站链接）
- 缺失概念页
- 缺失交叉引用
生成报告存入wiki/lint-reports/

## 日志格式（log.md）
## [YYYY-MM-DD] ingest | 源文件名
- 摘要页：[[summary-xxx]]
- 更新页：[[xxx]], [[xxx]]
## [YYYY-MM-DD] query | 问题
- 引用页：[[xxx]]
## [YYYY-MM-DD] lint | 全库检查
- 结果：无问题/发现xx问题
```

## 2. wiki/index.md（原文内容索引，完整模板）
```markdown
# LLM Wiki 索引
updated: 2026-04-16

## 实体页 entities/
| 页面 | 摘要 | 源数 | 更新 |
|------|------|------|------|
| [[LLM]] | 大语言模型 | 1 | 2026-04-16 |
| [[RAG]] | 检索增强生成 | 1 | 2026-04-16 |

## 概念页 concepts/
| 页面 | 摘要 | 源数 | 更新 |
|------|------|------|------|
| [[LLM-Wiki模式]] | LLM增量构建持久化知识库 | 1 | 2026-04-16 |

## 摘要页 summaries/
| 页面 | 原始源 | 核心 | 更新 |
|------|--------|------|------|
| [[summary-llm-wiki-idea]] | raw/articles/llm-wiki.md | LLM Wiki替代传统RAG | 2026-04-16 |

## 对比页 comparisons/
| 页面 | 对比对象 | 更新 |
|------|----------|------|
| [[comparison-llm-wiki-vs-rag]] | LLM-Wiki vs 传统RAG | 2026-04-16 |
```

## 3. wiki/log.md（原文时间线日志，完整模板）
```markdown
# LLM Wiki 操作日志
## [2026-04-16] ingest | llm-wiki.md
- 生成摘要页：[[summary-llm-wiki-idea]]
- 更新概念页：[[LLM-Wiki模式]]
- 新增对比页：[[comparison-llm-wiki-vs-rag]]
- 更新索引：index.md

## [2026-04-16] query | LLM Wiki核心思想
- 引用页：[[LLM-Wiki模式]], [[summary-llm-wiki-idea]]
- 生成概述页：[[overview.md]]

## [2026-04-16] lint | 首次全库检查
- 孤立页：无
- 矛盾：无
- 报告：lint-reports/lint-20260416.md
```

## 4. wiki/overview.md（知识库总览，完整模板）
```markdown
---
title: LLM Wiki 总览
type: overview
created: 2026-04-16
updated: 2026-04-16
sources: [raw/articles/llm-wiki.md]
links: [[LLM-Wiki模式]], [[RAG]], [[comparison-llm-wiki-vs-rag]]
tags: [LLM,知识库,RAG]
---

# LLM Wiki 总览
## 核心思想
用LLM**增量构建持久化Wiki**，替代传统RAG的临时检索，实现知识复利积累。

## 三层架构
1. raw/：原始事实源（只读）
2. wiki/：LLM维护的结构化MD文件
3. schema/：LLM行为规则

## 核心操作
- Ingest：摄入源→生成摘要→更新Wiki
- Query：查询→合成答案→归档新页
- Lint：定期健康检查→修复问题

## 适用场景
个人成长、学术研究、书籍阅读、团队知识库、竞品分析等。
```

## 5. wiki/entities/LLM.md（实体页完整模板）
```markdown
---
title: LLM
type: entity
created: 2026-04-16
updated: 2026-04-16
sources: [raw/articles/llm-wiki.md]
links: [[RAG]], [[LLM-Wiki模式]]
tags: [AI,模型]
---

# LLM（大语言模型）
## 定义
用于理解与生成自然语言的深度学习模型。

## 核心能力
- 文本理解/生成
- 信息提取/整合
- 跨文档合成
- Wiki自动化维护

## 关联概念
[[RAG]]、[[LLM-Wiki模式]]

## 来源依据
raw/articles/llm-wiki.md
```

## 6. wiki/concepts/LLM-Wiki模式.md（概念页完整模板）
```markdown
---
title: LLM-Wiki模式
type: concept
created: 2026-04-16
updated: 2026-04-16
sources: [raw/articles/llm-wiki.md]
links: [[LLM]], [[RAG]], [[comparison-llm-wiki-vs-rag]]
tags: [知识库,AI工具]
---

# LLM-Wiki模式
## 定义
LLM自动增量构建、维护持久化结构化Wiki的知识库模式。

## 核心差异（vs传统RAG）
- 知识可积累、非临时拼接
- 交叉引用预先建立
- 矛盾自动标记
- 一次编译、持续更新

## 架构
raw源 → LLM维护wiki → schema规则

## 价值
消除人工维护负担，知识持续复利增长。
```

## 7. wiki/summaries/summary-llm-wiki-idea.md（摘要页完整模板）
```markdown
---
title: LLM-Wiki思想摘要
type: summary
created: 2026-04-16
updated: 2026-04-16
sources: [raw/articles/llm-wiki.md]
links: [[LLM-Wiki模式]], [[RAG]]
tags: [摘要]
---

# LLM-Wiki思想摘要
## 源信息
文件名：llm-wiki.md
类型：理念文档

## 核心观点
1. 传统RAG无知识积累，每次重新检索
2. LLM-Wiki构建持久化、可复利的Wiki
3. 三层架构：raw源、wiki、schema
4. 三大操作：Ingest/Query/Lint
5. LLM负责维护，人类负责决策

## 对知识库的更新
新增[[LLM-Wiki模式]]概念，补充[[LLM]]与[[RAG]]关联。
```

## 8. wiki/comparisons/comparison-llm-wiki-vs-rag.md（对比页完整模板）
```markdown
---
title: LLM-Wiki vs 传统RAG
type: comparison
created: 2026-04-16
updated: 2026-04-16
sources: [raw/articles/llm-wiki.md]
links: [[LLM-Wiki模式]], [[RAG]]
tags: [对比]
---

# LLM-Wiki vs 传统RAG
| 维度 | LLM-Wiki | 传统RAG |
|------|----------|---------|
| 知识积累 | 持久化、复利增长 | 临时检索、无积累 |
| 交叉引用 | 预先建立 | 无 |
| 矛盾检测 | 自动标记 | 无 |
| 维护成本 | LLM自动维护 | 人工/无维护 |
| 查询效率 | 直接读取合成 | 重新检索拼接 |

## 结论
LLM-Wiki更适合长期深度知识沉淀，传统RAG适合临时问答。
```

## 9. wiki/lint-reports/lint-20260416.md（检查报告完整模板）
```markdown
# LLM Wiki 健康检查报告
date: 2026-04-16
scope: 全库

## 检查结果
1. 矛盾内容：无
2. 过期结论：无
3. 孤立页面：无
4. 缺失概念页：无
5. 缺失交叉引用：无

## 建议
- 持续按单源Ingest模式更新
- 每10次Ingest执行一次Lint
- 新增源后及时核对摘要准确性
```

---

# 三、关键补充（原文提及，上版遗漏）
## 1. Obsidian配置（原文核心工具）
- 附件路径：`raw/assets/`
- 快捷键：`Ctrl+Shift+D` 下载本地图片
- 插件：Marp（幻灯片）、Dataview（动态查询）
- 视图：Graph View（查看知识关联）

## 2. 可选工具qmd（原文本地搜索）
```bash
# 安装qmd
brew install tobi/tap/qmd
# LLM调用搜索
qmd search "关键词" wiki/
```

---

# 四、复核修正点
1. **严格对齐原文**：删除冗余CLI工具，保留原文核心三层+index/log+schema
2. **MD文件可直接执行**：所有模板完整、格式统一，LLM复制即可用
3. **日志/索引格式**：完全遵循原文的前缀与分类规范
4. **职责边界**：明确LLM只维护wiki/，不碰raw/
5. **知识复利**：强化Query答案自动归档为wiki页面的规则

