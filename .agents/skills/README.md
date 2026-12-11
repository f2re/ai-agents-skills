# AI Agents Skills catalog

Focused skills are discovered progressively: read metadata, choose a workflow by its requested result, then read only the relevant instructions. Project-local instructions and actual capabilities always win over reusable defaults. Start with the generated [`TASKS.md`](../../TASKS.md); its canonical source is [`catalog/tasks.json`](../../catalog/tasks.json).

## Orchestration, integration and concept direction

- [`build-agent-system`](build-agent-system/SKILL.md) — adaptive task interview, minimal agent/prompt architecture, evidence-qualified cases, concrete deliverables and version-bound evaluation.
- [`skill-agent-orchestrator`](skill-agent-orchestrator/SKILL.md) — multi-area routing/delegation/synthesis; delegates focused UI routing to `ui-skill-router`.
- [`existing-project-integration`](existing-project-integration/SKILL.md) — project-first onboarding, authority mapping and collision-safe integration.
- [`ui-skill-router`](ui-skill-router/SKILL.md) — canonical detailed router for focused UI work, including document automation.
- [`anti-slop-ui-direction`](anti-slop-ui-direction/SKILL.md) — macro concept gate for substantial primary-surface/IA redesigns.
- [`design-evidence-and-intent`](design-evidence-and-intent/SKILL.md) — evidence, user intent and product constraints before redesign.
- [`ui-audit-and-acceptance`](ui-audit-and-acceptance/SKILL.md) — final behavior, control-fragmentation, domain and concept-regression audit.
- [`kafedra-workspace-orchestrator`](kafedra-workspace-orchestrator/SKILL.md) — Kafedra/document-workspace routing and synthesis while preserving project-local authority.

## Professional document content

- [`create-research-article`](create-research-article/SKILL.md) — original, theoretical, review or methodological article; evidence status, comparable evaluation and independent review.
- [`create-regulation`](create-regulation/SKILL.md) — professional procedure with actors, triggers, actions, exceptions and applicable requirements.
- [`create-textbook`](create-textbook/SKILL.md) — coherent learning text with prerequisites, worked examples and transfer tasks.

These share [professional-document contracts](../../profiles/professional-documents/README.md); select only the requested genre. Document authoring is distinct from document-workbench UI. Lectures retain the focused workflow below.

## Lecture preparation

- [`create-lecture`](create-lecture/SKILL.md) — prepare or revise lecture content: use the brief, agree the concept where required, research, write, review and deliver.
- [`meteorology-lecture`](meteorology-lecture/SKILL.md) — meteorological education overlay: physical mechanisms, scientific evidence, mathematical depth and the [lecture profile](../../profiles/meteorology-lectures/README.md).

The six named lecture functions and complete prompts are indexed in [ROLE_MAP](../../profiles/meteorology-lectures/ROLE_MAP.md): Командир, Картографиня, Нестор, Серафим, Фома and Ерёма. The coordinator selects only the outputs needed; causal mapping, teaching design and interests/application analysis have explicit owners.

Producing a lecture selects this workflow; designing the agents that will produce lectures selects `build-agent-system`. A weather article or a DOCX file alone does not select lecture or UI skills. The meteorology profile requires user agreement on the concept before full drafting and personal final acceptance; its baseline is a 90-minute DOCX lecture with main and deeper mathematical layers.

## Document automation / Docomator

- [`document-workstation-ux`](document-workstation-ux/SKILL.md) — document-centric navigation, hierarchy, provenance, fast access, generation/readiness truth and restrained motion.
- [`document-template-canvas-and-binding`](document-template-canvas-and-binding/SKILL.md) — visual DOCX/XLSX canvas, validated selection/binding, contextual inspector, repeats and trial/activation flow.
- [`document-generation-flow`](document-generation-flow/SKILL.md) — template/audience/mode → preflight/correction → launch/progress → partial retry/results.
- [`document-extraction-and-import-review`](document-extraction-and-import-review/SKILL.md) — automatic-first extraction/import review, structured errors, in-preview repair and explicit commit.
- [`offline-web-interface-engineering`](offline-web-interface-engineering/SKILL.md) — local offline HTML/CSS/JavaScript implementation, CSP, shared tokens, reflow/accessibility and purpose-driven motion.

For current Docomator work, these skills adapt the generic interaction principles to the actual local web stack. Do not route Docomator implementation to Qt merely because Qt skills also exist in this library.

## Base interface engineering

- [`qt-cpp-design-system`](qt-cpp-design-system/SKILL.md) — native Qt/C++ design-system rules when the actual target is Qt.
- [`qt-ui-ux-flows`](qt-ui-ux-flows/SKILL.md) — end-to-end Qt Widgets/QML/C++ UI/UX flows (off-thread async, revision tokens, Model/View, recomposition, popovers, wheel, HiDPI).
- [`information-hierarchy-and-density`](information-hierarchy-and-density/SKILL.md) — hierarchy, grouping, spacing and professional density.
- [`dense-controls-and-selection`](dense-controls-and-selection/SKILL.md) — Interaction Recomposition plus tabs/segmented/search/popover/slider/scrubber/toolbars and selection patterns.
- [`interaction-contracts-and-flow`](interaction-contracts-and-flow/SKILL.md) — `intent → trigger → feedback → pending → result → recovery`.
- [`workflow-and-progressive-disclosure`](workflow-and-progressive-disclosure/SKILL.md) — staged wizards/import/review flows; not ordinary control-panel cleanup.
- [`states-errors-and-recovery`](states-errors-and-recovery/SKILL.md) — loading/empty/stale/partial/error/retry/cancel.
- [`operator-accessibility-and-safety`](operator-accessibility-and-safety/SKILL.md) — keyboard/focus, non-color cues and operator safety.

