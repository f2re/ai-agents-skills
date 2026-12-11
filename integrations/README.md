# Platform integrations

The canonical skills live once under `.agents/skills/`, role contracts under `agents/`, and task metadata in [`catalog/tasks.json`](../catalog/tasks.json). This directory contains platform-specific agent definitions and compact global registration text. All adapters embed their complete canonical role core through deterministic generation; non-lecture adapters also embed the shared task-assignment contract. Domain layers remain focused and shared. Select the task through [`TASKS.md`](../TASKS.md), then load focused instructions.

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

Do not fork the skill content into each platform integration. Platform templates should route to the shared skill catalog. Generated adapters embed the canonical role contract so identity and method reach the launched agent; edit the source and regenerate rather than fork platform-specific copies. Do not use platform templates as a reason to replace project-local roles with library roles.

## Canonical delivery for non-lecture roles

`catalog/role-bindings.json` separates the 16 non-lecture roles' display names and
platform metadata from `agents/<role_id>.md`. `scripts/sync-role-agents.py` embeds
each complete core and `agents/contracts/task-assignment.md` into all three native
formats. Both source SHA256 values and binding version are recorded in each
adapter. Canonical relative links resolve from the source role path, not from the
adapter directory or an unrelated caller repository.

Run `python3 scripts/sync-role-agents.py --check` and
`python3 scripts/test-role-agents.py` to check parity and mutation cases. A changed
core or assignment invalidates the corresponding generated output. Exact audited
legacy files may migrate; modified legacy bodies, unmanaged destinations, unknown
metadata, traversal and symlinks block writes before any destination is changed.
Generated blocks are managed; additional content outside them is preserved by
refusing regeneration. Intentional metadata updates require reconciling both the
manifest and that adapter's header explicitly, so local model/tool settings cannot
silently disappear. Other role files are not removed.

The live host must still confirm discovery and actual instruction delivery. These
checks do not attest to Antigravity/Codex/Claude execution or model behavior.
