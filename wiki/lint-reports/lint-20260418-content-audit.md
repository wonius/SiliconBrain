# Content Accuracy Audit Report

**检查日期 / Check Date**: 2026-04-18  
**检查范围 / Scope**: 高风险摘要内容准确性与完整性复核  
**类型 / Type**: Content-focused audit (not only template/format)

## 审计对象 / Audited Files
- `wiki/summaries/CodeWatcher.md`
- `wiki/summaries/ToolBench-tool.md`
- `wiki/summaries/llm-map.md`
- `wiki/summaries/cyclical-urban-planning.md`
- 关联校验：`wiki/summaries/ToolRet.md`

## 证据来源 / Evidence Sources
- [[raw/papers/ToolRAG_tool_usage_2510.11536.txt]]- [[raw/papers/WebAgent-tool_tool_usage_2503.01763.txt]]- `extracted_validation/AppAgent.txt`
- `extracted_validation/ToolBench.txt`
- [[raw/papers/ToolBench-tool_tool_usage_2406.01698.pdf]]
## 发现与修复 / Findings and Fixes
1. **CodeWatcher 摘要来源字段错配**
   - 修复前：`CodeWatcher_ide_telemetry_2510.11536.pdf`
   - 修复后：`ToolRAG_tool_usage_2510.11536.pdf`
   - 同步修复 Sources 段路径。

2. **残留模板占位语句**
   - 已移除 `Summarize the core value of this source in one sentence.`
   - 影响文件：`summary-CodeWatcher.md`, `summary-ToolBench-tool.md`

3. **llm-map 与 cyclical-urban-planning 的关系链接一致性问题**
   - 将不存在/不统一的 [[Multi-Agent-Planning]] 统一到现有概念 [[Multi-Agent]]。
   - 修复 cyclical 文件内关系表描述不一致项。

4. **ToolBench-tool 概念/实体表述一致性修正**
   - 贡献表中“新增概念”数量与明细一致化。
   - 关联页面中“内容无关”描述改为有效知识关联表述。

## 自动扫描结果 / Automated Scan Results
对 `wiki/summaries/*.md` 执行内容一致性扫描：
- 占位语句命中：0
- 旧错源路径命中：0
- `frontmatter source` 与 `## 来源依据 / Sources` 不一致：0

## 当前结论 / Current Verdict
- 本轮高风险文件内容准确性问题已修复。
- 未发现本轮已知类型的剩余错配。
- 建议后续继续做全量语义核验（逐文件对照原文关键结论与引用）。