## Kafedra Planner / document workspace

- [`kafedra-document-workspace`](kafedra-document-workspace/SKILL.md) — work-object-first master/detail document, plan and task surfaces.
- [`kafedra-document-intake`](kafedra-document-intake/SKILL.md) — immutable source-first upload/import, automatic safe materialization and per-file partial success.
- [`kafedra-provenance-and-inspector`](kafedra-provenance-and-inspector/SKILL.md) — inspector/source/evidence/version/history navigation and editable interpretation.
- [`kafedra-action-recomposition`](kafedra-action-recomposition/SKILL.md) — domain-action recomposition, confirmation-tax removal and contextual rare overrides.
- [`kafedra-review-by-exception`](kafedra-review-by-exception/SKILL.md) — ambiguity-only review queues rather than approval pipelines.
- [`kafedra-search-and-navigation`](kafedra-search-and-navigation/SKILL.md) — source-connected search/facets and context-preserving navigation.
- [`kafedra-responsive-inspector`](kafedra-responsive-inspector/SKILL.md) — desktop/mobile master-detail parity and table-to-detail transformation.
- [`kafedra-motion-continuity`](kafedra-motion-continuity/SKILL.md) — restrained list/inspector/processing/direct-manipulation motion and reduced-motion behavior.
- [`kafedra-states-and-recovery`](kafedra-states-and-recovery/SKILL.md) — persisted state truth, local async failures, targeted retry and capability degradation.
- [`kafedra-adaptive-controls`](kafedra-adaptive-controls/SKILL.md) — stable safe-default/rank-only/domain-derived/never-learn adaptive UX.
- [`kafedra-plan-calendar-continuity`](kafedra-plan-calendar-continuity/SKILL.md) — source row → plan item → assignment → calendar/plan-fact continuity.
- [`kafedra-template-and-structured-document-flow`](kafedra-template-and-structured-document-flow/SKILL.md) — versioned structured templates, mapping, preview/test and generation flows.
- [`kafedra-ux-acceptance`](kafedra-ux-acceptance/SKILL.md) — Kafedra-specific source-of-truth, partial, responsive, motion and idempotency audit.

Profile docs: [`profiles/kafedra-planner/README.md`](../../profiles/kafedra-planner/README.md).

## Meteorological interfaces

- [`meteo-operational-flows`](meteo-operational-flows/SKILL.md) — end-to-end operational weather flows across Qt/Qwt and offline WebUI (valid-time spine, radar gaps, map LOD/probe, partial-layer recovery, linked plots, model comparison, hazards).
- [`meteorologist-workstation-ux`](meteorologist-workstation-ux/SKILL.md) — professional workstation structure.
- [`radar-timeline-and-playback`](radar-timeline-and-playback/SKILL.md) — radar/satellite/nowcast timeline semantics.
- [`time-data-navigation`](time-data-navigation/SKILL.md) — valid time, forecast cycles and adaptive time stepping.
- [`viewport-map-interactions`](viewport-map-interactions/SKILL.md) — map zoom/pan, semantic LOD and data requests.
- [`meteorological-visualization`](meteorological-visualization/SKILL.md) — scientific plots, crosshair, ensembles, aerology and uncertainty.

## Motion and direct manipulation

- [`motion-feedback-and-microinteractions`](motion-feedback-and-microinteractions/SKILL.md) — purposeful, frequency-aware and interruptible motion for document, Qt and other professional UI.
- [`gesture-and-direct-manipulation`](gesture-and-direct-manipulation/SKILL.md) — mouse/trackpad/wheel/drag/scrub/snap semantics and accessible alternatives.

## Focused UI composition

General task routing and fallback are defined in [`TASKS.md`](../../TASKS.md) and [the routing contract](../../docs/task-routing.md). The following notes apply only after interface work is selected:

- Kafedra/document-workspace multi-surface task → `kafedra-workspace-orchestrator` after project-authority inventory;
- focused UI task → `ui-skill-router`;
- substantial primary-surface/IA concept change → `anti-slop-ui-direction` before implementation;
- Docomator document workbench → `document-workstation-ux` + only the specific template/generation/extraction/offline-web skill needed;
- Qt desktop flows → `qt-ui-ux-flows` + `qt-cpp-design-system` (profile `profiles/qt-desktop-ui/`);
- meteorological workstation flows → `meteo-operational-flows` + affected weather domain skills (profile `profiles/meteo-workstation/`);
- multiple controls/click tax/Apple-like simplification with valid macro concept → `dense-controls-and-selection` Interaction Recomposition, usually with UI audit (plus `kafedra-action-recomposition` for Kafedra domain work);
- local fix with settled interaction concept → skip unnecessary orchestration.

## Profiles

- [`profiles/README.md`](../../profiles/README.md) — profile index and task/domain/stack boundaries.
- [`profiles/meteorology-lectures/README.md`](../../profiles/meteorology-lectures/README.md) — conceptual meteorology lectures, role contracts and first-run instructions.
- [`profiles/qt-desktop-ui/README.md`](../../profiles/qt-desktop-ui/README.md) — native Qt/C++ UI/UX reference flows and anti-pattern gate.
- [`profiles/meteo-workstation/README.md`](../../profiles/meteo-workstation/README.md) — meteorological workstation operational flows and truth gates.
- [`docs/docomator-ui-profile.md`](../../docs/docomator-ui-profile.md) and [`docs/docomator-ui-review-checklist.md`](../../docs/docomator-ui-review-checklist.md) — Docomator document-automation profile and checklist.
- [`profiles/kafedra-planner/README.md`](../../profiles/kafedra-planner/README.md) — Kafedra Planner document-workspace profile.
