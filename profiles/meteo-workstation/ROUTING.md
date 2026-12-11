# Meteorological Workstation Routing

Route each meteorological task to the affected domain skills and target stack only. Do not load every weather skill for a local fix, and do not skip physical/meteorological verification when data semantics change.

## Route 0 — project authority & scientific validation

Check repository-local `AGENTS.md`, `DESIGN.md`, applicable lifecycle contracts (including GRACE when the project uses it) and meteorological verification rules before altering layout or a data contract. Final outputs affecting observations, forecasts, units, isolines or time semantics require meteorological domain review.

Use [PRODUCT_CONTRACT](PRODUCT_CONTRACT.md) to resolve the example meteorologist-validator hook into an actually available project role, tool or human. Pass the changed versions, criteria and evidence. If a mandatory criterion has no available checker, report unverified for that criterion and complete independent permitted work; do not fabricate a role or physical PASS.

## Route 1 — new primary weather surface or workstation redesign

Examples: redesigned synoptic workstation, new forecast/nowcast workspace, multi-pane atmospheric analyzer.

1. `design-evidence-and-intent` (if operator workflow is unclear)
2. `anti-slop-ui-direction` (`ui-methodology-director`) → Design Direction Contract
3. `meteo-operational-flows` + `meteorologist-workstation-ux`
4. affected domain skills (`radar-timeline-and-playback`, `time-data-navigation`, `viewport-map-interactions`, `meteorological-visualization`)
5. target stack skill (`qt-ui-ux-flows` + `qt-cpp-design-system` for Qt/Qwt; `offline-web-interface-engineering` for offline WebUI)
6. `ui-audit-and-acceptance` + physical meteorological validation

## Route 2 — overloaded Model / Run / Lead / Time / Layer control bar

Examples: `Model [▼] Run [▼] Lead [▼] Time [▼] [<] [>] [Apply]` or permanent checkbox wall of layers.

1. `design-evidence-and-intent`
2. `dense-controls-and-selection` (Interaction Recomposition Pass)
3. `meteo-operational-flows` (Flow 1 or Flow 4)
4. `time-data-navigation` (separate valid time, run and derived `+lead`)
5. `states-errors-and-recovery`
6. `ui-audit-and-acceptance`

Never collapse independent meteorological axes (for example `run` and `valid_time`) merely to reduce widget count.

## Route 3 — radar, satellite & nowcast timelines

- `meteo-operational-flows` (Flow 2)
- `radar-timeline-and-playback`
- `gesture-and-direct-manipulation` (when drag/scrub/wheel is involved)
- `states-errors-and-recovery` (slot pending, missing slots, retry)

## Route 4 — map viewport, cursor zoom, LOD & point probe

- `meteo-operational-flows` (Flows 3 & 4)
- `viewport-map-interactions`
- `gesture-and-direct-manipulation`
- `states-errors-and-recovery`
- target stack layer (`qt-cpp-design-system` or `offline-web-interface-engineering`)

## Route 5 — Qwt & scientific plots (meteogram, vertical section, aerology)

- `meteo-operational-flows` (Flow 5)
- `meteorological-visualization`
- `time-data-navigation` (UTC axis, discrete time snapping)
- `qt-cpp-design-system` / `qt-ui-ux-flows` (off-thread calculation, Qwt scene/LOD, export fidelity)
- `ui-audit-and-acceptance`

## Route 6 — model/cycle/grid comparison & hazards / Current vs Archive

- `meteo-operational-flows` (Flows 6 & 7)
- `meteorologist-workstation-ux`
- `time-data-navigation`
- `operator-accessibility-and-safety`

For Route 6 comparisons, first state the intended operation and evaluate PRODUCT_CONTRACT identity/support/transformations. Carry the resulting compatible / transformation_required / incompatible / unknown verdict into implementation and acceptance.

## Agent composition

- `meteo-workstation-designer` — meteorological domain semantics, timeline/model recomposition, radar/map/scientific UX.
- `qt-interface-designer` — native Qt/Qwt Widgets/C++ implementation (only for Qt targets).
- `ui-ux-auditor` — evidence-first audit of click tax, state truth and provenance visibility.
- `motion-interaction-reviewer` — wheel acceleration, scrub feel and zero-tax stepping.
- `ui-methodology-director` — macro primary-surface concept gate only.

## Stop conditions

Skip macro Anti-Slop when changing a single control cluster, adding missing-frame markers or fixing async stale races within an already accepted workstation layout.
