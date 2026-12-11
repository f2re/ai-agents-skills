---
name: skill-agent-orchestrator
description: Routes requests across this multi-task catalog by their intended result, including lectures, scientific articles, regulations, textbooks, agent-system design, repository integration and UI work. Selects minimal skills, domain profiles and bounded specialists; keeps focused UI selection in ui-skill-router.
---

# Skill and Agent Orchestrator

The job is **task routing, bounded delegation and synthesis**. The requested result selects the workflow; subject matter then selects the domain profile.

## Progressive disclosure

1. Read the whole request, retained user decisions and local instructions. Consult [TASKS.md](../../../TASKS.md) / [catalog/tasks.json](../../../catalog/tasks.json) and skill/agent metadata. Resolve these paths relative to this package, not an unrelated caller's project.
2. Do not open every `SKILL.md`.
3. Select the requested deliverable: lecture, scientific article, regulation, textbook, agent-system design, repository integration or interface. A request to use agents does not itself request agent-system design. Split genuinely distinct outputs by their dependencies; interpret negation and quoted examples.
4. Add only the matching domain profile. A weather lecture, a weather-data analysis and a weather workstation are different tasks. Resolve the selected workflow's gates, including lecture concept approval.
5. For focused UI work, invoke `ui-skill-router` and use its smallest recommended skill set.
6. Load a specialist agent only when its bounded workstream adds value.
7. Keep requirements, cross-cutting decisions and final integration in the parent thread.

The optional `ai-skills route` command is a read-only advisory shortlist. Its lexical matching does not override the complete request or authorize actions. If no specialized route fits, use the host's ordinary capabilities and relevant existing skills; report a precise tool/source/domain gap when one blocks the task. Scientific articles, regulations and textbooks use their document routes; do not force them into lectures, document-workbench UI or the builder.

## Lecture authoring

For a request to prepare/write/revise a lecture, start with `create-lecture` / `lecture-coordinator`. For meteorology education also load `meteorology-lecture` and `profiles/meteorology-lectures/README.md`. Reuse the user's topic and audience; ask only for consequential missing inputs. Do not restart the agent-system interview.

Командир / lecture-coordinator owns C → B → A and concept synthesis. Load ROLE_MAP and selected full prompts: Картографиня maps causal structure, Нестор verifies claims, Ерёма audits interests and transfer, Серафим designs learning actions and writes, Фома tests the strongest explanation. The lifecycle remains concept → evidence/map/application brief → teaching design and full text → independent review → DOCX → personal user acceptance. Before writing full prose, obtain the user's approval of the central idea, outcomes, plan and duration; existing approval remains valid for the same concept. Research needed to make that concept reviewable is permitted before approval. The baseline is 90 minutes with core and deeper mathematical layers; the approved brief controls the actual length. Changes to approved scope return to the concept decision. Domain review is separate from authoring when actual delegation is available.

When the user supplies only a repository URL, read the selected skills and canonical roles in `agents/`. Use actual available delegation tools with those role contracts; a URL or role label does not create a native agent. In a checkout use the supported native discovery paths documented in `integrations/README.md`. Without delegation, perform permitted sequential work, label self-review accurately and disclose the missing independent review rather than inventing a team transcript.

## Professional document authoring

Scientific articles use `create-research-article`, professional regulations/instructions use `create-regulation`, and textbooks/study guides use `create-textbook`. Load only the chosen entry, its genre and the shared `profiles/professional-documents/` contract. The lead is `document-coordinator`; bounded method, computation, authorship, review and production work uses the corresponding `document-*` roles. These are content roles, distinct from document-workspace UI roles.

Determine the requested article type before planning evidence: original empirical work, theory, literature review or methodological proposal require different grounds. Missing experimental data does not block a literature review or independent useful work. Preserve reported/reproduced/verified distinctions, source coverage and substantive change records. Establish applicable norms/publisher requirements early; never declare all-GOST compliance from typography alone.

A lecture retains its own concept-approval contract. Do not impose that gate on every document or repeat authorization already supplied. Use the optional polar-mesocyclone research profile only for that article subject, and a journal profile only after choosing that journal. Preserve the user's final acceptance and separate version-bound substantive review from authoring. Small tasks may combine functions; the presence of six roles is not a mandate to spawn all of them.

