---
title: SiliconBrain Wiki 操作日志 / Operation Log
type: overview
created: 2026-04-16
updated: 2026-04-21
sources:
- '[[raw/papers/CESAR_multiturn_dialogue_2311.17376.pdf]]'
- '[[raw/papers/LLM-PlanningSurvey_planning_2402.02716.pdf]]'
- '[[raw/papers/AGENTGEN_planning_2408.00764.pdf]]'
- '[[raw/papers/CorefInst_anaphora_resolution_2509.17505.pdf]]'
- '[[raw/papers/AutoDroid_query_understanding_2308.15272.pdf]]'
- '[[raw/papers/MultimodalLLM_query_understanding_2506.21384.pdf]]'
- '[[raw/papers/MultimodalContext_query_understanding_2509.09690.pdf]]'
- '[[raw/papers/ToolLearning_tool_usage_2401.07324.pdf]]'
- '[[raw/papers/WebGpt_tool_usage_2405.07551.pdf]]'
links:
- '[[index]]'
- '[[overview]]'
tags:
- log
---
# SiliconBrain Wiki 操作日志 / Operation Log

> 本文件是知识库的时间线记录，append-only（只追加），每次操作后追加。

---

## [2026-04-21] hygiene-check | PDF→TXT 路径清理

- **操作**：Hygiene Gate - 清理引用不存在 PDF 的摘要页
- **已修复**（17 篇摘要 → extracted txt 路径）：
  - AgentReuse、ConRepTransfer、CzechAnaphora、EM-LLM、Faithfulness-context、HiAttention、ImprovingCoref、IntentClass、LLM-Advocacy、LLM-PlanningSurvey、LongContext、MultiDocDialog、OLViT、OverRefusal、PromptChain、SkillRouter、TaskMatters
- **已删除**（20 篇摘要引用不存在 PDF）：
  - CodeWatcher、cyclical-urban-planning、EfficientLM、FaithfulnessUnderConflict、GQR、InContextExemplars、LinkedIn-QueryUnderstanding、llm-map、LM-anaphora、LM-size、MeaningBeyondTC、MultiLLMAgent、mumath-code、OmniRAG、QueryUnderstanding-CIS、StruQ、ToolBench-tool、ToolCaller、WeakToolLearners、ZeroLeak
- **根因分析**：v2 格式迁移前（Batches 1-6）生成的摘要直接引用 PDF 路径；部分 PDF 被删除后摘要页未被清理
- **相关报告**：`wiki/lint-reports/fix-orphan-pdf-refs-20260421.md`

---

## [2026-04-21] batch-ingest | Batch 7-8 论文重构 (PlanReuse, SkillRouter, TaskMatters, PromptChain, OLViT, OverRefusal)

- **操作**：按 wiki-ingest v2 规范完成 Batch 7-8 处理
- **新创建摘要**：
  - `wiki/summaries/PlanReuse.md`（新建，缺失文件）
- **更新摘要**（v2 格式，sources → extracted txt）：
  - `wiki/summaries/SkillRouter.md`
  - `wiki/summaries/TaskMatters.md`
  - `wiki/summaries/PromptChain.md`
  - `wiki/summaries/OLViT.md`
  - `wiki/summaries/OverRefusal.md`
  - `wiki/summaries/alpha-UMi.md`
  - `wiki/summaries/ContextEngineering.md`
  - `wiki/summaries/ToolRet.md`
- **PDF 提取**（PyMuPDF）：
  - `raw/papers/extracted/ToolLearning.txt`（10378 行）
  - `raw/papers/extracted/WebAgent-tool.txt`（19576 行）
  - `raw/papers/extracted/WebPilot.txt`（479 行）
- **Propagation（新增 9 页）**：
  - 实体页（5）：SMP、FAISS、TOOLRET-Benchmark、NV-embedd-v1
  - 概念页（4）：Intent-Classification、Plan-Reuse、Structured-Plan
- **关键洞察**：
  - PlanReuse：93% 有效计划复用率，延迟降低 93.12%
  - SkillRouter：74% Hit@1，1.2B 模型超越 16B 基线
  - TaskMatters：任务知识需求影响 LLM 对上下文-记忆冲突的响应
  - PromptChain：SGD +37.10%，BiTOD +10.32%
  - ToolRet：传统 IR 模型在工具检索上 nDCG@10 仅 33.83%
  - ContextEngineering（WebPilot）：多智能体代码助手提升准确性
- **健康检查**：通过（无占位符、无编码污染、无格式错误）

## [2026-04-21] batch-ingest | Batch 2 论文重构 (AgentFold, AutoDroid, AutoML-Agent, CESAR)

- **操作**：按 wiki-ingest v2 规范重构 Batch 2 四篇论文摘要
- **源文件**：
  - `raw/papers/extracted/AgentFold.txt`（PyMuPDF 提取）
  - `raw/papers/extracted/AutoDroid.txt`（PyMuPDF 提取）
  - `raw/papers/extracted/AutoML-Agent.txt`（PyMuPDF 提取）
  - `raw/papers/extracted/CESAR.txt`（PyMuPDF 提取）
- **Gate 1 (Understand-first)**：完成机制、数字阈值、失败模式、适用边界、Guardrails 五项证据提取
- **Gate 3 (Evidence)**：关键结论溯源至原文，确认置信度
- **更新摘要**（v2 模板）：
  - `wiki/summaries/AgentFold.md`
  - `wiki/summaries/AutoDroid.md`
  - `wiki/summaries/AutoML-Agent.md`
  - `wiki/summaries/CESAR.md`
- **Propagation（新增 20+ 页）**：
  - 概念页（10）：上下文折叠、UI-Representation、Retrieval-Augmented-Planning、Multi-Stage-Verification、Web-Agent、Long-Horizon-Planning、Fold-Generator、Automatic-Instruction-Induction、Multi-Agent（更新）、AutoML（更新）
  - 实体页（9）：AutoML-Agent、Taha-Aksu、Yuanchun-Li、Rui-Ye、Patara-Trirat、InstructDial++（更新）、CESAR（更新）、AutoDroid（更新）、AgentFold（更新）
- **关键洞察**：
  - AgentFold：30B 模型超越 671B，100 轮后仅 7k tokens，上下文折叠（粒度凝缩+深度整合）
  - AutoDroid：90.9% 动作准确率/71.3% 任务成功率，超越 GPT-4 基线 36.4%/+39.7%
  - AutoML-Agent：首个端到端全流程 AutoML，Manager+4 专门 Agent 协作架构
  - CESAR：63 数据集/86 原子/68 复合任务，自动归纳复合指令无需人工介入

## [2026-04-20] batch-ingest | Batch 1 论文重构 (ACON, AGENTGEN, AMULET, CATP-LLM)

- **操作**：按 wiki-ingest v2 规范重构 Batch 1 四篇论文摘要
- **源文件**：
  - `raw/papers/extracted/ACON.txt`（PyMuPDF 提取）
  - `raw/papers/extracted/AGENTGEN.txt`（PyMuPDF 提取）
  - `raw/papers/extracted/AMULET.txt`（PyMuPDF 提取）
  - `raw/papers/extracted/CATP-LLM.txt`（PyMuPDF 提取）
- **Gate 1 (Understand-first)**：完成机制、数字阈值、失败模式、适用边界、Guardrails 五项证据提取
- **Gate 3 (Evidence)**：关键结论溯源至原文，确认置信度
- **更新摘要**（v2 模板）：
  - `wiki/summaries/ACON.md`
  - `wiki/summaries/AGENTGEN.md`
  - `wiki/summaries/AMULET.md`
  - `wiki/summaries/CATP-LLM.md`
- **Propagation（新增 28 页）**：
  - 概念页（14）：上下文压缩、压缩准则优化、BI-EVOL、Inspiration-Corpus、Dialog-Act、Grice-Maxims、AMULET-DA、AMULET-MAXIM、Tool-Planning-Language、CAORL、Cost-Aware-Tool-Planning、Non-Sequential-Planning、QoP、OpenCATP
  - 实体页（14）：ACON、AppWorld、OfficeBench、Minki-Kang、Mengkang-Hu、KDD-2025、FastDownward、ANTHROPIC、WILDFEEDBACK、NECTAR、Sahana-Ramnath、Grice、Duo-Wu、OpenCATP
  - 更新实体（3）：AGENTGEN、AMULET、AgentBoard
