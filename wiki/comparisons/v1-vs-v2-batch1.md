---
title: v1 vs v2 (Batch 1) - 知识构建对比 / Comparison
type: comparison
comparisons:
  - "SiliconBrain-v1"
  - "SiliconBrain-v2"
comparisons_type: "mutual"
created: 2026-04-17
updated: 2026-04-17
sources:
  - "wiki/index.md"
  - "wiki_v2/index.md"
  - "wiki/summaries/CESAR.md"
  - "wiki_v2/summaries/CESAR.md"
  - "wiki/summaries/AGENTGEN.md"
  - "wiki_v2/summaries/AGENTGEN.md"
  - "wiki/summaries/LLM-PlanningSurvey.md"
  - "wiki_v2/summaries/LLM-PlanningSurvey.md"
  - "wiki/summaries/CorefInst.md"
  - "wiki_v2/summaries/CorefInst.md"
  - "wiki/summaries/AutoDroid.md"
  - "wiki_v2/summaries/AutoDroid.md"
links:
  - [[entities/CESAR]]
  - [[entities/AGENTGEN]]
  - [[LLM-PlanningSurvey]]
  - [[entities/CorefInst]]
  - [[entities/AutoDroid]]
  - [[agentgen-vs-planning-survey]]
  - [[cesar-vs-corefinst-instruction]]
  - [[index]]
tags:
  - "comparison"
  - "batch1"
  - "v1-vs-v2"
---
# v1 vs v2（Batch 1）知识构建对比 / Comparison

## 对比范围 / Scope

- 论文范围：CESAR、LLM-PlanningSurvey、AGENTGEN、CorefInst、AutoDroid
- 对比对象：`wiki/`（旧版） vs `wiki_v2/`（重建版）
- 重点：结构质量、知识组织、内容密度、可维护性

## 结构与可维护性 / Structure & Maintainability

| 维度              | v1           | v2                                   |
| --------------- | ------------ | ------------------------------------ |
| frontmatter 规范性 | 存在行内数组与格式不一  | 统一 block list 结构                     |
| 页面类型完整度         | 以 summary 为主 | summary/concept/entity/comparison 闭环 |
| 索引与日志联动         | 有基础索引        | index/overview/log 三页联动更明确           |
| 链接可检查性          | 部分命名不一致      | 统一双中括号链接形式，便于自动检查                    |

## 内容组织 / Content Organization

| 维度 | v1 优势 | v2 优势 |
|---|---|---|
| 单页叙事深度 | 部分 summary 叙述更长、更像论文笔记 | 结构化更强，信息定位更快 |
| 跨页知识连接 | 连接较松散 | 概念与实体映射更清晰 |
| 对比知识沉淀 | 对比页较少 | 新增专题 comparison 页，便于横向研究 |
| 可追溯证据 | 有但分散 | 统一保留 extracted_validation 引用模式 |

## 两个版本优缺点 / Pros & Cons

### v1 优点
1. 叙述更自然，部分页面有更强的背景展开。
2. 对读者友好，适合首次浏览单篇论文。
3. 少量页面包含更细粒度方法细节。

### v1 缺点
1. 元数据格式不统一，批处理与 lint 成本高。
2. 跨页面命名/链接规则不够一致。
3. 对比视图不足，难支持体系化增量维护。

### v2 优点
1. frontmatter、链接、索引结构统一，便于自动化维护。
2. 主题抽象更明确（如 LLM-Agent-Planning 主轴）。
3. comparison 页面加强跨论文连接，支持研究型检索。
4. summary 增加方法要点、实践启发、局限等区块，结构完整度更高。

### v2 缺点
1. 早期版本曾出现属性格式回归，流程容错需加强。
2. 风格偏结构化，阅读体验较“笔记化叙述”稍弱。
3. 个别术语页仍可继续补充公式级细节与负例分析。

## 结论 / Recommendation

- 以 v2 作为后续主维护版本更合适：规范性、可扩展性、自动化可检性更好。
- 吸收 v1 长处：对关键页面继续补充“背景解释 + 方法细节 + 失败模式”，保持可读性与研究深度。
- 后续可采用“v2 结构模板 + v1 风格增强”混合策略。