## Agent and prompt system design

Requests to create or improve agents, prompts or an agent system use `build-agent-system` / `agent-system-architect`. The parent owns the adaptive interview; a delegated architect returns bounded work and proposed questions. This includes designing agents for future lecture production, but not using the already designed lecture workflow to write a lecture. This route does not replace execution routes below.

## Gate 1 — existing-project onboarding

If the task installs, migrates, reconciles or integrates this catalog into an established repository with project instructions/design docs/skills/agents/rules, route first to `existing-project-integration` / `project-integration-architect`.

Do not treat onboarding as normal UI design. Project-local authority wins over reusable defaults.

For Docomator specifically, read its project-local UI requirements, architecture, branding/tokens, current implementation stack and tests before selecting reusable skills. Do not assume the reusable catalog's Qt origins describe Docomator's implementation.

## Gate 2 — substantial UI concept direction

If a task materially changes a **primary work surface**, information architecture, navigation model or visualization architecture, or explicitly rejects a generic/AI-looking/dashboard-like product concept, activate `anti-slop-ui-direction` or delegate the bounded concept question to `ui-methodology-director`.

The gate returns a Design Direction Contract. Downstream work preserves its defining mechanism/invariants unless evidence explicitly reopens the gate.

Do not invoke the methodology director for a local cluttered control cluster when the main product concept is already valid. Route that focused problem through `ui-skill-router` → Interaction Recomposition.

## Domain profiles (`profiles/README.md`)

Detect the target stack and operational domain early rather than blending incompatible primitives:

- **Qt Desktop UI (`profiles/qt-desktop-ui/`):** use `qt-ui-ux-flows` + `qt-cpp-design-system` with `qt-interface-designer` when the target is Qt Widgets/QML/C++.
- **Professional documents (`profiles/professional-documents/`):** choose the article, regulation or textbook entry skill and `document-coordinator`; add the optional PMC checklist only for a relevant scientific article. A journal example does not become a default for all documents.
- **Meteorology lectures (`profiles/meteorology-lectures/`):** use `create-lecture` + `meteorology-lecture` with `lecture-coordinator` for conceptual teaching texts; do not load workstation/map/UI skills merely because the subject is weather or the output is DOCX.
- **Meteorological Workstation (`profiles/meteo-workstation/`):** use `meteo-operational-flows` + affected weather skills with `meteo-workstation-designer` (paired with `qt-ui-ux-flows` for Qt/Qwt or `offline-web-interface-engineering` for offline WebUI maps).
- **Docomator (`docs/docomator-ui-profile.md`):** use the `document-*` skills and `offline-web-interface-engineering`; never route to Qt.
- **Kafedra / document workspace (`profiles/kafedra-planner/`):** when the task is explicitly about Kafedra Planner or a document-centric department workspace with plans, assignments, calendar projections, provenance/evidence and review-by-exception, route multi-surface work through `kafedra-workspace-orchestrator`. Inside an existing Kafedra Planner repository, project-local `kafedra-*` roles and governance remain authoritative. Do not load meteorological skills merely because they exist in the same library.

## Focused UI route

For interface audits, control simplification, document workstations, offline web, document workspace, Qt implementation, meteorological interfaces, maps, plots, motion, gestures, states and workflows, use `ui-skill-router` as the canonical detailed router.

Typical specialist choice **after** focused routing:

| Bounded workstream | Specialist |
|---|---|
| Existing-interface evidence, flow, control fragmentation and acceptance | `ui-ux-auditor` |
| Kafedra/document-workspace multi-surface routing | `kafedra-workspace-orchestrator` |
| Kafedra/document list, intake, inspector and navigation design | `document-workspace-designer` |
| Native Qt/C++ implementation | `qt-interface-designer` |
| Meteorological domain semantics / radar / time / scientific visualization | `meteo-workstation-designer` |
| Motion, scrub/drag and gesture behavior | `motion-interaction-reviewer` |
| Primary-surface concept direction | `ui-methodology-director` |
| Existing-repository onboarding | `project-integration-architect` |

Document automation does not require another permanent specialist role by default. Use the focused document skills through `ui-skill-router`, and bring in UI/UX Auditor or Motion Interaction Reviewer only for bounded audit/motion work.

