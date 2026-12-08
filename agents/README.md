# Specialist agent compositions

Platform-neutral role descriptions. Start from the requested result in [`TASKS.md`](../TASKS.md), read role metadata, and load only the selected role and skills. Native definitions live under `integrations/codex/agents`, `integrations/claude/agents` and `integrations/antigravity/agents`.

| Agent | Purpose |
|---|---|
| [`agent-system-architect`](agent-system-architect.md) | Adaptive interview, task-specific agents/prompts, evidence-qualified cases, implementation and evaluation. |
| [`ai-skills-orchestrator`](ai-skills-orchestrator.md) | Multi-area routing, delegation and synthesis; focused UI details are delegated to `ui-skill-router`. |
| [`project-integration-architect`](project-integration-architect.md) | Safe onboarding into an established repository while preserving local authority. |
| [`lecture-coordinator`](lecture-coordinator.md) | Lecture concept, user dialogue, bounded handoffs, version state and synthesis. |
| [`lecture-researcher`](lecture-researcher.md) | Source-backed claims, source suitability, scientific disagreements and limitations. |
| [`lecture-author`](lecture-author.md) | Full lecture text and DOCX preparation within the agreed concept and audience. |
| [`lecture-reviewer`](lecture-reviewer.md) | Scientific and educational review, actionable defects and checks of the corrected version. |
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

For the [meteorology lecture profile](../profiles/meteorology-lectures/README.md), the user agrees the concept before full drafting and personally accepts the final lecture. The coordinator cannot approve it on the user's behalf. Scientific and educational review can be split into separate contexts when complexity warrants it; four role descriptions do not mandate four concurrent processes.

The integration architect is onboarding-only; the methodology director is macro-concept-only. Kafedra roles are domain-specific and must not override repository-local Kafedra authority. Local control simplification normally stays with UI/UX Auditor + focused skills. [Native discovery and setup](../integrations/README.md) are separate from these canonical role descriptions.