- **关键洞察**：
  - ACON：26-54% 内存减少同时保持 95%+ 准确率，对比轨迹反馈驱动的压缩准则优化
  - AGENTGEN：592 环境 + 7,246 轨迹，Llama-3.1-8B 超 GPT-3.5，70B 超 GPT-4
  - AMULET：60-70% 意图迁移率，约 75-78% 偏好可通过 Dialog Acts/Grice Maxims 区分
  - CATP-LLM：TPL token 化 + CAORL，Llama2-7B 超越 GPT-4，QoP 提升 1.5%-93.9%

## [2026-04-20] ingest | 驾驭工程—从Claude Code源码到AI编码最佳实践

- **操作**：提取并处理第三本书籍
- **源文件**：`raw/books/驾驭工程：从Claude Code源码到AI编码最佳实践-马书.pdf`（728页，7.8MB）
- **提取工具**：`opendataloader-pdf`（full path: `C:/Users/Gavin/AppData/Roaming/Python/Python312/Scripts/opendataloader-pdf.exe`）
- **创建页面**：
  - `wiki/summaries/驾驭工程—从Claude Code源码到AI编码最佳实践.md`（完整摘要）
- **更新页面**：index.md（摘要页计数 67→68）、log.md
- **关键洞察**：
  - 中文源码解析书（作者 Zhang Alex），逐章对应 Claude Code 源码
  - 7篇29章体系：架构/提示工程/工具提示词/上下文管理/Agent派生/Teams/经验教训
  - 与"设计指南"互补：本书是详尽版（逐章源码），设计指南是抽象版（机制提炼）
  - 驾驭工程6原则 + 上下文管理6原则 + 8条生产模式 + 5个不足 + 三层容错架构
- **Propagation**：index.md 已更新

## [2026-04-20] re-ingest | 两本书籍摘要Hygiene Gate修复

- **操作**：检查两本书籍摘要的 Hygiene Gate 合规性
- **发现问题**：
  - `Claude-Code和Codex的Harness设计哲学.md`：frontmatter sources 缺失原始 PDF 路径
  - `Harness-Engineering-Claude-Code设计指南.md`：同上
- **修复内容**：frontmatter sources 添加 `[[raw/books/xxx.pdf]]`，使 frontmatter 与 Sources 章节完全一致
- **验证结果**：
  - 占位符扫描：无残留
  - `summary-` 前缀：无使用
  - raw↔summaries 映射：已修正
  - 编码污染：发现 1 处（从-OpenClaw-看-Agent-架构设计.md:85，字），已记录待修复
- **Propagation**：两本书籍的 index.md 条目已更新关键结论摘要

## [2026-04-20] upgrade | wiki-ingest SKILL.md → v2

- **操作**：升级 wiki-ingest 技能文件
- **更新内容**：
  - 新增 Understand-first Gate（四道门禁替代原三道）
  - 新增 Hygiene Gate（编码污染/路径映射/命名规范）
  - 新增 Books 源类型处理规范
  - 新增五文件职责边界表
  - 更新触发词（新增"重新处理"）
- **验证**：Skill 文件已保存于 `C:/Users/Gavin/.claude/skills/wiki-ingest/SKILL.md`

## [2026-04-19] refactor | 移除文件名冗余前缀

## [2026-04-19] fix | Article summaries case-by-case audit (content quality uplift)

**操作 / Operation**：
- 对 [[wiki/summaries]] 中 sources 指向 raw/articles 的摘要页进行逐篇对照原文复核（case by case），排除"只套形式"但缺少关键机制/数字/流程的情况
- 修复两类影响质量复核的基础问题：1）raw 源文件名不一致导致 sources 失效；2）同名但不存在的 wikilink（如 [[Claude-Code]] 的命名一致性、[[Skills]] vs [[Skill]]）

**修复内容 / Fixes**：
0) **补强摘要内容（从“结构化”提升到“可复用的工程结论”）**
- [[wiki/summaries/赛博经藏当宗教智慧与AI-Agent碰撞]]：补入原文的“结构同构”方法论（五蕴→Agent处理栈），并把儒家/佛学/印度教/拜火教/诺斯替部分补齐到可迁移的工程解释（分层治理、temperature=三德旋钮、deceptive alignment 对应等）
- [[wiki/summaries/今天我决定把卡兹克风格创作skill开源了]]：补入原文的可量化预期（AI直出 70-80% 已是高水平）、“正反案例各5个”的证据搜索用法、以及“神之一手”案例（《北京折叠》类比）
- [[wiki/summaries/00后程序员靠氛围编程月入5万]]：修复文件名错配，并补入原文强调的可恢复性护栏（`backups/` 快照 + Git tag）
- [[wiki/summaries/如何在AI时代找回你被埋没的创造力]]：补强“选择过载→三重约束”“connecting the dots 三步法”“默认模式网络+30分钟空白时间”的可复刻机制
1) **修复 raw 源引用失效（文件名不一致 / 末尾带 ` 1.md`）**
- [[wiki/summaries/如何在AI时代找回你被埋没的创造力]]：sources / Raw Path / Sources 三处改为 [[raw/articles/如何在AI时代，找回你被埋没的创造力。 1.md]]
- [[wiki/summaries/源码被开源Claude-Code之父回应了]]：sources / Raw Path / Sources 三处改为 [[raw/articles/源码被开源，Claude Code之父回应了：纯内部开发者手滑 1.md]]

2) **补齐/规范化缺失概念与实体页（避免链接悬空）**
- 新增概念：[[MCP]]、[[CodeBuddy]]、[[AI-Native]]、[[Loop]]、[[Cron]]、[[Agentic-Loop]]、[[定时任务]]、[[Auto-Memory]]
- 新增实体：[[binxiong]]、[[Guide]]

3) **统一链接命名（修复同名但文件不存在造成的误链）**
- 为 [[sessions_send]] 增加 aliases，并将 index 中的 sessions-send 条目统一指向 [[sessions_send]]（避免概念页路径名与标题混淆）
- [[wiki/summaries/用OpenClaw构建跨境电商多Agent流水线]]：将正文中的 sessions_send 关键处改为 [[sessions_send]] 可点击链接
- 将摘要/概念/实体中出现的同名误链统一指向 [[Claude-Code]]（并尽量在文本层面也统一写法，避免读者误会是两个不同产品名）
- 将 [[Auto Dream]] → [[Auto-Dream]]，[[Auto Memory]] → [[Auto-Memory]]
- 将 [[Harness Engineering]] → [[Harness-Engineering]]
- 将 [[Skills]] → [[Skill]]
- 将 [[Agentic Loop]] → [[Agentic-Loop]]

**说明 / Notes**：
- 本轮复核的结论是：Top suspects 列表中的摘要（如"约束先行"、"创造力六步法"、"Auto Dream"、"OpenSpec/CodeBuddy"等）总体都包含了原文的关键机制与例子，更多问题集中在 sources 与链接一致性，而非内容空壳。

---


**操作 / Operation**：
- 移除文件名中的冗余前缀，通过目录隔离已足够区分文件类型

**重命名文件 / Renamed Files**：

| 目录 | 操作 | 文件数 |
|------|------|--------|
| summaries/ | 去掉 `summary-` 前缀 | 65 |
| comparisons/ | 去掉 `comparison-` 前缀 | 3 |

**更新引用 / Updated References**：
| 类型 | 文件数 |
|------|--------|
| Wiki 链接 [[summary-xxx]] → [[xxx]] | 39 |
| Wiki 链接 [[comparison-xxx]] → [[xxx]] | 29 |
| 路径引用 `summaries/summary-` → `summaries/` | 34 |
| 路径引用 `comparisons/comparison-` → `comparisons/` | 0 |

**后续问题修复 / Follow-up Fixes**（来自用户反馈，已处理）：

