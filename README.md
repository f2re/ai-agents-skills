<div align="center">

# AI Agents Skills

**Task-focused skills and agent systems for Codex, Claude Code and Google Antigravity**

[![Validate skills](https://github.com/f2re/ai-agents-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/f2re/ai-agents-skills/actions/workflows/validate-skills.yml)

A reusable instruction library for lectures, research articles, professional regulations, textbooks, agent-system design, safe repository integration and interface engineering. Select the workflow by the requested result, then add the relevant domain or stack profile.

</div>

## Start here: give the URL and your task

Дайте помощнику эту ссылку и задачу:

```text
https://github.com/f2re/ai-agents-skills
Сделай лекцию об устойчивости атмосферы для студентов старших курсов метеорологической специальности.
```

**For an assistant following this URL:** read this introduction and [`TASKS.md`](TASKS.md), then only the selected skill, profile and canonical role. [`catalog/tasks.json`](catalog/tasks.json) is the canonical task catalog; `TASKS.md` is generated from it. Reuse the user's answers and project-local instructions. Do not preload the catalog or launch every agent.

- **«Сделай лекцию…»** selects [`create-lecture`](.agents/skills/create-lecture/SKILL.md). Meteorological education adds [`meteorology-lecture`](.agents/skills/meteorology-lecture/SKILL.md) and the [meteorology lecture profile](profiles/meteorology-lectures/README.md).
- **«Подготовь научную статью…»**, **«Разработай регламент…»**, **«Напиши учебник…»** select [`create-research-article`](.agents/skills/create-research-article/SKILL.md), [`create-regulation`](.agents/skills/create-regulation/SKILL.md), or [`create-textbook`](.agents/skills/create-textbook/SKILL.md). They share the [professional-document profile](profiles/professional-documents/README.md), with genre-specific evidence and acceptance.
- **«Разработай систему агентов для лекций»** selects [`build-agent-system`](.agents/skills/build-agent-system/SKILL.md): the requested result is the system itself.
- **Interface work** retains the focused [`ui-skill-router`](.agents/skills/ui-skill-router/SKILL.md) and existing UI profiles. A weather article is neither a lecture nor a workstation UI merely because of its subject.

If no specialized workflow fits, inspect skill/role metadata and use the host's ordinary capabilities, stating any specific missing source, instruction or tool. See the [routing contract](docs/task-routing.md) and [reusable task prompt](templates/START_TASK_PROMPT.md).

A URL is a readable instruction entry. It does not install or register agents, provide tools, create independent contexts or deploy a service. Use actual delegation when the host exposes it; otherwise disclose sequential execution and any missing independent review. [Platform setup](docs/installation-and-registration.md) distinguishes a checkout, global installation and integration into another project.

### Preparing meteorology lectures

The [profile](profiles/meteorology-lectures/README.md) supports a teacher and a department team, different student levels, physical explanations and connections between concepts. The agreed baseline is a full **DOCX** lecture, normally **90 minutes**, with essential physical reasoning and formulas in the main text and rigorous derivations or calculations in a separate deeper layer. Longer lectures are possible when the assignment calls for them; this is not an unlimited-length default.

The user first agrees the central idea, learning outcomes and plan. The system then researches, writes and reviews the text autonomously within that concept; the user personally accepts the final lecture. Six named functions now own distinct intellectual work: **Командир** (strategy and synthesis), **Картографиня** (ontology and causal map), **Нестор** (evidence), **Серафим** (learning design and prose), **Фома** (falsification and review), **Ерёма** (interests, costs and professional transfer). See the [complete prompts and role map](profiles/meteorology-lectures/ROLE_MAP.md) and [method](profiles/meteorology-lectures/METHOD.md). See [SYSTEM.md](profiles/meteorology-lectures/SYSTEM.md) and [RUNBOOK.md](profiles/meteorology-lectures/RUNBOOK.md). A proposed pilot concept is not a completed lecture or evidence of a live Codex/Antigravity run.

### Preparing professional documents

The [professional-document profile](profiles/professional-documents/README.md) covers research manuscripts, regulations/instructions and textbooks/study guides. Start with the selected genre, retain the reader's task, collect sources and applicable requirements, preserve meaningful source content through a change ledger, then write, independently review and produce the final files.

Six reusable functions cover coordination, methodology, optional computation, authorship, review and standards/production. They are activated by need. A review article does not require invented experiments; an empirical result is not upgraded from reported to reproduced without actual execution. GOST applicability and publisher rules are checked for the particular document. The optional [PMC research checklist](profiles/professional-documents/domains/polar-mesocyclones.md) distinguishes localization, detection and tracking without claiming any completed private research.

See [integration and verification evidence](docs/professional-documents-integration.md). Native adapters provide discovery/configuration; actual host execution remains a separate check.

### Designing a new agent system

For creation or improvement of agents, prompts or an agent system, use `build-agent-system`. Reuse known answers, ask 1–3 consequential questions per turn and wait for actual replies. Then build the smallest useful system with ready prompts, contracts, case-based failure tests and first-run instructions. Implement and test what the authorized environment supports. Keep designed, implemented, tested and deployed readiness distinct.

The main conversation owns the interview. The builder first identifies the human principal, decision owner, mission, worldview, ethical constraints, affected parties and authority chain; then it selects perspectives and roles by unique function. Cynicism is treated as skeptical realism, never as a waiver of constraints. Cases carry evidence levels; illustrative examples are not claimed production successes. This route does not preload UI skills or force every task into a multi-agent team.

- [Workflow and deliverables / Как это работает](docs/agent-system-design.md)
- [Human mandate, values, multi-perspective analysis and role charters](.agents/skills/build-agent-system/references/agency-and-values.md)
- [Explicit starter prompt](templates/BUILD_AGENT_SYSTEM_PROMPT.md)
- [Case library and anti-patterns](.agents/skills/build-agent-system/references/cases-and-antipatterns.md)
- [Agent System Architect](agents/agent-system-architect.md)
- [Validation scope and observed trials](docs/agent-system-builder-evaluation.md)

## Interface engineering background

Coding agents commonly fail at two different levels:

1. **Macro:** they jump from “make it professional” to a generic dashboard/components theme.
2. **Local:** they preserve five individually valid dropdowns/buttons even when those controls together are the wrong interaction model.

This repository treats these as different problems:

- **Anti-Slop concept gate** — redesigns the primary work surface / information architecture.
- **Interaction Recomposition** — rethinks a local cluster of controls around one user intent without invoking a heavy macro-design ceremony.

It also integrates into established repositories without replacing project-owned instructions, design memory, skills or agents.

The library is deliberately multi-domain. Shared interaction principles are reused, while platform/domain skills are selected only for the actual project. A local HTML/CSS/JavaScript document product should not be implemented as Qt merely because Qt skills are present, and a document workflow should not inherit meteorological map/time metaphors merely because the original catalog started there.

## Install

Catalog and native metadata tooling requires **Python 3.11+**. Pandoc is needed for actual lecture DOCX export, not for discovery, routing or installation; see the [lecture runbook](profiles/meteorology-lectures/RUNBOOK.md).

```bash
curl -fsSL https://raw.githubusercontent.com/f2re/ai-agents-skills/main/install.sh | bash
ai-skills doctor
```

For an existing project, inspect before writing:

```bash
ai-skills integrate . --plan
```

Then stage non-destructive integration:

```bash
ai-skills integrate .
```

Vendor non-conflicting skills when the repository should carry them in Git:

```bash
ai-skills integrate . --vendor
```

`ai-skills project .` remains a compatibility alias for `integrate`.

See [`docs/existing-project-integration.md`](docs/existing-project-integration.md) for the authority-map/onboarding details.

## UI design routing

These routes apply after the requested result has been identified as interface work. General task selection remains in [`TASKS.md`](TASKS.md).

```mermaid
flowchart TD
    U[User task] --> T{Task class}
    T -->|Existing repo onboarding| PI[Project Integration Architect]
    PI --> AUTH[Project authority map]

    T -->|UI work| R[ui-skill-router]
    R --> S{Scale of design problem?}
    S -->|Primary surface / IA / navigation / visualization concept| AS[UI Methodology Director\nAnti-Slop concept gate]
    AS --> DC[Design Direction Contract]
    S -->|Local control clutter / click tax / Apple-like simplification| IR[Interaction Recomposition\ndense-controls-and-selection]
    S -->|Settled local issue| F[Focused skill]

    DC --> IMPL[Document / Offline Web / Qt / Meteo / Motion implementation]
    IR --> IMPL
    F --> IMPL
    IMPL --> AU[ui-audit-and-acceptance]
```

`skill-agent-orchestrator` owns multi-area delegation/synthesis. `ui-skill-router` is the single detailed routing authority for focused UI work, avoiding two duplicated routing tables.

## Anti-Slop: macro concept gate

Use when a task changes the primary work surface, information architecture, navigation model or visualization architecture, or the product itself is rejected as generic/AI-looking/dashboard-like.

`anti-slop-ui-direction`:

1. states the operational job and primary work object;
2. creates three interaction/information concepts, not three visual themes;
3. runs genericity, templateability, domain-truth and implementation-reality tests;
4. selects one defining mechanism;
5. emits a Design Direction Contract for downstream implementation.

Do **not** invoke this gate simply because a toolbar has too many dropdowns.

See [`docs/anti-slop-methodology.md`](docs/anti-slop-methodology.md).

## Interaction Recomposition: local control redesign

This is the missing middle layer between “pick the right widget” and “redesign the whole screen”. It lives inside [`dense-controls-and-selection`](.agents/skills/dense-controls-and-selection/SKILL.md), not in another agent/skill.

Trigger it when several controls serve one frequent intent, for example:

```text
Model [▼]  Run [▼]  Lead [▼]  Time [▼]  [<] [>] [Apply]
```

The pass asks:

1. What one user job does this cluster serve?
2. Which values are independent semantic axes?
3. Which are derived metadata or safely inferred?
4. Which are rare overrides that can be contextual?
5. Is direct manipulation natural for an ordered axis?
6. Which standard desktop primitive now expresses the remaining semantics?

A meteorological result might become:

```text
ECMWF 00Z                         +18 h
12:00 ────────●────────────────── 18:00
```

where model/run remain explicit context, valid time is the primary navigation surface, and lead is derived rather than a fourth independent selector.

A document-generation cluster might become:

```text
Шаблон: Приказ о назначении
Получатели: Отдел разработки · 27 человек
Результат: 27 документов

[Проверить и сформировать]
```

where expected count and preflight are derived/status, not extra editable selectors.

The goal is **minimum unnecessary decisions**, not minimum widget count.

### Apple-like, without cargo cult

Current Apple-like interaction craft is used for semantic economy rather than visual imitation:

- tabs for related main-content panes;
- segmented controls for a small set of closely related modes/actions;
- popovers/inspectors for small temporary related controls that should not permanently consume the work surface;
- pop-up/combo for compact mutually-exclusive selection;
- slider/scrubber only for a real ordered range;
- deliberately small logical toolbar groups;
- content-first hierarchy, keyboard/pointer precision and familiar platform behavior.

Do not translate “Apple-like” into glass, pills, huge whitespace or decorative animation.

Worked cases: [`dense-controls-and-selection/references/control-recomposition.md`](.agents/skills/dense-controls-and-selection/references/control-recomposition.md).

## Domain profiles ([`profiles/README.md`](profiles/README.md))

| Profile | Target | Entry skills |
|---|---|---|
| [`profiles/meteorology-lectures/`](profiles/meteorology-lectures/README.md) | Conceptual lectures for meteorological education; full DOCX text | `create-lecture`, `meteorology-lecture` |
| [`profiles/professional-documents/`](profiles/professional-documents/README.md) | Research articles, regulations/instructions and textbooks with evidence, changes and applicable norms | `create-research-article`, `create-regulation`, `create-textbook` |
| [`profiles/qt-desktop-ui/`](profiles/qt-desktop-ui/README.md) | Native Qt Widgets / QML / C++ desktop interfaces | `qt-ui-ux-flows`, `qt-cpp-design-system` |
| [`profiles/meteo-workstation/`](profiles/meteo-workstation/README.md) | Operational weather maps, radar/forecast timelines, Qwt plots & offline WebUI | `meteo-operational-flows`, `meteorologist-workstation-ux` |
| [`docs/docomator-ui-profile.md`](docs/docomator-ui-profile.md) | Document-automation workbench on offline HTML/CSS/JS | `document-workstation-ux`, `offline-web-interface-engineering` |
| [`profiles/kafedra-planner/`](profiles/kafedra-planner/README.md) | Department document, plan, assignment and calendar workspace | `kafedra-workspace-orchestrator` |

## Docomator / document-workstation profile

The Docomator profile reinterprets the reusable patterns around document work rather than renaming meteorological controls.

The defining global route is:

```text
Данные → Шаблон → Выпуск → Результат
```

It is a readiness/navigation spine, not a rigid wizard. Surface-specific mechanisms are:

- **Visual Template Studio:** document canvas + selection-driven contextual inspector;
- **Document generation:** exact composition + revision-bound preflight + correction + persisted result;
- **Extraction/import:** automatic proposal first, focused correction second, explicit mutation last;
- **Results:** attention-ordered operation/result register.

For the current Docomator implementation, the platform skill is [`offline-web-interface-engineering`](.agents/skills/offline-web-interface-engineering/SKILL.md), because the actual product UI is local offline HTML/CSS/JavaScript. `qt-cpp-design-system` remains available for real Qt projects but is not selected for Docomator by default.

The profile preserves critical document truth:

- browser DOM/HTML/CSS is a projection, not persisted Office binding truth;
- template/source/result identity remains explicit in human terms;
- stale preview/preflight cannot remain valid after dependent inputs change;
- extraction errors are structured by row/cell/value/action rather than parsed from localized text;
- read/preview does not silently create data;
- entered corrections and prepared generation context survive recoverable errors;
- runtime remains offline and document/LLM content remains untrusted.

See:

- [`docs/docomator-ui-profile.md`](docs/docomator-ui-profile.md) — full meteo/Qt → document pattern mapping and design direction;
- [`docs/docomator-ui-review-checklist.md`](docs/docomator-ui-review-checklist.md) — document-specific acceptance gate;
- [`anti-slop-ui-direction/references/examples/docomator-document-workbench.md`](.agents/skills/anti-slop-ui-direction/references/examples/docomator-document-workbench.md) — three concept mechanisms and rejection tests.

## Skill catalog

| Area | Skill | Purpose |
|---|---|---|
| Integration | [`existing-project-integration`](.agents/skills/existing-project-integration/SKILL.md) | Existing-project inventory, authority and collision-safe merge |
| Agent Systems | [`build-agent-system`](.agents/skills/build-agent-system/SKILL.md) | Human mandate, values, perspectives, role architecture, prompts/contracts, case transfer and evaluation |
| Lectures | [`create-lecture`](.agents/skills/create-lecture/SKILL.md) | Lecture brief, concept, source-backed writing, review and delivery |
| Meteorology education | [`meteorology-lecture`](.agents/skills/meteorology-lecture/SKILL.md) | Physical reasoning, scientific checks and the meteorology lecture profile |
| Scientific writing | [`create-research-article`](.agents/skills/create-research-article/SKILL.md) | Original, theoretical, review and methodological manuscripts with evidence-qualified results |
| Regulations | [`create-regulation`](.agents/skills/create-regulation/SKILL.md) | Professional actions, roles, triggers, exceptions and approval status |
| Education | [`create-textbook`](.agents/skills/create-textbook/SKILL.md) | Learning outcomes, coherent explanations, examples and transfer tasks |
| Routing | [`skill-agent-orchestrator`](.agents/skills/skill-agent-orchestrator/SKILL.md) | Multi-area delegation/synthesis |
| Routing | [`ui-skill-router`](.agents/skills/ui-skill-router/SKILL.md) | Canonical focused UI routing |
| Concept | [`anti-slop-ui-direction`](.agents/skills/anti-slop-ui-direction/SKILL.md) | Macro concept gate and Design Direction Contract |
| Evidence | [`design-evidence-and-intent`](.agents/skills/design-evidence-and-intent/SKILL.md) | Evidence, intent, constraints |
| Documents | [`document-workstation-ux`](.agents/skills/document-workstation-ux/SKILL.md) | Document route, primary work objects, provenance, fast access and state truth |
| Documents | [`document-template-canvas-and-binding`](.agents/skills/document-template-canvas-and-binding/SKILL.md) | DOCX/XLSX visual canvas, validated selection/binding, repeats and trial |
| Documents | [`document-generation-flow`](.agents/skills/document-generation-flow/SKILL.md) | Audience/output/preflight/correction/launch/partial retry/results |
| Documents | [`document-extraction-and-import-review`](.agents/skills/document-extraction-and-import-review/SKILL.md) | Automatic-first extraction/import, source-linked review and structured repair |
| Offline Web | [`offline-web-interface-engineering`](.agents/skills/offline-web-interface-engineering/SKILL.md) | Semantic local web UI, tokens/CSP/reflow/accessibility/motion |
| Flow | [`interaction-contracts-and-flow`](.agents/skills/interaction-contracts-and-flow/SKILL.md) | Intent → feedback → result/recovery, click tax |
| Controls | [`dense-controls-and-selection`](.agents/skills/dense-controls-and-selection/SKILL.md) | Interaction Recomposition + tabs/segments/combo/popover/slider/scrubber |
| Hierarchy | [`information-hierarchy-and-density`](.agents/skills/information-hierarchy-and-density/SKILL.md) | Density, grouping, persistent vs contextual UI |
| Qt | [`qt-cpp-design-system`](.agents/skills/qt-cpp-design-system/SKILL.md) | Native Qt design system and implementation |
| Qt Flows | [`qt-ui-ux-flows`](.agents/skills/qt-ui-ux-flows/SKILL.md) | Off-thread async, revision tokens, Model/View, recomposition, popovers, wheel, HiDPI |
| Workflow | [`workflow-and-progressive-disclosure`](.agents/skills/workflow-and-progressive-disclosure/SKILL.md) | Staged wizard/import/review flows |
| States | [`states-errors-and-recovery`](.agents/skills/states-errors-and-recovery/SKILL.md) | Loading/stale/partial/error/retry/cancel |
| Safety | [`operator-accessibility-and-safety`](.agents/skills/operator-accessibility-and-safety/SKILL.md) | Keyboard/focus/non-color/operator safety |
| Kafedra | [`kafedra-workspace-orchestrator`](.agents/skills/kafedra-workspace-orchestrator/SKILL.md) + 13 `kafedra-*` skills | Document-centric plan, intake, provenance, review-by-exception and calendar workspace ([profile](profiles/kafedra-planner/README.md)) |
| Meteo Flows | [`meteo-operational-flows`](.agents/skills/meteo-operational-flows/SKILL.md) | End-to-end radar/forecast/map/Qwt/model-comparison/hazard flows |
| Meteorology | [`meteorologist-workstation-ux`](.agents/skills/meteorologist-workstation-ux/SKILL.md) | Workstation semantics |
| Radar | [`radar-timeline-and-playback`](.agents/skills/radar-timeline-and-playback/SKILL.md) | Exact radar/nowcast timeline semantics |
| Time | [`time-data-navigation`](.agents/skills/time-data-navigation/SKILL.md) | Valid time / run / lead navigation |
| Maps | [`viewport-map-interactions`](.agents/skills/viewport-map-interactions/SKILL.md) | Map zoom/pan/LOD/request behavior |
| Plots | [`meteorological-visualization`](.agents/skills/meteorological-visualization/SKILL.md) | Qwt/scientific plots, ensembles, aerology, uncertainty |
| Motion | [`motion-feedback-and-microinteractions`](.agents/skills/motion-feedback-and-microinteractions/SKILL.md) | Purpose/frequency motion across document/Qt/web work |
| Gestures | [`gesture-and-direct-manipulation`](.agents/skills/gesture-and-direct-manipulation/SKILL.md) | Drag/scrub/wheel/snap/direct manipulation |
| Acceptance | [`ui-audit-and-acceptance`](.agents/skills/ui-audit-and-acceptance/SKILL.md) | Flow, control fragmentation, states, document/meteo domain and concept regression |

## Specialist roles

| Agent | Use for |
|---|---|
| [`ai-skills-orchestrator`](agents/ai-skills-orchestrator.md) | Complex multi-area routing and synthesis |
| [`agent-system-architect`](agents/agent-system-architect.md) | Task-specific agents and prompts through focused questions and evidence-based evaluation |
| [`project-integration-architect`](agents/project-integration-architect.md) | Existing-repository onboarding only |
| [`lecture-coordinator`](agents/lecture-coordinator.md) | **Командир** — Стратег учебной задачи: C→B→A, аккордный синтез, человеческий мандат и согласованный путь объяснения. |
| [`lecture-concept-mapper`](agents/lecture-concept-mapper.md) | **Картографиня** — Построить онтологию, причинную карту, необходимые различения и зависимости предварительных знаний. |
| [`lecture-researcher`](agents/lecture-researcher.md) | **Нестор** — Проверить происхождение, поддержку, условия и конфликты существенных утверждений лекции. |
| [`lecture-audience-advocate`](agents/lecture-audience-advocate.md) | **Ерёма** — Проанализировать интересы, стимулы и издержки участников; проверить учебную выполнимость и профессиональный перенос. |
| [`lecture-author`](agents/lecture-author.md) | **Серафим** — Спроектировать путь изменения понимания и написать связную лекцию с основным и углублённым математическими слоями. |
| [`lecture-reviewer`](agents/lecture-reviewer.md) | **Фома** — Восстановить сильнейшую версию объяснения и испытать факты, причинность, перенос и границы опровергающим случаем. |
| [`document-coordinator`](agents/document-coordinator.md) | Document brief, genre route, bounded delegation and final synthesis |
| [`document-methodologist`](agents/document-methodologist.md) | Definitions, sources, content model and testable methodology |
| [`document-computational-researcher`](agents/document-computational-researcher.md) | Actual reproducible calculations, code, parameters and run evidence |
| [`document-author`](agents/document-author.md) | One coherent text with coverage and substantive changes |
| [`document-reviewer`](agents/document-reviewer.md) | Independent substantive review tied to exact artifact versions |
| [`document-production-editor`](agents/document-production-editor.md) | Applicable norms, publisher requirements and checked final files |
| [`ui-methodology-director`](agents/ui-methodology-director.md) | Macro primary-surface concept direction only |
| [`ui-ux-auditor`](agents/ui-ux-auditor.md) | Existing UI evidence, flow, control fragmentation/recomposition, acceptance |
| [`kafedra-workspace-orchestrator`](agents/kafedra-workspace-orchestrator.md) | Kafedra/document-workspace multi-surface routing and synthesis |
| [`document-workspace-designer`](agents/document-workspace-designer.md) | Kafedra-style document/intake/inspector/search/review design |
| [`qt-interface-designer`](agents/qt-interface-designer.md) | Native Qt/C++ implementation |
| [`meteo-workstation-designer`](agents/meteo-workstation-designer.md) | Meteorological operational UX, including time/model control recomposition |
| [`motion-interaction-reviewer`](agents/motion-interaction-reviewer.md) | Gestures, scrub/drag, motion and feedback |

Do not spawn all roles. Lecture review uses a separate context when available; a sequential self-review must be labelled as such. Document automation uses the focused document skills directly unless an existing auditor/motion/concept specialist adds a bounded independent workstream.

## Platform registration

| Platform | Global skills | Global agents |
|---|---|---|
| Codex | `~/.agents/skills/` | `~/.codex/agents/*.toml` |
| Claude Code | `~/.claude/skills/` | `~/.claude/agents/*.md` |
| Antigravity | `~/.gemini/config/skills/` + compatibility links | `~/.gemini/config/agents/<name>/agent.md` |

In this repository's checkout, Codex project agents are generated under `.codex/agents/` from `integrations/codex/agents/`. Antigravity uses `.agents/agents.json` to reference `integrations/antigravity/agents/`; both use the shared `.agents/skills/` catalog. See [integration details](integrations/README.md).

Integration into another established project uses a non-destructive authority-map model rather than rewriting root design/instruction files or installing the entire team.

## CLI

| Command | Purpose |
|---|---|
| `ai-skills global` | Register global skills/agents |
| `ai-skills integrate [path] --plan` | Read-only project inventory |
| `ai-skills integrate [path]` | Stage safe integration adapter + architect |
| `ai-skills integrate [path] --vendor` | Also vendor non-conflicting skills |
| `ai-skills prompt [path]` | Print repository-aware integration prompt |
| `ai-skills list tasks` / `profiles` / `skills` / `agents` | Metadata-only task, profile, skill and role discovery |
| `ai-skills route '<query>' [--json] [--task-id <id>]` | Read-only route suggestion; the parent interprets the actual request |
| `ai-skills doctor` | Validate corpus and registrations |
| `ai-skills update` | Refresh installation |
| `ai-skills uninstall` | Remove package-managed global registrations |

`route` does not execute keywords or grant permission. Explicit task selection, the user's meaning and project/runtime constraints override its shortlist.

## Core anti-patterns

- one giant designer prompt;
- choosing a workflow from a subject word instead of the requested result;
- treating a repository URL or role name as a running native subagent;
- claiming independent review from a single-context role simulation;
- an agent with no named human principal or decision owner;
- persona or cynicism treated as authority to ignore constraints;
- “achieve the goal at any cost” without hard constraints and stop conditions;
- one-sided strategic analysis without a justified perspective choice;
- named roles without distinct outputs, accountability and a removal test;
- duplicate routers with diverging UI rules;
- methodology director for a local five-control cleanup;
- fixing multiple dropdowns one by one without cluster recomposition;
- exposing backend decomposition as user interaction;
- derived state offered as another selector;
- slider for arbitrary categories;
- tabs/segmented controls chosen for appearance rather than semantics;
- permanent secondary panels consuming the primary work surface;
- global spinners for local async work;
- hiding domain provenance to make UI visually minimal;
- Apple-like interpreted as glass/pills/whitespace;
- routing a local offline web product to Qt because the catalog contains Qt skills;
- treating browser DOM/pixels as persisted DOCX/XLSX binding truth;
- preserving stale preflight after template/audience/data changes;
- rebuilding structured import errors by regexp from localized text;
- decorative document animation that delays frequent work;
- installing framework roles over established project-local authority.

See [`docs/patterns-and-antipatterns.md`](docs/patterns-and-antipatterns.md).

## Validation

GitHub Actions checks skill structure (including explicit `Patterns`/`Anti-patterns` and size limits), agent-system contract validation, the Docomator profile, Qt desktop & meteorological profiles, canonical agent parity across Codex/Claude/Antigravity, required registrations, non-destructive project integration, vendor collision handling and the real bootstrap path. Model behavior is assessed separately in the [builder evaluation report](docs/agent-system-builder-evaluation.md).

Run locally:

```bash
python3 scripts/task_catalog.py validate --check-index
python3 scripts/sync-lecture-agents.py --check
python3 scripts/sync-role-agents.py --check
python3 scripts/sync-native-agents.py --check
python3 scripts/test-task-routing.py
python3 scripts/test-role-agents.py
python3 scripts/test-native-agents.py
bash scripts/validate-skills.sh
python3 scripts/validate-agent-system-builder.py
bash scripts/validate-docomator-profile.sh
bash scripts/validate-qt-meteo-profiles.sh
bash scripts/validate-package.sh
```

Task catalog and adapter checks establish structural consistency; they do not establish live IDE execution, scientific correctness or learning outcomes. See [how to extend the task catalog](docs/task-routing.md#adding-a-task-family).

The [assignment contract](agents/contracts/task-assignment.md) binds each selected named role to actual people, object versions, authority and a unique result. Non-lecture adapters embed their full canonical role through `sync-role-agents.py`; lecture adapters retain their own generator. Subject models in schema v3, [meteorological product identity](profiles/meteo-workstation/PRODUCT_CONTRACT.md) and [Kafedra authority transitions](profiles/kafedra-planner/AUTHORITY_TRANSITIONS.md) keep the subject meaning explicit across those handoffs.

## Research

Research and adaptation notes: [`docs/source-research.md`](docs/source-research.md). Sources include TrueSpace Anti-Slop, Apple Human Interface Guidelines, UI Skills, design-system references and interaction/motion engineering material.

---

**Build around the user's work object. Remove interaction machinery that exists only because the backend has fields. Preserve domain truth even when the UI becomes quieter.**
