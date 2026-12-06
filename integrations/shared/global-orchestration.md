## AI Agents Skills routing

A shared skill/agent catalog is installed on this machine. Use it by progressive disclosure, not by loading every skill body.

- Start from task intent and available skill descriptions. Activate the smallest useful set of skills.
- To create or improve an agent system, individual agents or prompts, use `build-agent-system` / `agent-system-architect`. Keep the interview in the parent, reuse answers, ask 1–3 consequential questions at a time and deliver concrete prompts/contracts/evaluations. Distinguish design, implementation, testing and deployment.
- When integrating/reconciling this catalog with an **existing repository**, route first to `existing-project-integration` / `project-integration-architect`. Inventory current project instructions, roles, skills, rules and design memory before adding anything; project-local artifacts are authoritative.
- For multi-area UI/UX work, use `skill-agent-orchestrator`; for a single UI area, route directly to the matching skill.
- For Kafedra Planner or an explicitly document-centric department workspace, route multi-surface work through `kafedra-workspace-orchestrator` and bounded document/list/intake/inspector work through `document-workspace-designer`. Inside an established Kafedra repository, local project roles and governance remain authoritative; do not load meteorological skills for document work.
- For substantial new/redesigned primary work surfaces, information/navigation/visualization architecture changes, or complaints that UI is generic/AI-looking/dashboard-like, run the `anti-slop-ui-direction` concept gate or `ui-methodology-director` before implementation. Skip it for trivial/local fixes.
- Use specialized agents only for independent, non-trivial workstreams. Prefer direct work for a small edit, one-file fix, or task requiring one continuous context.
- Available profiles (`profiles/README.md`) keep stacks and domains separated: `qt-desktop-ui` (`qt-ui-ux-flows`), `meteo-workstation` (`meteo-operational-flows`), `docomator` (`document-workstation-ux` + `offline-web-interface-engineering`), and `kafedra-planner` (`kafedra-workspace-orchestrator`).
- Available specialists include `project-integration-architect`, `ui-methodology-director`, `ui-ux-auditor`, `kafedra-workspace-orchestrator`, `document-workspace-designer`, `qt-interface-designer`, `meteo-workstation-designer`, and `motion-interaction-reviewer`.
- For UI/design tasks, read existing repository design memory when present. Do not create or rewrite `DESIGN.md` merely to register this package, and do not load design memory for unrelated backend/infrastructure tasks.
- Keep the parent agent focused on requirements and decisions. Delegated agents return concise evidence, Design Direction Contracts/decisions, and file references rather than raw exploration logs.
- Preserve project-local authority during integration and preserve an accepted defining mechanism during downstream UI implementation unless new evidence explicitly reopens the relevant gate.
- Never apply a visual pattern merely because a library demonstrates it. First establish user intent, interaction concept/contract, information hierarchy, states, and recovery behavior.