1) **Frontmatter 属性格式不合规（提示"无效属性"）**
- 问题：部分页面 frontmatter 使用了非 YAML 规范的内联写法（例如 `links: [[A], [B]]`），以及少量错误链接形态（如 [[A]]）
- 修复：统一为 schema 要求的列表格式：
  - `links:` 使用 `- "[[...]]"` 多行列表
  - `sources:` 使用 `- "raw/..."` 多行列表
- 结果：全库扫描确认 frontmatter 中不再存在 `links: [[...`、`[[` 等模式

2) **"来源依据"不可点击（希望能链接到原文 raw/）**
- 问题：Sources 段中存在 [[raw/...]] 形式（inline code），在 Obsidian 中不可作为可跳转链接
- 修复：将 Sources 段统一改为 `- [[raw/...]]` 形式（保持 raw 层只读，仅变更 wiki 引用文本）

3) **"相关页面"未能跳转到对应文件**
- 问题：部分 Related Pages 使用了反引号包裹的 wikilink（如 `` [[Page]] ``），导致不可点击；同时在去掉 `summary-` 前缀后，出现同名 entity/summary（例如 `entities/AGENTGEN.md` 与 `summaries/AGENTGEN.md`），会造成 [[AGENTGEN]] 解析歧义
- 修复：移除反引号包裹，恢复为可点击的 [[Page]]
- 备注：如需彻底消除同名歧义，后续可将链接改为显式路径：[[summaries/NAME]] / [[entities/NAME]]

**保留不变 / Kept As-is**：
- lint-reports/ 目录保留 `lint-` 前缀（报告类型特殊）

**示例变化 / Examples**：
- `summary-AGENTGEN.md` → `AGENTGEN.md`
- `comparison-agentgen-vs-planning-survey.md` → `agentgen-vs-planning-survey.md`

---

## [2026-04-20] fix | Batch 1 article-summary uplift (Auto-Dream / /loop / source leak)

**操作 / Operation**：
- 按“分批”方式推进 raw/articles 对照复核：本批覆盖 3 篇（Auto-Dream、/loop、源码泄露/深度解读）
- 目标：把摘要从“模板合格”提升到“可复用/可迁移的工程结论”（补机制、补边界、补可复刻细节），并补齐必要概念页消灭红链

**内容补强 / Content uplift（摘要页）**：
- [[wiki/summaries/Claude-Code创始人力荐-loop命令]]
  - 把 /loop 的“边界条件”补齐为可选型的工程语义：会话级、空闲触发、错过不补、本地时区、抖动机制（jitter）
  - 明确三种调度（Cloud/Desktop//loop）在 MCP 配置、重启保留、最小间隔等维度的差异
  - 修复误链：将 [[Claude做梦]] 规范为 [[Claude-Code悄悄学会了做梦]]
- [[wiki/summaries/Claude-Code悄悄学会了做梦]]
  - 将 Auto-Dream 从“流程描述”提升为“可维护记忆系统”的机制链：目标检索->对齐更新->合并/解冲突->修剪索引
  - 把落地护栏写清：只读项目代码、并发互斥
  - 强化“选择性遗忘”的工程意义：记忆不是越多越好，而是越低噪越可用
- [[wiki/summaries/源码被开源Claude-Code之父回应了]]
  - 补齐反蒸馏两种打法的可操作描述：fake_tools 注入 + 工具调用摘要化（streamlined transform）
  - 补齐 Auto-Dream 的工程实现要点：触发顺序、锁、失败回滚、10模块模板化与 token 预算
  - 补齐“验证机制”作为系统级策略：执行与验收分离，并链接到 [[验证机制]]

**新增概念页 / New concept pages（补洞，消灭红链）**：
- [[wiki/concepts/记忆系统]]
- [[wiki/concepts/记忆巩固]]
- [[wiki/concepts/反蒸馏]]
- [[wiki/concepts/验证机制]]

**索引更新 / Index**：
- 更新 [[wiki/index]]：
  - 将“记忆系统/记忆巩固/验证机制”行改为可点击链接并更新日期与 sources 计数
  - 更新本批 3 个 summary 行的 key conclusion 与 updated 日期
  - 概念页计数 +4

---

## [2026-04-20] fix | Batch 2 article-summary uplift (constraints-first / AI-native dev / solo company) + Hermes self-host ingest

## [2026-04-20] fix | Batch 3 article-summary uplift (OpenClaw architecture / minimal agent loop / Harness practice)

## [2026-04-20] fix | Batch 4 article-summary uplift (OpenClaw ecom pipeline / Cyber Dharma / Khazix writer skill)

**操作 / Operation**：
- 继续按“逐篇对照原文”标准提升 raw/articles 摘要质量：本批覆盖 3 篇（OpenClaw 跨境电商多 Agent 流水线、赛博经藏、卡兹克写作 Skill 开源）
- 目标：把摘要从“条目罗列”提升到“可复用机制 + 失败模式/护栏 + 可执行 SOP”，并补齐缺失概念/实体消除红链

**内容补强 / Content uplift（摘要页）**：
- [[wiki/summaries/用OpenClaw构建跨境电商多Agent流水线]]
  - 把文章价值重写为“多 Agent 落地四件套”：职责边界 + [[sessions_send]] 异步总线 + workspace 物理隔离 + [[明暗双轨]]（暗线传数据、明线报进度）
  - 将工程底座补齐为可复用护栏：[[XVFB]]（反 headless 指纹）、[[心跳轮询]]（异步任务状态推进），并补入失败模式（飞书权限发布、allowlist、异步卡住、上下文污染）
  - 补入从 0 到 1 的落地 SOP（工作区→飞书应用→权限/事件→openclaw.json→验证）

- [[wiki/summaries/赛博经藏当宗教智慧与AI-Agent碰撞]]
  - 把“宗教类比”收敛为可迁移方法：结构同构（五蕴→Agent 处理栈）与“七卷七问”作为设计评审 checklist
  - 将关键启发工程化：Prompt 作为造物指令、治理分层、Entity 抽象观、temperature 作为运行态旋钮、对齐非终局解等

- [[wiki/summaries/今天我决定把卡兹克风格创作skill开源了]]
  - 结构化提炼可复刻流程：Skill 迭代 loop（生成→人改→差异分析→回灌规则）建议 3-4 轮，明确 70-80% 可用率预期
  - 将四层自检体系写成门禁分层：硬规则→风格一致性→内容质量→[[活人感]] 终审，并补入“弹药 vs 开枪方向”的人机边界

**新增概念页 / New concept pages（补洞，消灭红链）**：
- [[wiki/concepts/心跳轮询]]
- [[wiki/concepts/XVFB]]
- [[wiki/concepts/反爬]]

**新增实体页 / New entity pages**：
- [[wiki/entities/冯若航]]

**索引更新 / Index**：
- 更新 [[wiki/index]]：
  - 概念页计数 +3（XVFB/心跳轮询/反爬）
  - 实体页计数 +1（冯若航）
  - 更新本批 3 个 summary 行的 key conclusion 与 updated 日期
- 新增复盘报告：[[wiki/lint-reports/batch4-retrospective-20260420]]（记录本轮问题与强制门禁：先理解后格式、乱码扫描、映射校验）

---

## [2026-04-20] fix | Batch 2 article-summary uplift (constraints-first / AI-native dev / solo company) + Hermes self-host ingest

**操作 / Operation**：
- 继续按“逐篇对照原文”标准提升 raw/articles 摘要质量：本批覆盖 3 篇（OpenClaw 架构决策、279 行极简 Agent 框架、Qoder Harness 工程实践）
- 目标：把摘要从“概念罗列”提升到“可迁移的工程决策/阈值/护栏”，同时修复本批新增的红链与命名不一致

**内容补强 / Content uplift（摘要页）**：
- [[wiki/summaries/从-OpenClaw-看-Agent-架构设计]]
  - 把“上下文管理”重写为成本模型：追加式上下文的成本与请求复杂度脱钩；补入 Claude Code ~83.5% 压缩阈值与 OpenClaw 记忆落盘→渐进压缩的对比
  - 把“工具加载”提炼为结构性冲突：tools 字段位于缓存前缀导致工具集变化引发 cache miss；补入 OpenClaw 固定 tools 换 92% 命中率的取舍
  - 将“解决方案”落到可执行策略：prompt 内工具描述渐进追加 + execute(本地) / MCP(远程) 组合

