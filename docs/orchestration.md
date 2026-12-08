# Orchestration model

## Goal

Give the assistant a focused workflow for the requested result: lecture preparation, agent-system design, project integration or interface work. Load only relevant instructions and integrate into mature repositories without replacing their existing authority or roles.

The architecture uses four layers:

1. **Discovery metadata** — [`catalog/tasks.json`](../catalog/tasks.json), its generated [`TASKS.md`](../TASKS.md), and skill/role descriptions answer “what result is requested and which instructions fit?”
2. **Focused gates when needed** — preserve project authority during integration, agree a lecture concept where its profile requires it, or establish the organizing concept of a substantial UI.
3. **Focused instructions** — selected `SKILL.md` bodies answer “how should this concern be handled?”
4. **Specialist agents** — optional bounded roles for independent analysis/implementation when delegation adds value.

## Routing contract

The parent interprets the complete request before considering subject words or a CLI shortlist:

- requested result: content, an agent system, integration or an interface;
- principal, audience, known answers and granted authority;
- user intent: audit, design, implementation, repair, review;
- actual tools, access, native discovery and delegation capabilities;

For interface work, preserve the existing focused routing axes:

- concept status: settled local behavior vs substantial new/redesigned work surface;
- stack: Qt/C++, local offline web, generic desktop;
- domain profile (`profiles/README.md`): general UI, `qt-desktop-ui`, `meteo-workstation`, `docomator`, `kafedra-planner`;
- interaction: selection, navigation, time, map, loading, gesture, motion;
- complexity: small sequential edit vs independent workstreams.

Then it chooses the smallest sufficient toolset. The [task routing contract](task-routing.md) defines precedence, mixed requests and fallback; this document does not maintain a second task table. A weather article does not become lecture preparation or UI work because of its topic.

## Agent-system design route

For creation or improvement of agents, agent systems and prompts, start with `build-agent-system` / `agent-system-architect`. The main assistant retains interview state and asks only the next consequential questions. This route produces contracts, role prompts, evidence-qualified case transfers, evaluations and available implementation. It precedes execution of the eventual domain workflow; weather-data analysis does not automatically require UI roles. See [agent-system-design.md](agent-system-design.md).

## Lecture preparation route

For a lecture, use `create-lecture`; add `meteorology-lecture` and the [meteorology lecture profile](../profiles/meteorology-lectures/README.md) only for meteorological education. Do not repeat the agent-system design interview for a content request. Reuse the established audience, duration, format and authority; ask only consequential missing details.

The lecture coordinator owns the concept and dialogue, the researcher produces supported claims and source limitations, the author produces the full text/DOCX, and the reviewer checks scientific and educational quality against the exact version. These are distinct outputs, not a requirement for four concurrent processes. Separate the scientific and educational review contexts when the task warrants it.

The meteorology profile requires user agreement on the central idea, learning outcomes and plan before the full lecture is drafted. Preliminary source checks may support the concept. Preparation and correction then proceed autonomously within that concept. The user personally accepts the final text, including department use. Routine source choices, paragraphs and reviewer fixes do not add new approval gates. Its baseline is a 90-minute DOCX lecture with a main explanation and deeper mathematical layer; any extension must fit the assignment.

## Runtime delegation and fallback

Reading a repository URL supplies instructions, not native agent registration or execution. When actual subagent tools are available, delegate bounded independent outputs with the relevant role/skill, input versions, output ownership, criteria, permissions and stop conditions. Keep one writer per shared artifact.

When delegation is unavailable, perform the permitted work sequentially and disclose the limitation. A simulated reviewer in the author's context is self-review. Do not label it independent or invent launch receipts. A missing tool blocks only the steps that require it; preserve usable preparation and state the exact gap. Models and permissions remain controlled by the host.

The checkout's native discovery and generated adapters are documented in [installation-and-registration.md](installation-and-registration.md) and [integrations/README.md](../integrations/README.md).

## Existing-project integration gate

When the task is to install or reconcile this library with a repository that already has project memory, skills, agents, rules, design docs or role conventions, use `existing-project-integration` / `project-integration-architect` **before** normal role delegation.

The integration gate:

1. inventories current instruction scopes and extension surfaces;
2. builds an authority map in which project-local artifacts outrank generic library defaults;
3. preserves same-name local skills/agents as `SHADOW_LIBRARY`;
4. prefers native discovery over always-loaded prompt injection;
5. maps library capabilities into existing project roles where possible;
6. performs only the smallest justified semantic merge.

Do not start by installing all library roles into the project. That would make role duplication a filesystem side effect rather than an architectural decision.

## UI concept gate

