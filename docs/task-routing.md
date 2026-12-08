# Task routing contract

## One canonical task catalog

[`catalog/tasks.json`](../catalog/tasks.json) is the source for task families and profile metadata. [`TASKS.md`](../TASKS.md) is its generated human entry, not a second manually maintained router. Detailed instructions remain in focused skills and profile documents.

The parent first identifies the requested result, then the relevant subject or stack. Read metadata before selected `SKILL.md` bodies and role contracts; do not preload all skills or instantiate the whole role catalog. Existing user decisions, explicit skill choices and project-local authority take precedence over reusable defaults.

The boundary is practical: “Сделай лекцию” uses `create-lecture`; meteorological education adds `meteorology-lecture` and its profile. “Разработай систему агентов для лекций” uses `build-agent-system`. Interface work keeps the established `ui-skill-router`. A scientific weather article uses `create-research-article`; a professional procedure uses `create-regulation`; a textbook uses `create-textbook`. They share professional-document contracts and activate only the chosen genre. Meteorology or DOCX alone does not imply lecture or interface work.

For several requested outputs, make a short dependency plan and route each output. Negated examples, quoted tasks and background context are not instructions to execute those workflows.

## Read-only CLI assistance

Catalog and native metadata tooling requires Python 3.11 or newer. Pandoc is not needed for discovery or routing.

```bash
bin/ai-skills list tasks
bin/ai-skills list profiles
bin/ai-skills route "Сделай лекцию об устойчивости атмосферы" --json
bin/ai-skills route "Лекция о конвекции" --task-id lecture --json
```

`route '<query>' [--json] [--task-id <id>]` offers a keyword-based shortlist. It does not launch agents, read every skill, approve external actions or decide whether the work is complete. `--task-id` selects a catalog entry explicitly; it still grants no execution permission. The parent interprets the whole request and can override a suggestion under the user's instructions and runtime capabilities.

## URL, checkout and actual execution

With a URL, read the repository entry, the selected skill/profile and canonical role. Reading does not install anything. With this repository checked out, `.codex/agents/` contains generated Codex project adapters; `.agents/agents.json` points Antigravity to `integrations/antigravity/agents/`. Shared skills remain in `.agents/skills/`. Claude Code adapters are maintained alongside them under `integrations/claude/agents/`.

The host controls native discovery, model choices, tools and permissions. Use actual delegation when available. Give each child a bounded objective, versioned inputs, the relevant role/skill, owned output, criteria and stop conditions. The parent retains dialogue and synthesis. A separate reviewer context is required to claim independent review; a sequential role simulation is disclosed self-review.

See [installation and registration](installation-and-registration.md), [platform adapters](../integrations/README.md), [Codex subagents documentation](https://developers.openai.com/codex/subagents/) and [Antigravity customization discovery](https://antigravity.google/docs/customization-discovery/). Generated adapters and local checks do not establish a live IDE test.

## Lecture-specific state

The [meteorology lecture profile](../profiles/meteorology-lectures/README.md) records the teacher/department use case, audience adaptation, source-backed physical explanations, 90-minute baseline, main and deeper mathematical layers, and complete DOCX text.

The user agrees the central idea, learning outcomes and plan before full drafting; preliminary source checks may support that concept. The system then completes research, writing, review and correction autonomously within the concept; the user personally accepts the result. Routine source checks and reviewer corrections do not introduce new approval ceremonies. Material changes to the agreed concept are surfaced to its decision owner. A proposed concept, a structural validator and a finished lecture are different results.

## Professional-document state

Article, regulation and textbook routes use one shared profile and six optional functions, led by `document-coordinator`. Select the article type and reader task, account for source meaning and substantive changes, establish applicable norms early, and bind review to the delivered version. Only calculations require the computational function; a literature review is not blocked by missing experimental data. The user retains final acceptance. Do not transfer the lecture-specific concept approval gate to all genres.

The generic professional-document profile lists available entry skills; load only the one selected by the route. The polar-mesocyclone overlay is eligible only for `research-article`. Journal examples are optional and require a matching destination and a fresh requirements check. None of these routes modifies a document-workbench application merely because the output is DOCX.

## No specialized match

Inspect metadata in [the skill catalog](../.agents/skills/README.md) and [role catalog](../agents/README.md) for a genuine fit. If none exists, use the host's normal capabilities and name the precise missing source, instruction or tool. Do not force an unfamiliar task into the builder, lecture or UI workflow. Ask a short question only when uncertainty about the requested result changes the next useful action.

Integration into an established repository remains governed by `existing-project-integration`: inventory local instructions and roles, preserve same-name local artifacts, and make only justified additions. Task discovery does not authorize overwriting project memory.

## Adding a task family

1. Add a clearly bounded output family to `catalog/tasks.json`, including useful examples, exclusions and any profile eligibility. A new subject alone may only need a profile.
2. Create or reuse a focused entry skill and register its metadata in `.agents/skills/README.md`. Keep detailed rules out of the task catalog.
3. Add canonical roles only for distinct outputs that justify them; reuse established project roles when appropriate. Maintain adapters under `integrations/codex/agents`, `integrations/claude/agents` and `integrations/antigravity/agents`.
4. Regenerate task navigation and Codex mirrors from their sources; keep the Antigravity manifest pointing at its canonical adapter directory:

```bash
python3 scripts/task_catalog.py render --write
python3 scripts/sync-native-agents.py --write
```

5. Run catalog/path, native-adapter and skill/package checks, plus focused positive, negative and overlap routing tests. Include ambiguous, negated and unsupported requests. Use the available behavioral evaluation to distinguish structural coverage from actual model behavior.

```bash
python3 scripts/task_catalog.py validate --check-index
python3 scripts/sync-native-agents.py --check
python3 scripts/test-task-routing.py
python3 scripts/test-native-agents.py
bash scripts/validate-skills.sh
bash scripts/validate-package.sh
```

Keep current UI/domain routes and non-invasive project integration intact. Report separately what is designed, implemented, structurally checked, behaviorally tested and actually executed in a native host.

See [observed routing and package checks](task-routing-evaluation.md) for the current test scope and native-runtime limitations.