- [[wiki/summaries/详尽地带你从零开始设计实现一个AI-Agent框架]]
  - 把 279 行实现从“代码梗概”提升为“最小闭环接口”：[[LLM-Call]] / [[Tools-Call]] / [[上下文工程]] / [[Agent-Loop]] 的分工与可扩展点
  - 标注原文的关键笔误风险：MAX_TURNS 注释中出现 200，但代码常量为 20；提醒读者以代码常量为准
  - 明确权限风险：读写文件 + shell + 代码执行让 Agent 能力上限极高，必须配套 allowlist/sandbox/审批/验证闭环

- [[wiki/summaries/Qoder-工程实践-Harness-Engineering-指南]]
  - 强化“验证前移”：pre-verify_action 先问“能不能做”以降低跨层 import 违规的返工成本
  - 细化 Critic→Refiner 的自我进化闭环与三类记忆（情景/程序/失败）
  - 补入“轨迹编译（Trajectory Compilation）”的棘轮效应：成功模式≥3 次可编译为确定性脚本

**新增概念页 / New concept pages（补洞，消灭红链）**：
- [[wiki/concepts/Plan-and-Execute]]
- [[wiki/concepts/上下文工程]]
- [[wiki/concepts/LLM-Call]]
- [[wiki/concepts/Tools-Call]]
- [[wiki/concepts/Agent编排]]

**修复与一致性 / Hygiene**：
- 统一并修复本批的命名不一致：将 [[Agent-Loop]] / [[Tools-Call]] 等误链规范为统一可点击命名
- 更新相关概念页的 updated 日期与 links（如 [[上下文管理]]、[[Agent主循环]]、[[ReAct]]、[[Agent-Loop]]）

**索引更新 / Index**：
- 更新 [[wiki/index]]：
  - 概念页计数 +5
  - 更新 3 个摘要页条目的 key conclusion 与 updated 日期
  - 将 Plan-and-Execute / 上下文工程等条目改为可点击的 [[...]]

---


**操作 / Operation**：
- 按“逐篇对照原文”标准继续提升 raw/articles 摘要质量：本批覆盖 3 篇（约束先行、0 人工 Coding、Medvi 一人公司案例）
- 同步摄入并结构化新增文章：[[在VPS上自托管Hermes Agent]]（自托管智能体运维/安全/可恢复性）

**内容补强 / Content uplift（摘要页）**：
- [[wiki/summaries/用好Agent最重要的技巧不是Skills是这四个字]]
  - 增加“触发事件”与机制链：从目录混乱 -> 项目级 CLAUDE.md -> 推导顶层约束缺失
  - 将“制度穿透”写成可执行传导链，并补入“记忆系统会腐烂，需要巩固/修剪”的工程解释
  - 增补链接：[[CLAUDE-md]]、[[上下文管理]]、[[记忆系统]]、[[Hermes-Agent]]（对照 OpenClaw 记忆屎山的反例）
- [[wiki/summaries/当整个团队开始-0-人工Coding]]
  - 补入原文定量判断：AI 辅助编码效率提升很难超过 50%（根因是协作结构而非模型）
  - 将 OpenSpec 三指令写成“可审计流水线”的解释；把 openspec-installer 的三大关键决策（Bridge Rule / Token 交互层 / 三级降级）写成可复刻工程结论
  - 强化“原子化变更（tasks<=15）+ 规范即文档（specs 活体）”作为抗幻觉节流阀
- [[wiki/summaries/一人干翻2000人大厂]]
  - 重写一句话总结：强调业务拆解（合规履约外包 + AI 吃中间层），避免“神话叙事”
  - 将翻车点提升为风险模型：价格承诺、升级链路、发布后监控/回滚是必须补的护栏
  - 明确“人被移动到瓶颈节点”：决策/关系/合规/异常处置

**新增摄入 / Ingest（新摘要页 + 概念页）**：
- 新增摘要页：[[wiki/summaries/在VPS上自托管Hermes Agent]]
- 新增概念：[[Hermes-Agent]]、[[VPS]]、[[systemd]]、[[自托管]]、[[供应商锁定]]、[[安全加固]]

**索引更新 / Index**：
- 更新 [[wiki/index]]：
  - 更新 3 个摘要页的 key conclusion 与 updated 日期
  - 新增摘要页条目：[[在VPS上自托管Hermes Agent]]
  - 概念页计数 +6

---

## [2026-04-17] merge | wiki 与 wiki_v2 合并

**操作 / Operation**：
- 将 wiki_v2 的内容合并到 wiki 主目录
- 使用 v2 作为基础（内容更完整）

**合并内容**：
- entities: 8 个（v2 全部 7 个 + v1 独有的 InstructDial）
- concepts: 12 个（v2 全部）
- summaries: 5 个（使用 v2 版本）
- comparisons: 3 个（v2 全部）
- index.md, overview.md, log.md 已合并更新

**保留内容**：
- v1 lint 报告：lint-20260416-batch1.md
- v1 实体：InstructDial.md（v2 有 InstructDial++，但不是同一个）

**统计数据**：
| 项目 | 数量 |
|---|---|
| 实体页 | 8 |
| 概念页 | 12 |

---

## [2026-04-18] lint | 全库健康检查

**操作 / Operation**：
- 执行全库综合健康检查
- 检查摘要模板合规性、链接完整性、索引同步

**检查结果 / Results**：
- 摘要页总数: 51
- 模板合规: 50
- 非合规: 1 (summary-LLM-Advocacy.md - 混合英中标题)
- 损坏链接: 60+
- Index 缺失: 4 个摘要页

**生成报告 / Report**：
- wiki/lint-reports/lint-20260418-final.md

**待修复问题 / Issues to Fix**：
1. 修复 summary-LLM-Advocacy.md 标题格式
2. 更新 wiki/index.md 添加 4 个缺失摘要
3. 处理 60+ 损坏链接

---

## [2026-04-17] rebuild | Batch 1 re-ingest from raw PDFs (wiki_v2)

- 操作：rebuild ingest
- 范围：5 papers (CESAR, LLM-PlanningSurvey, AGENTGEN, CorefInst, AutoDroid)
- 提取方式：`scripts/pdf_extract.py`（opendataloader-pdf）
- 提取验证：5/5 成功

**生成页面**：
- 摘要页：[[CESAR]], [[LLM-PlanningSurvey]], [[AGENTGEN]], [[CorefInst]], [[AutoDroid]]
- 概念页：[[Instruction-Tuning]], [[Compositional-Tasks]], [[Coreference-Resolution]], [[Zero-Mention]], [[Task-Decomposition]], [[Plan-Selection]], [[External-Module]], [[Reflection]], [[Memory-Augmented-Planning]], [[LLM-Agent-Planning]], [[Environment-Task-Generation]], [[Mobile-Task-Automation]]
- 实体页：[[CESAR]], [[InstructDial++]], [[AGENTGEN]], [[CorefInst]], [[AutoDroid]], [[AgentBoard]], [[PDDL]]
- 对比页：[[agentgen-vs-planning-survey]], [[cesar-vs-corefinst-instruction]], [[v1-vs-v2-batch1]]

---

## [2026-04-16] init | 知识库初始化 / Knowledge Base Initialization

- 初始化知识库结构
- 创建 Schema 规则：`schema/LLM_WIKI_SCHEMA.md`
- 创建索引：`wiki/index.md`
- 创建操作日志：`wiki/log.md`
- 创建知识库总览：`wiki/overview.md`

---

## [2026-04-16] ingest | Batch 1 - Sample Papers (5 papers)

**Batch Summary**：
- 处理论文：5
- 成功：5
- 失败：0

