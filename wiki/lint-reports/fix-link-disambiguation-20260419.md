# Link Disambiguation Fix 2026-04-19

本次修复将 entities/ 与 summaries/ 同名页面的链接歧义，尽可能在不引入语义错误的前提下做了保守处理：
- summaries 页面正文内出现的同名裸链接 [[NAME]] 统一改为 [[entities/NAME]]
- 全库 frontmatter.links 内出现的同名裸链接 [[NAME]] 统一改为 [[entities/NAME]]（实体页自链接除外）

- 同名集合大小 / collisions: 12
- 修改文件数: 37

## Collisions
- AGENTGEN
- AMULET
- AgentFold
- AgentReuse
- AutoDroid
- CESAR
- ConvSearch-R1
- CorefInst
- CzechAnaphora
- OLViT
- ToolCaller
- ZeroLeak

## Changed Files
- [[wiki/comparisons/agentgen-vs-planning-survey.md]]
- [[wiki/comparisons/cesar-vs-corefinst-instruction.md]]
- [[wiki/comparisons/v1-vs-v2-batch1.md]]
- [[wiki/concepts/Compositional-Tasks.md]]
- [[wiki/concepts/Coreference-Resolution.md]]
- [[wiki/concepts/Environment-Task-Generation.md]]
- [[wiki/concepts/Instruction-Tuning.md]]
- [[wiki/concepts/LLM-Agent-Planning.md]]
- [[wiki/concepts/Memory-Augmented-Planning.md]]
- [[wiki/concepts/Mobile-Task-Automation.md]]
- [[wiki/concepts/Task-Decomposition.md]]
- [[wiki/concepts/Tool-Use.md]]
- [[wiki/concepts/Zero-Mention.md]]
- [[wiki/entities/AgentBoard.md]]
- [[wiki/entities/CODENAV.md]]
- [[wiki/entities/InstructDial++.md]]
- [[wiki/entities/InstructDial.md]]
- [[wiki/entities/MicroWalk.md]]
- [[wiki/entities/PDDL.md]]
- [[wiki/entities/Spectre.md]]
- [[wiki/summaries/ACON.md]]
- [[wiki/summaries/AGENTGEN.md]]
- [[wiki/summaries/AMULET.md]]
- [[wiki/summaries/AgentFold.md]]
- [[wiki/summaries/AutoDroid.md]]
- [[wiki/summaries/CESAR.md]]
- [[wiki/summaries/ConvSearch-R1.md]]
- [[wiki/summaries/CorefInst.md]]
- [[wiki/summaries/EfficientLM.md]]
- [[wiki/summaries/IntentClass.md]]
- [[wiki/summaries/LLM-PlanningSurvey.md]]
- [[wiki/summaries/OLViT.md]]
- [[wiki/summaries/WeakToolLearners.md]]
- [[wiki/summaries/ZeroLeak.md]]
- [[wiki/summaries/cyclical-urban-planning.md]]
- [[wiki/summaries/llm-map.md]]
- [[wiki/summaries/mumath-code.md]]
