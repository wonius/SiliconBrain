# Hygiene Check: PDF → Extracted TXT Migration

**检查日期**: 2026-04-21
**检查类型**: Hygiene Gate - PDF 引用清理
**检查范围**: wiki/summaries/ 全部摘要

---

## 执行摘要

本次 hygiene check 发现 **17 篇摘要已成功迁移** PDF→TXT 路径，**20 篇摘要引用了不存在的 PDF**。

### 已修复（17 篇）✅

| 摘要页 | 状态 |
|--------|------|
| AgentReuse.md | ✅ 全部 3 处已迁移 |
| ConRepTransfer.md | ✅ Sources 已迁移 |
| CzechAnaphora.md | ✅ Sources 已迁移 |
| EM-LLM.md | ✅ 全部 3 处已迁移 |
| Faithfulness-context.md | ✅ Sources 已迁移 |
| HiAttention.md | ✅ Sources 已迁移 |
| ImprovingCoref.md | ✅ Sources 已迁移 |
| IntentClass.md | ✅ Sources 已迁移 |
| LLM-Advocacy.md | ✅ Sources 已迁移（2处） |
| LLM-PlanningSurvey.md | ✅ Sources 已迁移 |
| LongContext.md | ✅ Sources 已迁移 |
| MultiDocDialog.md | ✅ Sources 已迁移 |
| OLViT.md | ✅ Sources 已迁移 |
| OverRefusal.md | ✅ Sources 已迁移 |
| PromptChain.md | ✅ Sources + Raw Path 已迁移 |
| SkillRouter.md | ✅ Sources + Raw Path 已迁移 |
| TaskMatters.md | ✅ Sources + Raw Path 已迁移 |

---

## 待处理摘要（20 篇）⚠️

这些摘要引用的 PDF 文件在 `raw/papers/` 中不存在，需要人工决策：

### A. PDF 已不存在（17 篇）— 建议删除摘要或恢复 PDF

| 摘要页 | 引用 PDF | 建议操作 |
|--------|----------|----------|
| CodeWatcher.md | `ToolRAG_tool_usage_2510.11536.pdf` | 删除摘要 |
| cyclical-urban-planning.md | `ToolBench_planning_2412.20505.pdf` | 删除摘要 |
| EfficientLM.md | `EfficientLM_query_understanding_2501.01711.pdf` | 删除摘要 |
| FaithfulnessUnderConflict.md | `FaithfulnessUnderConflict_context_modeling_2603.04814.pdf` | 删除摘要 |
| GQR.md | `高效远程_query_understanding_2405.19749.pdf` | 删除摘要 |
| InContextExemplars.md | `InContextExemplars_context_modeling_2311.03498.pdf` | 删除摘要 |
| LinkedIn-QueryUnderstanding.md | `MultimodalContext_query_understanding_2509.09690.pdf` | 删除摘要 |
| llm-map.md | `AppAgent_planning_2503.17309.pdf` | 删除摘要 |
| LM-anaphora.md | `LM-anaphora_anaphora_resolution_2308.14870.pdf` | 删除摘要 |
| LM-size.md | `LM-size_anaphora_resolution_2404.14883.pdf` | 删除摘要 |
| MeaningBeyondTC.md | `MeaningBeyondTC_anaphora_resolution_2502.14119.pdf` | 删除摘要 |
| MultiLLMAgent.md | `视觉模型_query_understanding_2401.07324.pdf` | 删除摘要 |
| mumath-code.md | `WebGpt_tool_usage_2405.07551.pdf` | 删除摘要 |
| OmniRAG.md | `MultimodalLLM_query_understanding_2506.21384.pdf` | 删除摘要 |
| QueryUnderstanding-CIS.md | `VideoAction_query_understanding_2504.06356.pdf` | 删除摘要 |
| StruQ.md | `VideoDiffusion_query_understanding_2402.06363.pdf` | 删除摘要 |
| ToolCaller.md | `ToolCaller_tool_usage_2406.12276.pdf` | 删除摘要 |

### B. PDF 存在但未提取（2 篇）— 建议执行 PDF 提取

| 摘要页 | 引用 PDF | 当前状态 | 建议操作 |
|--------|----------|----------|----------|
| ToolBench-tool.md | `ToolBench-tool_tool_usage_2406.01698.pdf` | PDF 存在，无 extracted txt | 提取 PDF → `extracted/ToolBench-tool_tool_usage_2406.01698.txt` |
| WeakToolLearners.md | `WeakToolLearners_planning_2401.07324.pdf` | PDF 存在，无 extracted txt | 提取 PDF → `extracted/WeakToolLearners_planning_2401.07324.txt` |

### C. ZeroLeak.md — PDF 不存在，特殊标记

| 摘要页 | 引用 PDF | 建议操作 |
|--------|----------|----------|
| ZeroLeak.md | `ZeroLeak_tool_usage_2308.13062.pdf` | 删除摘要（PDF 不存在） |

---

## Hygiene Gate 通过项 ✅

- ❌ 编码污染检查（U+FFFD replacement character）：无
- ❌ 占位符残留（placeholder/TODO/Summarize/待补充）：无
- ✅ frontmatter 与 Sources 一致性：已修复的 17 篇全部通过

---

## 根因分析

1. **历史遗留问题**：v2 格式迁移前（Batches 1-6）生成的摘要直接引用了 `raw/papers/*.pdf` 路径
2. **PDF 删除但摘要未清理**：部分 PDF 被删除后，相关摘要未及时删除或更新
3. **PDF 存在但未提取**：ToolBench-tool 和 WeakToolLearners 的 PDF 存在但未运行提取流程
4. **文件名命名混淆**：
   - `FaithfulnessUnderConflict` vs `Faithfulness-context` — 是两份不同的论文
   - `ToolBench_planning` vs `ToolBench-tool_tool` — 是两份不同的论文

---

## 建议操作

### 立即执行（可自动完成）
1. 删除 A 类 17 篇 + ZeroLeak.md，共 **18 篇摘要**（PDF 已不存在，摘要无源可溯）
2. 对 B 类 2 篇执行 PDF 提取，然后更新路径

### 待确认
3. 删除 18 篇摘要后，清理 wiki/index.md 和 wiki/log.md 中相关引用

---

*报告生成时间：2026-04-21*