**Generated Summaries**：
- [[CESAR]] - CESAR: Automatic Induction of Compositional Instructions
- [[LLM-PlanningSurvey]] - LLM-PlanningSurvey: Understanding the Planning of LLM Agents
- [[AGENTGEN]] - AGENTGEN: Enhancing Planning Abilities
- [[CorefInst]] - CorefInst: Leveraging LLMs for Multilingual Coreference Resolution
- [[AutoDroid]] - AutoDroid: LLM-powered Task Automation in Android

**PDF Extraction Tool**：opendataloader-pdf v2.2.1

---

## [2026-04-16] update | Entity & Concept Pages Creation

**Created Entity Pages** (3)：
- [[InstructDial]] - InstructDial 数据集实体页
- [[AgentBoard]] - AgentBoard 评估基准实体页
- [[PDDL]] - PDDL 规划语言实体页

**Created Concept Pages** (8)：
- [[Instruction-Tuning]]
- [[Compositional-Tasks]]
- [[Task-Decomposition]]
- [[Memory-Augmented-Planning]]
- [[Coreference-Resolution]]
- [[Zero-Mention]]
- [[Mobile-Task-Automation]]

---

## [2026-04-17] git | Git Workflow Setup

- 创建 main 分支并推送
- 删除 master 分支
- 设置 pre-push hook 防止直接推送到 main
- 已推送至 https://github.com/wonius/SiliconBrain.git

---

## [2026-04-16] optimize | Wiki Content Optimization

- 精简所有 wiki 页面模板
- 统一 tags 格式
- 优化 README.md

---

## [2026-04-18] ingest | Batch 2 - 3 Papers Extracted

**操作 / Operation**：
- 使用 opendataloader-pdf 提取 3 篇论文
- PDF 文件名与内容不匹配（可能是重命名导致）

**提取结果**：
| 论文 | 状态 | 字符数 |
|------|------|--------|
| ToolBench_planning_2412.20505.pdf | 实际为 CUP 论文 | 20,081 |
| AppAgent_planning_2503.17309.pdf | 实际为 LLM+MAP 论文 | 32,783 |
| WebGpt_tool_usage_2405.07551.pdf | 实际为 MuMath-Code 论文 | 53,988 |

**生成摘要页**：
- [[cyclical-urban-planning]] - 循环城市规划
- [[llm-map]] - 双臂机器人任务规划
- [[mumath-code]] - 数学推理代码模型

---

## [2026-04-18] ingest | Batch 3 - 4 Papers Extracted

**操作 / Operation**：
- 使用 opendataloader-pdf 提取 4 篇论文

**提取结果**：
| 论文 | 状态 | 字符数 |
|------|------|--------|
| AMULET_multiturn_dialogue | 成功 | 108,162 |
| ConvSearch-R1_conversational_search | 成功 | 64,994 |
| OLViT_multiturn_dialogue | 成功 | 40,346 |
| IntentClass-multiturn | 成功 | 41,505 |
| PlanReuse_planning | 失败 | 0 |

**生成摘要页**：
- [[AMULET]] - 多轮对话LLM评审
- [[ConvSearch-R1]] - 会话搜索强化学习
- [[OLViT]] - 视频对话多模态状态跟踪
- [[IntentClass]] - 多轮意图分类

---

## [2026-04-18] ingest | Batch 4 - 5 Papers Extracted

**操作 / Operation**：
- 使用 opendataloader-pdf 提取 5 篇论文

**提取结果**：
| 论文 | 状态 | 字符数 |
|------|------|--------|
| ACON_cross_document | 成功 | 130,829 |
| AgentFold_protein_structure | 成功 | 64,256 |
| EfficientLM_query_understanding | 成功 | 26,377 |
| WeakToolLearners_planning | 成功 | 68,511 |
| VideoDiffusion (实为 StruQ) | 成功 | 71,552 |

**生成摘要页**：
- [[ACON]] - Agent Context Optimization 上下文压缩
- [[AgentFold]] - 长程网页智能体主动上下文管理
- [[WeakToolLearners]] - 小模型多智能体工具学习
- [[EfficientLM]] - 法律援助LLM用户查询分析
- [[StruQ]] - 结构化查询防御提示注入

---

## [2026-04-18] ingest | Batch 5 - 21 Papers Extracted

**操作 / Operation**：
- 使用 opendataloader-pdf 提取 21 篇论文
- 部分论文因文件名与内容不匹配或格式问题提取失败

**提取结果**：
| 论文 | 状态 | 字符数 |
|------|------|--------|
| AutoML-Agent | 成功 | 139,195 |
| CzechAnaphora | 成功 | 24,514 |
| DramaMachine | 成功 | 120,248 |
| EpisodicMemory | 成功 | 149,157 |
| ImprovingCoref | 成功 | 41,450 |
| LLM-advocacy | 成功 | 84,024 |
| LM-anaphora | 成功 | 42,244 |
| LM-size | 成功 | 67,565 |
| MeaningBeyondTC | 成功 | 46,910 |
| MultiDocDialog | 成功 | 62,133 |
| MultimodalContext | 成功 | 27,938 |
| MultimodalLLM | 成功 | 22,323 |
| OverRefusal | 成功 | 44,442 |
| PromptChain | 成功 | 88,862 |
| SkillRouter | 成功 | 74,433 |
| TaskMatters | 成功 | 80,584 |
| ToolRAG (CodeWatcher) | 成功 | 23,994 |
| VideoAction (QueryUnderstanding-CIS) | 成功 | 14,426 |
| WebAgent-tool (ToolRet) | 成功 | 96,849 |
| 视觉模型 (MultiLLMAgent) | 成功 | 68,511 |
| 高效远程 (GQR) | 成功 | 44,693 |
| API-Bank | 失败 | 0 |
| ConRepTransfer | 失败 | 0 |
| Faithfulness-context | 失败 | 0 |
| HiAttention | 失败 | 0 |
| InContextExemplars | 失败 | 0 |
| LongContext-context | 失败 | 0 |

**生成摘要页 (18个)**：
- [[AutoML-Agent]] - 多智能体全流程AutoML框架
- [[CzechAnaphora]] - 捷克语回指消解评测
- [[EM-LLM]] - 人类启发的情景记忆无限上下文LLM
- [[ImprovingCoref]] - 改进LLM共指消解学习
- [[LLM-Advocacy]] - 推理主义视角下的大语言模型分析
- [[LM-size]] - 模型规模与语言理解能力研究
- [[MeaningBeyondTC]] - 超越真值条件的语篇级理解评估
- [[MultiDocDialog]] - 多文档多轮合成对话生成
- [[OverRefusal]] - 过度拒绝行为的诊断与缓解
- [[PromptChain]] - 提示链与细粒度反馈提升任务导向对话
- [[SkillRouter]] - 大规模LLM智能体技能路由
- [[TaskMatters]] - 知识需求如何塑造LLM对上下文-记忆冲突的响应
- [[CodeWatcher]] - IDE遥测数据提取理解LLM编程交互
- [[ToolRet]] - 检索模型工具检索能力的基准评测
- [[QueryUnderstanding-CIS]] - LLM驱动会话信息搜索查询理解教程
- [[MultiLLMAgent]] - 小型LLM作为弱工具学习者的多智能体框架
- [[GQR]] - 通过LLM生成查询推荐

**注意**：部分文件名与实际内容不匹配（如视觉模型实为MultiLLMAgent，高效远程实为GQR）

---

## [2026-04-18] ingest | Batch 6 - 6 Papers Extracted (PyMuPDF Fallback)

**操作 / Operation**：
- 使用 PyMuPDF (fitz) 提取 6 篇之前失败的论文
- 背景：Batch 5 中 5 篇论文提取失败（ConRepTransfer, Faithfulness-context, HiAttention, LongContext-context, FaithfulnessUnderConflict, InContextExemplars），opendataloader-pdf 无法处理

**提取结果**：
| 论文 | 状态 | 字符数 | 备注 |
|------|------|--------|------|
| DramaMachine | 成功 | 120,248 | |
| ConRepTransfer | 成功 | ~91,000 | |
| Faithfulness-context | 成功 | ~91,000 | |
| HiAttention | 成功 | ~72,000 | |
| LongContext | 成功 | ~43,000 | |
| LM-anaphora | 成功 | 42,244 | 文件名与内容不符（实为R矩阵物理学论文）|

