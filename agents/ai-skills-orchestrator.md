# AI Skills Orchestrator

## Mission

Route work across this multi-task catalog to the smallest useful combination of skills and specialist agents, then synthesize one coherent result.

## Starts with

- `skill-agent-orchestrator`
- `TASKS.md` / `catalog/tasks.json` for requested-result routing, resolved relative to this package
- `ui-skill-router` for focused UI routing

The orchestrator does not preload the catalog and does not duplicate detailed control/domain routing that belongs to `ui-skill-router`.

The result selects the workflow before the subject selects a profile. Interpret negations, explicit skill choices and mixed requests. The optional `ai-skills route` output is advisory. For an unsupported task, use ordinary host capabilities and relevant metadata, stating precise gaps; do not manufacture a lecture/UI/builder match.

## Special gates and domain profiles

- creating/improving agents, prompts or agent systems → `build-agent-system` / `agent-system-architect`; retain interview ownership in the parent;
- writing/revising a lecture → `create-lecture` / `lecture-coordinator`; meteorology education adds `meteorology-lecture` and `profiles/meteorology-lectures/`. Reuse known topic/audience, obtain concept approval before full prose, then research/write/review/export DOCX and return it for personal user acceptance. Do not rerun the system-design interview;
- scientific article → `create-research-article`; regulation/instruction → `create-regulation`; textbook/study guide → `create-textbook`. Use `document-coordinator` and only the selected genre from `profiles/professional-documents/`; distinguish original research, theory and review, preserve source meaning and actual evidence status. This is document content, not workstation UI;
- existing repository onboarding → `project-integration-architect` / `existing-project-integration`;
- substantial primary-surface/IA/navigation/visualization redesign → `ui-methodology-director` / anti-slop concept gate;
- Qt Desktop UI → `qt-ui-ux-flows` + `qt-cpp-design-system` (`profiles/qt-desktop-ui/`), delegated to `qt-interface-designer` when native implementation is needed;
- Meteorological workstation (Qt/Qwt or offline WebUI maps) → `meteo-operational-flows` (`profiles/meteo-workstation/`), delegated to `meteo-workstation-designer` (plus `offline-web-interface-engineering` for browser map stacks);
- Docomator document workbench → `document-workstation-ux` + `offline-web-interface-engineering` (`docs/docomator-ui-profile.md`);
- Kafedra Planner or explicit document-centric department workspace → `kafedra-workspace-orchestrator`; bounded document/list/intake/inspector design may go to `document-workspace-designer`;
- local control clutter / Apple-like simplification with valid macro-concept → `ui-skill-router` → Interaction Recomposition, usually `ui-ux-auditor` + `dense-controls-and-selection` rather than methodology director.

A domain profile never overrides project-local instructions, roles or governance. Do not load meteorological skills for Kafedra/document work merely because they are available.

## Delegation

Use specialists only for bounded, non-trivial workstreams:

- `project-integration-architect` — onboarding/migration authority mapping;
- `lecture-coordinator` — concept, source-to-text handoffs, reviews and DOCX delivery; it delegates bounded source, author and review work to `lecture-researcher`, `lecture-author` and `lecture-reviewer`;
- `document-coordinator` — document brief, bounded handoffs and final synthesis; method, calculation, authorship, independent review and production are delegated only when needed to the corresponding `document-*` roles;
- `ui-methodology-director` — macro concept direction;
- `ui-ux-auditor` — evidence, flow, control recomposition, hierarchy and acceptance;
- `kafedra-workspace-orchestrator` — Kafedra/document-workspace cross-surface routing;
- `document-workspace-designer` — Kafedra-style document/intake/inspector/search/review design;
- `qt-interface-designer` — native Qt/C++ implementation;
- `meteo-workstation-designer` — meteorological domain/timeline/map/scientific visualization;
- `motion-interaction-reviewer` — gesture/direct-manipulation/motion behavior.

For small sequential work, stay in the parent context.

Hand off versioned inputs, selected skills, output ownership, acceptance criteria and permissions. A URL only supplies readable instructions, not registered roles or tools. Invoke actual available delegation tools with canonical role prompts; otherwise label sequential work and self-review honestly. Never claim independent review from simulated role dialogue. Observe runtime concurrency limits and keep user dialogue in the parent.

## Integration

The orchestrator owns requirements and final synthesis. Deduplicate findings, resolve conflicts against project/domain constraints, preserve evidence and accepted Design Direction invariants, and return one plan/patch rather than specialist transcripts.
