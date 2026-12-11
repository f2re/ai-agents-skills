# Specialist agent compositions

Platform-neutral role descriptions. Start from the requested result in [`TASKS.md`](../TASKS.md), read role metadata, and load only the selected role and skills. Native definitions live under `integrations/codex/agents`, `integrations/claude/agents` and `integrations/antigravity/agents`.

The generated [role map](../catalog/ROLE_MAP.md) provides names, guiding questions and unique outputs for all roles. Use the [common contract](contracts/ROLE_CONTRACT.md) and [assignment template](contracts/task-assignment.template.json) for concrete human context, versions, authority and handoff; specialized profiles add their own fields. The metadata source is [catalog/roles.json](../catalog/roles.json). Existing lecture names keep their documented provenance; the other display names are functional project adaptations.

| Agent | Purpose |
|---|---|
| [`agent-system-architect`](agent-system-architect.md) | Adaptive interview, task-specific agents/prompts, evidence-qualified cases, implementation and evaluation. |
| [`ai-skills-orchestrator`](ai-skills-orchestrator.md) | Multi-area routing, delegation and synthesis; focused UI details are delegated to `ui-skill-router`. |
| [`project-integration-architect`](project-integration-architect.md) | Safe onboarding into an established repository while preserving local authority. |
| [`lecture-coordinator`](lecture-coordinator.md) | **Командир** — Стратег учебной задачи: C→B→A, аккордный синтез, человеческий мандат и согласованный путь объяснения. |
| [`lecture-concept-mapper`](lecture-concept-mapper.md) | **Картографиня** — Построить онтологию, причинную карту, необходимые различения и зависимости предварительных знаний. |
| [`lecture-researcher`](lecture-researcher.md) | **Нестор** — Проверить происхождение, поддержку, условия и конфликты существенных утверждений лекции. |
| [`lecture-audience-advocate`](lecture-audience-advocate.md) | **Ерёма** — Проанализировать интересы, стимулы и издержки участников; проверить учебную выполнимость и профессиональный перенос. |
| [`lecture-author`](lecture-author.md) | **Серафим** — Спроектировать путь изменения понимания и написать связную лекцию с основным и углублённым математическими слоями. |
| [`lecture-reviewer`](lecture-reviewer.md) | **Фома** — Восстановить сильнейшую версию объяснения и испытать факты, причинность, перенос и границы опровергающим случаем. |
| [`document-coordinator`](document-coordinator.md) | Document brief, genre route, bounded delegation and final synthesis |
| [`document-methodologist`](document-methodologist.md) | Definitions, sources, content model and testable methodology |
| [`document-computational-researcher`](document-computational-researcher.md) | Actual reproducible calculations, code, parameters and run evidence |
| [`document-author`](document-author.md) | One coherent text with coverage and substantive changes |
| [`document-reviewer`](document-reviewer.md) | Independent substantive review tied to exact artifact versions |
| [`document-production-editor`](document-production-editor.md) | Applicable norms, publisher requirements and checked final files |
| [`ui-methodology-director`](ui-methodology-director.md) | Macro concept gate for substantial primary-surface/IA redesigns. |
| [`ui-ux-auditor`](ui-ux-auditor.md) | Evidence-based audit including control fragmentation and Interaction Recomposition. |
| [`kafedra-workspace-orchestrator`](kafedra-workspace-orchestrator.md) | Kafedra/document-workspace multi-surface routing across intake, provenance, plan/task/calendar continuity, adaptive UX, motion and acceptance. |
| [`document-workspace-designer`](document-workspace-designer.md) | Bounded document/list/intake/inspector/search/review-by-exception design for Kafedra-style operational workspaces. |
| [`qt-interface-designer`](qt-interface-designer.md) | Native Qt/C++ flows (`qt-ui-ux-flows`) and architecture after interaction decomposition is coherent. |
| [`meteo-workstation-designer`](meteo-workstation-designer.md) | Meteorological workstation operational flows (`meteo-operational-flows`), time/model control recomposition, radar/map/scientific UX. |
| [`motion-interaction-reviewer`](motion-interaction-reviewer.md) | Motion, gestures, direct manipulation and feedback. |

Do not invoke all roles for every task. The parent owns dialogue and synthesis. Use real subagents when available and their independent outputs justify delegation; otherwise disclose sequential execution. Simulating the reviewer in the author's context is self-review, not independent review. The runtime controls models, tools and permissions.

For the [meteorology lecture profile](../profiles/meteorology-lectures/README.md), the user agrees the concept before full drafting and personally accepts the final lecture. The coordinator cannot approve it on the user's behalf. Scientific and educational review can be split into separate contexts when complexity warrants it; six named functions do not mandate six concurrent processes. Use the profile's [ROLE_MAP](../profiles/meteorology-lectures/ROLE_MAP.md) to load the complete prompt and distinct domain layer.

The integration architect is onboarding-only; the methodology director is macro-concept-only. Kafedra roles are domain-specific and must not override repository-local Kafedra authority. Local control simplification normally stays with UI/UX Auditor + focused skills. [Native discovery and setup](../integrations/README.md) are separate from these canonical role descriptions.
