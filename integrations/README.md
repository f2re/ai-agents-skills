# Platform integrations

The canonical skills live once under `.agents/skills/`, role contracts under `agents/`, and task metadata in [`catalog/tasks.json`](../catalog/tasks.json). The [role registry](../catalog/roles.json) and [role map](../catalog/ROLE_MAP.md) identify functions and unique outputs. Every adapter embeds its complete canonical role core through deterministic generation; non-lecture adapters also embed the shared assignment/authority contract. Domain layers remain focused and shared. Select the task through [`TASKS.md`](../TASKS.md), then load focused instructions.

- [`codex/agents`](codex/agents/) — custom Codex TOML agents.
- [`claude/agents`](claude/agents/) — Claude Code Markdown subagents; skills are discovered at runtime rather than preloaded wholesale.
- [`antigravity/agents`](antigravity/agents/) — Google Antigravity custom agents/subagents.
- [`shared`](shared/) — compact shared routing text. Global installation may use a managed block; smart project integration does **not** inject a generic shared block into project root instructions.

## Checkout discovery

Codex project definitions under `.codex/agents/` are generated from `codex/agents/`. Antigravity's `.agents/agents.json` manifest points to `antigravity/agents/`. Both discover shared skills under `.agents/skills/`. The lecture team has six canonical roles: `lecture-coordinator` (Командир), `lecture-concept-mapper` (Картографиня), `lecture-researcher` (Нестор), `lecture-author` (Серафим), `lecture-reviewer` (Фома) and `lecture-audience-advocate` (Ерёма). Adapters exist for all three platforms and contain each role's full core instructions; native identifiers follow each platform's adapter format.

Professional documents add six canonical functions: `document-coordinator`, `document-methodologist`, `document-computational-researcher`, `document-author`, `document-reviewer` and `document-production-editor`. All three platforms route them to the shared profile; the coordinator activates only functions needed by the task. Existing lecture and UI roles retain their scope.

Use Python 3.11 or newer and regenerate Codex mirrors after adapter changes:

```bash
python3 scripts/sync-lecture-agents.py --write
python3 scripts/sync-role-agents.py --write
python3 scripts/sync-native-agents.py --write
```

Keep `.agents/agents.json` pointing at the canonical Antigravity adapter directory; the sync command does not regenerate that manifest.

Opening a repository URL only exposes readable instructions. It does not install these adapters, grant tools or launch native agents. Use actual subagent tools when available; otherwise disclose sequential execution and self-review. Generated files and structural parity do not prove a live IDE run. See [installation and registration](../docs/installation-and-registration.md).

## Integration into another project

Existing-project onboarding is handled by `existing-project-integration` + `project-integration-architect`. The deterministic CLI stages only that integration role and adapter metadata, then lets repository-aware semantic analysis decide whether any other role/rule should be added or mapped into an existing project role.

Do not fork the skill content into each platform integration. Generated adapters embed the canonical role contract so identity and method reach the launched agent; edit canonical cores and metadata, then regenerate. Lecture bindings remain owned by sync-lecture-agents.py; other roles by sync-role-agents.py. The latter's --adopt-managed flag is only for an explicit one-time migration of existing package-managed files; ordinary updates need only --write. Both refuse unmanaged destinations and symlinks before writing. Do not use platform templates as a reason to replace project-local roles with library roles.
