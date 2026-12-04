#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
fail(){ echo "ERROR: $*" >&2; exit 1; }

[[ -f "$ROOT/profiles/README.md" ]] || fail "missing profiles/README.md"

for profile in qt-desktop-ui meteo-workstation; do
  for doc in README.md ROUTING.md REFERENCE_FLOWS.md PATTERNS_AND_ANTIPATTERNS.md ANTI_PATTERN_FLOW.md; do
    file="$ROOT/profiles/$profile/$doc"
    [[ -f "$file" ]] || fail "missing profile file: ${file#"$ROOT"/}"
  done
done

for skill in qt-ui-ux-flows meteo-operational-flows; do
  file="$ROOT/.agents/skills/$skill/SKILL.md"
  [[ -f "$file" ]] || fail "missing flow skill: $skill"
  grep -q "^name: $skill$" "$file" || fail "$skill frontmatter name mismatch"
  grep -Eq '^## (Patterns|Паттерны)$' "$file" || fail "$skill lacks Patterns section"
  grep -Eq '^## (Anti-patterns|Антипаттерны)$' "$file" || fail "$skill lacks Anti-patterns section"
done

router="$ROOT/.agents/skills/ui-skill-router/SKILL.md"
orchestrator="$ROOT/.agents/skills/skill-agent-orchestrator/SKILL.md"
audit="$ROOT/.agents/skills/ui-audit-and-acceptance/SKILL.md"
catalog="$ROOT/.agents/skills/README.md"

grep -q 'qt-ui-ux-flows' "$router" || fail "UI router lacks qt-ui-ux-flows"
grep -q 'meteo-operational-flows' "$router" || fail "UI router lacks meteo-operational-flows"
grep -q 'profiles/qt-desktop-ui/' "$router" || fail "UI router lacks qt-desktop-ui profile ref"
grep -q 'profiles/meteo-workstation/' "$router" || fail "UI router lacks meteo-workstation profile ref"
grep -q 'Offline web meteorological map' "$router" || fail "UI router lacks offline web meteo route"

grep -q 'profiles/README.md' "$orchestrator" || fail "orchestrator lacks profiles/README.md ref"
grep -q 'qt-ui-ux-flows' "$orchestrator" || fail "orchestrator lacks qt-ui-ux-flows"
grep -q 'meteo-operational-flows' "$orchestrator" || fail "orchestrator lacks meteo-operational-flows"

grep -q 'profiles/qt-desktop-ui/ANTI_PATTERN_FLOW.md' "$audit" || fail "acceptance lacks Qt gate ref"
grep -q 'profiles/meteo-workstation/ANTI_PATTERN_FLOW.md' "$audit" || fail "acceptance lacks Meteo gate ref"

grep -q 'qt-ui-ux-flows' "$catalog" || fail "skill catalog lacks qt-ui-ux-flows"
grep -q 'meteo-operational-flows' "$catalog" || fail "skill catalog lacks meteo-operational-flows"
grep -q 'profiles/README.md' "$catalog" || fail "skill catalog lacks profiles/README.md"

for f in \
  "$ROOT/integrations/codex/agents/qt-interface-designer.toml" \
  "$ROOT/integrations/claude/agents/qt-interface-designer.md" \
  "$ROOT/integrations/antigravity/agents/qt-interface-designer/agent.md"; do
  grep -q 'qt-ui-ux-flows' "$f" || fail "$f lacks qt-ui-ux-flows reference"
done

for f in \
  "$ROOT/integrations/codex/agents/meteo-workstation-designer.toml" \
  "$ROOT/integrations/claude/agents/meteo-workstation-designer.md" \
  "$ROOT/integrations/antigravity/agents/meteo-workstation-designer/agent.md"; do
  grep -q 'meteo-operational-flows' "$f" || fail "$f lacks meteo-operational-flows reference"
done

# Core Qt UI/UX flow invariants.
qt_flows="$ROOT/profiles/qt-desktop-ui/REFERENCE_FLOWS.md"
grep -q 'QAbstractItemModel' "$qt_flows" || fail "Qt flows lack Model/View invariant"
grep -q 'requestRevision_' "$qt_flows" || fail "Qt flows lack revision token invariant"
grep -q 'QEventLoop::exec()' "$qt_flows" || fail "Qt flows lack nested QEventLoop guard"
grep -q 'QWheelEvent' "$qt_flows" || fail "Qt flows lack QWheelEvent normalization"

# Core meteorological operational flow invariants.
meteo_flows="$ROOT/profiles/meteo-workstation/REFERENCE_FLOWS.md"
grep -q 'Факт' "$meteo_flows" || fail "Meteo flows lack Факт boundary"
grep -q 'Прогноз' "$meteo_flows" || fail "Meteo flows lack Прогноз boundary"
grep -q 'lead = valid_time - run' "$meteo_flows" || fail "Meteo flows lack derived lead contract"
grep -q 'FilterPoints' "$meteo_flows" || fail "Meteo flows lack Qwt FilterPoints guard"
grep -q 'нет файла' "$meteo_flows" || fail "Meteo flows lack honest missing-slot state"

echo "Validated Qt desktop UI/UX and meteorological operational flow profiles, routing and invariants"