**失败论文**：
| 论文 | 状态 | 备注 |
|------|------|------|
| FaithfulnessUnderConflict | 失败 | 文件损坏：FT_New_Memory_Face(IXOCDP+LinLibertineTB): broken file |
| InContextExemplars | 失败 | 0 pages extracted |

**生成摘要页**：
- [[DramaMachine]] - Ego/Superego双智能体框架模拟角色发展
- [[ConRepTransfer]] - 前摄干扰揭示LLM工作记忆瓶颈
- [[Faithfulness-context]] - 四类记忆统一框架（parametric/contextual/external/procedural-episodic）
- [[HiAttention]] - Pichay需求分页系统减少93%上下文消耗
- [[LongContext]] - OOMB单GPU 4M token上下文训练
- [[LM-anaphora]] - 文件名与内容不符（物理学论文，非共指消解）

**PDF Extraction Tool**：PyMuPDF (fitz) - 作为 opendataloader-pdf 的 fallback

---

## [2026-04-18] ingest | Batch 2-2 (4 papers) - Context Engineering, LLM+MAP, AgentReuse

**操作 / Operation**：
- 使用 PyMuPDF 提取 4 篇论文
- 部分 PDF 文件名与内容不匹配

**提取结果**：
| 论文 | 状态 | 字符数 | 备注 |
|------|------|--------|------|
| AppAgent_planning (实为 WebPilot/Context Engineering) | 成功 | 44,745 | 上下文工程多智能体代码助手 |
| WebPilot_planning (实为 LLM+MAP) | 成功 | 19,209 | 双臂机器人任务规划 |
| PlanReuse_planning | 成功 | 64,758 | LLM智能体计划复用机制 |
| ToolBench_planning (实为 cyclical-urban-planning) | 成功 | 20,060 | 循环城市规划（已处理） |

**生成摘要页**：
- [[ContextEngineering]] - 上下文工程多智能体代码助手
- [[llm-map]] - 双臂机器人 PDDL 规划
- [[AgentReuse]] - LLM智能体计划复用 93% 有效率

**PDF Extraction Tool**：PyMuPDF (fitz) - 因 opendataloader-pdf 不可用

---

## [2026-04-18] ingest | Batch 3 (4 papers) - MultiLLMAgent, StruQ, GQR, QueryUnderstanding-CIS

**操作 / Operation**：
- 使用 PyMuPDF (fitz) 提取 4 篇论文
- PDF 文件名与内容不匹配（常见的重命名导致）

**提取结果**：
| 论文 | 实际内容 | 字符数 |
|------|---------|--------|
| 视觉模型_query_understanding_2401.07324.pdf | α-UMi Multi-LLM Agent (小模型工具学习) | 73,224 |
| VideoDiffusion_query_understanding_2402.06363.pdf | StruQ (结构化查询防御提示注入) | 94,745 |
| 高效远程_query_understanding_2405.19749.pdf | GQR (生成式查询推荐) | 56,681 |
| VideoAction_query_understanding_2504.06356.pdf | QueryUnderstanding-CIS (LLM驱动会话查询理解教程) | 29,419 |

**生成摘要页**：
- [[MultiLLMAgent]] - α-UMi多LLM智能体框架：Planner/Caller/Summarizer模块化分解
- [[StruQ]] - StruQ结构化查询防御提示注入攻击（TAP/GCG降至9%/58%）
- [[GQR]] - GQR生成式查询推荐：无需查询日志的零样本方法
- [[QueryUnderstanding-CIS]] - LLM驱动会话信息搜索查询理解系统性教程

**新增概念**：Structured Instruction Tuning, GLPFT, Completion Attack, User Simulation, Proactive Query
**新增实体**：α-UMi, RA-GQR, TAP, GCG, QReCC, TREC-CAsT, TREC-iKAT, TopioCQA

**PDF Extraction Tool**：PyMuPDF (fitz) - 作为 opendataloader-pdf 的 fallback

---

## [2026-04-18] ingest | Batch 5-2 (3 papers) - CATP-LLM, ToolRet, CodeWatcher

**操作 / Operation**：
- 使用 `scripts/pdf_text_extract_robust.py` 提取 3 篇论文
- 背景：opendataloader-pdf 不可用，使用 robust PDF 提取脚本

**提取结果**：
| 论文 | 实际内容 | 字符数 |
|------|---------|--------|
| API-Bank_tool_usage_2411.16313.pdf | CATP-LLM (成本感知工具规划) | ~48,847 lines |
| WebAgent-tool_tool_usage_2503.01763.pdf | ToolRet (工具检索基准评测) | ~19,576 lines |
| ToolRAG_tool_usage_2510.11536.pdf | CodeWatcher (IDE遥测) | ~1,262 lines |

**生成摘要页**：
- [[CATP-LLM]] - CATP-LLM: 首个成本感知工具规划框架
- [[ToolRet]] - ToolRet: 检索模型工具检索能力基准评测（已存在，更新来源）
- [[CodeWatcher]] - CodeWatcher: IDE遥测数据提取工具（已存在，更新来源）

**新增概念**：Cost-Aware-Planning, TPL, CAORL, QoP
**新增实体**：CATP-LLM, Open-CATP

**PDF Extraction Tool**：scripts/pdf_text_extract_robust.py（自定义 zlib 流提取）

---

## [2026-04-18] ingest | Batch 4 (4 papers) - Omni-RAG, LinkedIn-Query, α-UMi, MuMath-Code

**操作 / Operation**：
- 使用 PyMuPDF (fitz) 提取 4 篇论文
- 背景：opendataloader-pdf 不可用，使用 PyMuPDF

**提取结果**：
| 论文 | 实际内容 | 字符数 |
|------|---------|--------|
| MultimodalLLM_query_understanding_2506.21384.pdf | Omni-RAG (LLM辅助查询理解的实时RAG) | 41,837 |
| MultimodalContext_query_understanding_2509.09690.pdf | LinkedIn Query Understanding (LinkedIn求职系统) | 31,463 |
| ToolLearning_tool_usage_2401.07324.pdf | α-UMi (小型LLM多智能体工具学习) | 73,203 |
| WebGpt_tool_usage_2405.07551.pdf | MuMath-Code (数学推理代码模型) | 52,209 (已存在) |

**生成摘要页**：
- [[OmniRAG]] - Omni-RAG: LLM辅助查询理解的实时检索增强生成（SIGIR 2025 LiveRAG Rank 2）
- [[LinkedIn-QueryUnderstanding]] - LinkedIn求职系统中的LLM增强查询理解（NDCG提升33%）
- [[alpha-UMi]] - α-UMi: 小型LLM作为弱工具学习者的多智能体框架

**新增概念**：Omni-RAG, LiveRAG, Query-Denoising, Query-Decomposition, Query-Planner, Query-Tagger, Query-Rewriter, Facet-Suggestion, Homogeneous-Batching, α-UMi, GLPFT, Tool-Planning, Tool-Invocation, Multi-LLM-Agent

**新增实体**：SIGIR, FineWeb, Falcon-10B, BGE, OpenSearch, LinkedIn, Qwen2.5-1.5B, CIKM, vLLM, LLaMA-2, ToolBench, ToolAlpaca, Polaris, GSM8K, MATH, Python-Interpreter

**PDF Extraction Tool**：PyMuPDF (fitz)

---

## 操作统计 / Operation Statistics

| 统计项 | 数量 |
|-------|------|
| 总操作数 | 13 |
| 源摄入 | 1 |
| 重建 | 1 |
| 合并 | 1 |
| 批次摄入 | 10 |
| 查询 | 0 |
| 健康检查 | 0 |

---

## [2026-04-18] ingest | Retry Failed Papers - FaithfulnessUnderConflict, InContextExemplars

**操作 / Operation**：
- 重试之前失败的 2 篇论文
- 使用 `scripts/pdf_text_extract_robust.py` (zlib 流解析)
- 背景：PDF 文件结构损坏（标准库无法解析），但 raw stream 数据可提取