Use `anti-slop-ui-direction` or the bounded `ui-methodology-director` before implementation when a task materially changes:

- a primary work surface;
- information architecture;
- navigation model;
- visualization architecture;
- a high-frequency operator workflow;
- or when the complaint is that the UI looks generic, dashboard-like, AI-generated or “slop”.

Skip it for trivial/local changes with an established interaction concept.

The gate returns a **Design Direction Contract**: primary job/work object, three considered mechanisms, selected defining mechanism, rejection-test results, invariants, non-goals and the smallest downstream route. It is not a brainstorming transcript.

### UI routes after task selection

| Task | Route |
|---|---|
| Rename a label | main agent; no specialist |
| Fix one overloaded combo box | `dense-controls-and-selection` |
| Audit an existing screen | `design-evidence-and-intent` + `interaction-contracts-and-flow` + `ui-audit-and-acceptance`; optionally UI/UX Auditor |
| New main Qt operator screen | `ui-methodology-director` → Design Direction Contract → Qt Interface Designer + `qt-ui-ux-flows` (`profiles/qt-desktop-ui/`) |
| Redesign described as generic/AI/dashboard-like | `anti-slop-ui-direction` first; do not start with palette/cards/spacing |
| Radar timeline behavior with established concept | Meteo Workstation Designer + `meteo-operational-flows` (`profiles/meteo-workstation/`) + radar timeline/time/states |
| Offline web meteorological map | `meteo-operational-flows` + `offline-web-interface-engineering` + affected viewport/time skills |
| New radar workstation concept | UI Methodology Director → Meteo Workstation Designer → Qt Interface Designer as needed |
| Gesture/animation review | Motion Interaction Reviewer + motion/gesture skills |
| Large UI redesign spanning several independent concerns | AI Skills Orchestrator; settle concept sequentially, then 2–4 independent specialists where useful |

## Delegation budget

Subagents are useful when they reduce context contention or parallelize independent investigation. They are not a default ceremony.

- **0 specialists**: trivial/obvious/single-file task.
- **1 specialist**: one meaningful expert dimension or a bounded methodology/integration question.
- **2–4 specialists**: complex task with independent evidence streams after project authority/concept direction is coherent.
- existing-project onboarding begins with one integration architect; do not fan out competing role systems before its authority map;
- avoid two agents editing the same files in parallel;
- prefer read-heavy specialists and one integration owner;
- the parent agent keeps requirements, product decisions and final patch ownership.

For agent-system and lecture work, plan at most three active child contexts unless the task and runtime justify a different bound. Total role count and simultaneous execution are separate choices; the actual runtime limit always applies.

The methodology director is usually sequential because downstream implementation should share one accepted concept rather than race on competing concepts.

## Synthesis requirement

The user should not receive contradictory specialist reports. The parent agent must:

1. merge duplicate findings;
2. distinguish evidence from preference;
3. resolve conflicts against project authority and domain constraints;
4. preserve the agreed lecture concept, task contract or UI Design Direction Contract; surface material changes to the appropriate decision owner;
5. turn recommendations into one coherent result;
6. implement the authorized change or prepare the requested artifact;
7. check the current version against relevant acceptance criteria, including anti-slop regression only for applicable UI work.

## DESIGN.md

`DESIGN.md` is project memory for durable interaction/product decisions when the project already uses that file or intentionally adopts it. It is not a package registration target.

During existing-project integration, preserve the repository's current design-memory structure. Do not create or rewrite `DESIGN.md` automatically. If the integration architect later identifies a real durable missing project decision, add it in the project's existing structure and vocabulary.

For normal UI/product work, read existing design memory when relevant. Store only accepted stable design direction/invariants, interaction contracts and domain decisions. Do not store rejected concept brainstorming or load design docs reflexively for unrelated backend work.

## Anti-patterns

- `load all skills` before every task;
- choosing lecture/UI/agent-design work from subject words or file extensions alone;
- treating `route` output as execution authority;
- claiming registered or independent agents from a URL or role simulation;
- drafting the complete meteorology lecture before the agreed concept gate;
- installing every library agent into an established project before inspecting existing roles;
- using root instruction files as package-registration indexes;
- creating/replacing `DESIGN.md` during deterministic installation;
- a single giant “designer” prompt with every rule;
- running the anti-slop ritual for a padding or label fix;
- treating a palette/sidebar/card choice as a defining concept;
- one agent per skill;
- specialist agents that all edit the same implementation simultaneously;
- letting implementation specialists silently replace the accepted defining mechanism;
- letting motion specialists redefine domain semantics;
- treating specialist output as final without parent synthesis;
- reading large design documents for unrelated backend changes.