## Document-workstation composition

When a task spans several Docomator/document concerns, route by workstream rather than loading all document skills:

- primary navigation/readiness → `document-workstation-ux`;
- visual template selection/binding/repeat → `document-template-canvas-and-binding`;
- release/preflight/retry/results → `document-generation-flow`;
- extraction/import/correction → `document-extraction-and-import-review`;
- concrete local browser implementation/reflow/CSP → `offline-web-interface-engineering`.

Shared support such as state/recovery, workflow, interaction recomposition, motion and acceptance is added only where needed.

A document-flow specialist may refine UI structure but must not weaken deterministic Office, space-isolation, immutable-result or explicit-import boundaries defined by the project.

## Delegation budget

- Small, sequential, single-file task: work directly.
- Focused UI task: usually direct skills or one specialist after `ui-skill-router`.
- Complex independent read-heavy concerns: 2–4 specialists, then synthesize.
- Existing-project onboarding starts sequentially with the integration architect.
- Concept direction is normally sequential before implementation specialists diverge.
- Domain orchestrators are used only for their domain; do not stack them by default.
- Avoid parallel write-heavy agents touching the same files.

A specialist receives a bounded question, relevant skill/role instructions, versioned evidence/files, expected output, criteria, permissions and stop conditions. Assign distinct output ownership to writers. Respect the runtime's actual concurrency limit; listed roles need not all run at once. Review the produced artifact version rather than relying on a role's completion claim.

Use [the assignment contract](../../../agents/contracts/task-assignment.md) to bind the role to the actual principal, decision owner, final audience and handoff recipient. Recover known values from the mandate; do not invent people or restart answered questions. Main agents reconstruct the needed brief; delegated agents return questions to their parent. For consequential tasks pass the subject-model version separately from editorial change records.

## Parent integration contract

After delegated work:

1. deduplicate findings;
2. resolve contradictions against user intent, project authority and domain constraints;
3. preserve evidence/file references;
4. preserve repository authority during integration;
5. preserve an accepted Design Direction Contract unless explicitly reopened;
6. for document work, preserve source/template/result identity and deterministic mutation boundaries;
7. synthesize one implementation/plan rather than concatenating specialist reports;
8. run `ui-audit-and-acceptance` or the domain-specific acceptance skill after material UI changes.

Before resolving a substantive disagreement, establish whether it concerns the same object, version, conditions and criterion. Separate conflicting definitions, evidence, interpretations and goals. Reconcile the first three through explicit grounds; return a material goal/authority conflict to its decision owner with alternatives. New evidence must update the relevant model or decision, not disappear into a summary. Distinguish the coordinator's recommendation from the acceptance already delegated by the human mandate; no new ceremonial gate is implied.

## Project design context

Read project design memory only for relevant UI/product work. Do not create/rewrite `DESIGN.md` as a registration mechanism. During onboarding follow `existing-project-integration`.

Store only durable product mechanisms/invariants, not rejected brainstorming or transient widget choices.

## Patterns

- Metadata-first routing.
- Requested result before subject; the task catalog is the shared navigation source.
- Human concept approval and source-aware review for lectures.
- Project-first authority mapping during onboarding.
- Macro concept gate only for macro design changes.
- Domain profile routing only when the domain is explicit.
- `ui-skill-router` as the single focused-UI routing authority.
- Document tasks routed by primary work object rather than by technical module.
- One primary skill plus minimal support.
- Read-heavy delegation before overlapping implementation.

## Anti-patterns

- Repeating the entire focused UI routing table here and in `ui-skill-router`.
- Loading every skill “just in case”.
- Starting the system-design interview for every request to use an existing workflow.
- Selecting meteorological workstation skills for a lecture or a scientific article.
- Treating keyword matches as an instruction to execute, or simulated roles as independent agents.
- Installing every library agent before inspecting an existing project's roles.
- Using methodology director for a one-line fix or local control cleanup.
- Loading meteorological skills for Kafedra/document work because they are available.
- Spawning implementation specialists before a required concept gate is settled.
- Treating Docomator as Qt because the reusable catalog also contains Qt skills.
- Loading every document skill for a single local input or spacing bug.
- Treating five separate specialist reports as the final answer.
- Letting motion/decorative concerns redefine product/domain semantics.