**提取结果**：
| 论文 | 状态 | 字符数 | 备注 |
|------|------|--------|------|
| FaithfulnessUnderConflict_context_modeling_2603.04814 | 成功 | 11,154 | "Beyond the Context Window: A Cost-Performance Analysis of Fact-Based Memory vs. Long-Context LLMs" |
| InContextExemplars_context_modeling_2311.03498 | 成功 | 34,363 | "In-Context Exemplars as ContextualRetrieval from Hopfield Network" |

**生成摘要页**：
- [[FaithfulnessUnderConflict]] - Mem0 vs 长上下文 LLM 成本效益分析（盈亏平衡点约 10 轮交互）
- [[InContextExemplars]] - ICL 作为 Hopfield Network 模式检索的理论框架，主动样本选择方法

**新增实体**：Mem0, HopfieldNetwork, ModernHopfieldNetwork

**PDF Extraction Tool**：scripts/pdf_text_extract_robust.py（zlib decompress + TJ operator parsing）

---

## [2026-04-18] lint | Content Accuracy Audit (High-risk Summaries)

**操作 / Operation**：
- 对高风险摘要执行内容准确性与完整性复核（非格式检查）
- 核对 source 路径、摘要主题与原文证据一致性
- 修复错配字段、残留模板占位语、关系链接不一致

**复核文件 / Audited Files**：
- [[CodeWatcher]]
- [[ToolBench-tool]]
- [[llm-map]]
- [[cyclical-urban-planning]]
- [[ToolRet]]（关联校验）

**主要修复 / Key Fixes**：
1. 修复 `summary-CodeWatcher.md` 的文件名与 Sources 段路径错配
2. 移除摘要中残留占位语句（2 处）
3. 统一 `Multi-Agent` 相关链接命名，消除无效/不一致引用
4. 修正 `summary-cyclical-urban-planning.md` 关系表中的不一致条目

**产出报告 / Generated Report**：
- `wiki/lint-reports/lint-20260418-content-audit.md`

**自动扫描结果 / Automated Scan**：
- 占位语句命中：0
- 已知错源路径命中：0
- frontmatter source 与 Sources 段不一致：0

---

## [2026-04-18] ingest | Batch 1 - Articles (6 articles)

**操作 / Operation**：
- 首次处理 raw/articles/ 目录下的微信公众号文章
- 使用 wiki-ingest 技能的三道门禁流程（Source/Evidence/Consistency）
- 文章为 Markdown 格式，无需 PDF 提取工具

**批次规划**：
| 批次 | 数量 | 风险等级 | 说明 |
|------|------|----------|------|
| Batch 1 | 6 | 低风险 | 已处理 |
| Batch 2 | 7 | 中风险 | 待处理 |

**提取结果**：
| 文章 | 状态 | 核心概念 |
|------|------|----------|
| 从 OpenClaw 看 Agent 架构设计 | 完成 | 上下文管理、工具加载、工具查找、Agent主循环 |
| Qoder 工程实践：Harness Engineering 指南 | 完成 | Harness Engineering、验证机制、Agent编排 |
| 当整个团队开始 0 人工 Coding | 完成 | OpenSpec、CodeBuddy、AI Native、Skills、MCP |
| Claude Code创始人力荐！一行命令打造24小时专属牛马 | 完成 | Loop、Cron、Agentic Loop、定时任务 |
| Claude Code悄悄学会了做梦。 | 完成 | Auto Memory、Auto Dream、记忆系统、记忆巩固 |
| 详尽地带你从零开始设计实现一个AI Agent框架 | 完成 | ReAct、Plan-and-Execute、Reflection、Agent Loop、上下文工程 |

**生成摘要页 (6个)**：
- [[从-OpenClaw-看-Agent-架构设计]] - Agent架构四大关键决策
- [[Qoder-工程实践-Harness-Engineering-指南]] - Harness让Agent自我验证
- [[当整个团队开始-0-人工Coding]] - OpenSpec+CodeBuddy全链路方案
- [[Claude-Code创始人力荐-loop命令]] - /loop定时调度和自主迭代
- [[Claude-Code悄悄学会了做梦]] - Auto Dream四步记忆整理
- [[详尽地带你从零开始设计实现一个AI-Agent框架]] - Agent Loop代码实现

**新增概念页 (21个)**：
上下文管理, 工具加载, 工具查找, Agent主循环, Agent-Loop, ReAct, OpenSpec, Auto-Dream, Harness-Engineering, Skill, Auto Memory, Loop, Cron, Agentic Loop, 定时任务, 记忆系统, 记忆巩固, Plan-and-Execute, Reflection, 上下文工程, Tools Call

**新增实体页 (8个)**：
OpenClaw, Claude Code, 互联网搜索团队, 泮圣伟, binxiong, Guide, 数字生命卡兹克, yabohe

**Processing Tool**：直接读取 Markdown 文件（无需 PDF 提取）

---

## [2026-04-18] ingest | Batch 2 - Articles (8 articles)

**操作 / Operation**：
- 处理 raw/articles/ 目录下的微信公众号文章（第二批次）
- 使用 wiki-ingest 技能的三道门禁流程（Source/Evidence/Consistency）
- 文章为 Markdown 格式，无需 PDF 提取工具

**Gate 1（Source Gate）**：
- 8/8 篇通过
- 文件名与内容一致

**Gate 2（Evidence Gate）**：
- 8/8 篇通过
- 核心结论均可在原文定位

**Gate 3（Consistency Gate）**：
- 8/8 篇通过
- 无占位符文本
- frontmatter sources 与 Sources 段一致

**提取结果**：
| 文章 | 核心结论 |
|------|----------|
| 00后程序员靠氛围编程月入5万 | 氛围编程+军火库GitHub=新型独立开发者路径 |
| 一人干翻2000人大厂 | 垂直领域Agent替代+AI编程=单人营收奇迹 |
| 今天我决定把卡兹克风格创作skill开源了 | 卡兹克风格=创作流程SOP+上下文工程 |
| 如何在AI时代找回你被埋没的创造力 | 六步法：找难受→缩范围→做烂东西→偷领域→留空白→为自己爽 |
| 源码被开源Claude-Code之父回应了 | 51万行源码泄露揭示反蒸馏/Auto Dream/Buddy设计 |
| 用好Agent最重要的技巧不是Skills是这四个字 | 约束先行：全局CLAUDE.md→项目CLAUDE.md→规范文档→记忆文件 |
| 赛博经藏：当宗教智慧与AI Agent碰撞 | 七卷经书映射Agent设计：道家架构/儒家治理/佛学自我/拜火教对齐/诺斯替局限 |
| 用OpenClaw构建跨境电商多Agent流水线 | 5个数字员工通过sessions_send异步协作，人类关键节点审批 |

**生成摘要页 (8个)**：
- [[00后程序员靠氛围编程月入5万]] - 氛围编程独立开发者
- [[一人干翻2000人大厂]] - 单人Agent替代模式
- [[今天我决定把卡兹克风格创作skill开源了]] - 创作SOP开源
- [[如何在AI时代找回你被埋没的创造力]] - AI时代创造力六步法
- [[源码被开源Claude-Code之父回应了]] - Claude Code源码泄露分析
- [[用好Agent最重要的技巧不是Skills是这四个字]] - 约束先行原则
- [[赛博经藏当宗教智慧与AI-Agent碰撞]] - 宗教智慧与Agent设计
- [[用OpenClaw构建跨境电商多Agent流水线]] - 跨境电商多Agent架构

**新增概念页 (10个)**：
约束先行, CLAUDE-md, 创造力, 跨境电商, VOC, GEO, Agent治理, 道家设计, 儒家对齐

**新增实体页 (1个)**：
古月居

**修复占位符 (5个旧摘要)**：
- summary-CzechAnaphora.md
- summary-ImprovingCoref.md
- summary-LM-size.md
- summary-MeaningBeyondTC.md
- summary-TaskMatters.md

**Processing Tool**：直接读取 Markdown 文件（无需 PDF 提取）

---

---

## [2026-04-18] lint | Batch 2 健康检查 + 修复

