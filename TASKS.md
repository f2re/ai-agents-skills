# Task navigation / Навигация по задачам

Generated from catalog/tasks.json by scripts/task_catalog.py render. Change the catalog, then regenerate this page.

## Start from the requested result

Read the user's current request and project instructions. Choose the workflow by the requested deliverable; then choose a domain profile. Read metadata first and only the selected skill bodies. A request to make a lecture is a lecture task; a request to design agents for lectures is agent-system design.

Explicit user-selected skills and established project roles take precedence. For several outputs, make a short dependency plan and route each output separately. Never load the whole catalog or launch every listed agent.

| Requested work | Entry | Parent / specialist | Boundary |
|---|---|---|---|
| Создать или улучшить агентов и промпты | [agent-system-design](.agents/skills/build-agent-system/SKILL.md) | agent-system-architect | Producing a lecture, report or UI is execution, not automatically agent-system design. |
| Интегрировать каталог в существующий проект | [project-integration](.agents/skills/existing-project-integration/SKILL.md) | project-integration-architect | Inspect local authority first; do not replace existing project roles or instructions. |
| Подготовить или переработать лекцию | [lecture](.agents/skills/create-lecture/SKILL.md) | lecture-coordinator | Ask only missing topic/audience/use constraints. Use the meteorology overlay only for meteorological education; do not start the agent-design interview. |
| Спроектировать, реализовать или проверить интерфейс | [interface](.agents/skills/ui-skill-router/SKILL.md) | Selected by the focused workflow | Use the focused UI router; a meteorological topic or DOCX output alone does not imply a workstation UI. |

## Domain and stack profiles

A subject word alone does not select a workflow. A meteorology lecture uses the lecture profile; an operational weather map uses the workstation profile. A DOCX article is not a document-workbench UI. Unknown tasks use the metadata fallback below.

| Profile | Use with | Entry skills | Lead role |
|---|---|---|---|
| [Подготовка метеорологических лекций](profiles/meteorology-lectures/README.md) | lecture | create-lecture, meteorology-lecture | lecture-coordinator |
| [Qt desktop UI](profiles/qt-desktop-ui/README.md) | interface | qt-ui-ux-flows, qt-cpp-design-system | qt-interface-designer |
| [Meteorological workstation](profiles/meteo-workstation/README.md) | interface | meteo-operational-flows, meteorologist-workstation-ux | meteo-workstation-designer |
| [Docomator document workbench](docs/docomator-ui-profile.md) | interface | document-workstation-ux, offline-web-interface-engineering | Focused workflow |
| [Kafedra Planner / document workspace](profiles/kafedra-planner/README.md) | interface | kafedra-workspace-orchestrator | kafedra-workspace-orchestrator |

## URL, checkout and native agents

When the user supplies only this repository URL, read README.md, this page, the selected SKILL.md and the named canonical role in agents/. Reading a URL does not install anything. Use actual delegation tools only when available; otherwise carry out the permitted sequential work and label any missing independent review.

When this repository is opened as a project, Codex uses .agents/skills and .codex/agents. Antigravity uses .agents/skills and .agents/agents.json, which points to integrations/antigravity/agents. Platform setup and capability limits are described in integrations/README.md. The inherited runtime controls tools, permissions and models.

The parent owns user dialogue and synthesis. A child receives the task, versioned inputs, relevant skill/role, output path, criteria, permissions and stop conditions. Use a separate context for substantive review. A role name or simulated dialogue is not independent execution.

## No matching specialized workflow

Inspect metadata in .agents/skills/README.md and agents/README.md for a genuine match. If none exists, use the host's ordinary capabilities and state any specific gap. Do not silently use lecture/UI/builder workflows or invent a skill. Ask a short question only if the requested output remains ambiguous.

Do not route an unsupported scientific article to lecture authoring just because it is a document, or to agent-system design just because agents will perform the work. Distinguish missing domain instructions from a missing tool or source.

## Local navigation commands

```bash
bin/ai-skills list tasks
bin/ai-skills route "Делай лекцию об устойчивости атмосферы" --json
bin/ai-skills list profiles
```

The route command is a read-only keyword shortlist. Negation, mixed intents and unfamiliar wording require the parent to interpret the actual request; its output is neither a permission grant nor an automatic agent launch.

## Add another task family

1. Define a genuine output and a focused entry skill; reuse existing roles when their outputs fit.
2. Add its route and optional profile to catalog/tasks.json, with positive examples and a clear boundary.
3. Register skill metadata and canonical roles, keep platform adapters in parity, and regenerate TASKS.md.
4. Add positive, negative and overlap cases to routing validation; test fresh-context behavior as well as path integrity.
5. Preserve project-local authority, existing routes and honest readiness claims.