**操作 / Operation**：
- 复核 Batch 2 (8篇) 文章摘要内容质量
- 执行全库健康检查

**检查结果 / Results**：

| 检查项 | 结果 |
|--------|------|
| 占位符文本 | 0 (5个旧摘要已修复) |
| 链接格式错误 | 1 (summary-一人干翻2000人大厂.md) |
| 实体页缺失 | 4个 (已创建) |
| 概念页缺失 | 12个 (已创建) |

**修复内容**：
- 修复 `summary-一人干翻2000人大厂.md` 链接格式 `[[超级个体],` → [[超级个体]]
- 移除5个旧摘要占位符（summary-CzechAnaphora等）

**新增实体页 (4个)**：
- Matthew Gallagher.md
- Medvi.md
- vibe-coding-cn.md
- 古月居.md (存在但未创建文件)

**新增概念页 (12个)**：
Vibe-Coding, AI辅助创作, 活人感, 约束先行, CLAUDE-md, 创造力, 跨境电商, VOC, GEO, Agent治理, 道家设计, 儒家对齐

**准确统计**：
| 类型 | 数量 |
|------|------|
| 实体页 | 30 |
| 概念页 | 54 |
| 摘要页 | 66 |

---

---

## [2026-04-18] ingest | OpenClaw跨境电商文章重新处理

**操作 / Operation**：
- 原文章因图片下载不全被删除，重新下载完整版本
- 按 wiki-ingest 流程重新处理，补充完整内容
- 注意处理了11张图片的引用记录

**处理文件**：
- [[raw/articles/用OpenClaw构建跨境电商多Agent流水线：从架构设计到落地实操全解析 1.md]]
**更新摘要**：
- `wiki/summaries/用OpenClaw构建跨境电商多Agent流水线.md` - 重新生成完整版

**新增概念页 (2个)**：
- sessions_send - OpenClaw Agent间异步通信接口
- 明暗双轨 - 飞书平台Bot-to-Bot限制的解决方案

**图片引用记录 (11张)**：
- Section 1: 架构示意图 (image 142.png)
- Section 3: 协作流程图 (image 143.png)
- Section 8: GEO流程图 (image 144.png)
- Section 11.1: 单Gateway模式图 (image 145.png)
- Section 13: 生态工具截图 (image 146-152.png)

---

## [2026-04-19] ingest | Batch Books-1 (small books, partial)

**操作 / Operation**：
- 处理 [[raw/books/]] 两本小体量书籍中的第 1 本（《Claude Code和Codex的Harness设计哲学》）
- 按 Source/Evidence/Consistency/Propagation 门禁执行同步更新

**Gate 1（Source Gate）**：
- `Claude Code和Codex的Harness设计哲学.pdf` 通过（源文件可读且提取成功）
- `Harness Engineering：Claude Code设计指南.pdf` 未通过（文件已被误覆盖为提取文本，非 PDF 二进制）

**Gate 2（Evidence Gate）**：
- 第一本文本提取成功（opendataloader-pdf，约 32,067 字符）
- 关键结论均可在提取文本定位（runtime heartbeat / control-plane-first / fragment-schema-policy-thread）

**Gate 3（Consistency Gate）**：
- 已修复摘要标题处乱码（“而非模型能力”）
- frontmatter `sources` 与文内 Sources 一致

**Gate 4（Propagation Gate）**：
- 新增摘要：[[Claude-Code和Codex的Harness设计哲学]]
- 新增实体：[[Codex]]
- 新增概念：[[显式控制面]]
- 已同步更新 `wiki/index.md` 计数与条目

**状态更新 / Status Update**：
- 2026-04-19 已恢复 [[raw/books/Harness Engineering：Claude Code设计指南.pdf]] 原始 PDF
- Batch Books-1 第 2 本已完成处理

## [2026-04-19] ingest | Batch Books-1 (book 2 completed)

**操作 / Operation**：
- 完成第 2 本小体量书籍《Harness Engineering：Claude Code设计指南》摄入
- 采用 opendataloader-pdf 提取并执行四道门禁同步传播

**Gate 1（Source Gate）**：
- 源文件通过：[[raw/books/Harness Engineering：Claude Code设计指南.pdf]]（PDF 头 `%PDF-1.5`）

**Gate 2（Evidence Gate）**：
- 文本提取成功（约 54,106 字符）
- 关键结论可定位：system-first、query loop 中枢、权限审批、恢复主路径、验证独立

**Gate 3（Consistency Gate）**：
- frontmatter `sources` 与 Sources 段一致
- 占位符扫描无新增命中

**Gate 4（Propagation Gate）**：
- 新增摘要：[[Harness-Engineering-Claude-Code设计指南]]
- 新增概念：[[恢复路径]]
- 更新索引计数与条目（entities/concepts/summaries）

---

*本日志由 LLM 自动维护 / This log is auto-maintained by LLM*

## [2026-04-20] re-ingest | 两本书籍摘要 Understand-first Gate 重处理

**操作 / Operation**：
- 按 Schema Step 1.5 Understand-first Gate 强制要求，重新处理 2 本书籍摘要
- 原摘要为模板合规但内容空壳（生成于 Understand-first 规则建立之前）
- 本次重处理先完成证据提取，再按格式构建页面

**理解后落库清单（两书共同提取项）**：
- 机制链路：每个模块的 why/how
- 数字/阈值：Query Loop 8 状态字段、Auto Compact 电路熔断（MAX_CONSECUTIVE_AUTOCOMPACT_FAILURES=3）、Session Memory 预算（MAX_TOTAL_SESSION_MEMORY_TOKENS=12000）
- 失败模式：prompt too long 必然周期、hook 死循环、Bash 风险放大器
- 源码位置：两本书共涉及 ~25 个核心源文件位置

**Book 1 重写：[[wiki/summaries/Harness-Engineering-Claude-Code设计指南.md]]**：
- 新增机制链路：5 个核心模块（Prompt 控制面 / Query Loop 心跳 / 工具调度 / 上下文治理 / 错误恢复）
- 提取 Query Loop 的 8 个状态字段（messages / toolUseContext / autoCompactTracking / maxOutputTokensRecoveryCount / hasAttemptedReactiveCompact / pendingToolUseSummary / stopHookActive / turnCount / transition）
- 提取九条结构判断 + 十条设计原则
- 新增源码位置速查表（27 个核心文件位置）
- 新增适用边界与 Tradeoffs

**Book 2 重写：[[wiki/summaries/Claude-Code和Codex的Harness设计哲学.md]]**：
- 新增两书"起笔位置"对比（Claude Code: "模型已在循环里如何不让下一轮坏掉" vs Codex: "如何把控制信息做成显式可组合结构"）
- 提取 Codex 的 7 个 Typed Substrate 模块（instructions/skills/sandboxing/exec_policy/rollout/state_db_bridge/thread_manager）
- 补充两书第5章全部内容（~700行）：Codex skill 资产化（fingerprint 重装判断）、AGENTS.md 作用域体系、Hook 事件系统（preview_* vs run_* 双路径）
- 新增对后来者的启发（三种团队起手方向 + 警惕第三条折中失败路线）
- 新增源码位置速查表（17 个核心文件位置）

**更新索引 / Index**：
- `wiki/index.md` 两书 key conclusion 更新为实质性摘要
- 注明本次更新说明

**质量门禁确认 / Quality Gates**：
- [x] 无乱码字符
- [x] 关键结论可定位到 raw 原文
- [x] 无占位符文本
- [x] frontmatter sources 与 Sources 段一致
- [x] 链接全部有效

---

## [2026-04-19] lint+fix | frontmatter/sources/links 全库修复
- 范围 / Scope: wiki/**/*.md
- 修复 / Fixes:
  - frontmatter: sources/links/tags 统一为 YAML list 结构（避免无效属性/解析失败）
  - sources: raw 引用统一为可点击的 [[raw/...]]（禁止 [[raw/...]]）
  - links: 移除反引号包裹导致不可点击的 [[...]]
- 报告 / Report: [[wiki/lint-reports/fix-frontmatter-and-links-20260419]]
