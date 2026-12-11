# Meteorological Workstation Profile

This profile defines operational UI/UX flows and scientific honesty invariants for meteorological workstations across **Qt/Qwt desktop products** (maps, radar/satellite timelines, meteograms, vertical sections, aerological diagrams) and **offline WebUI mapping surfaces** (OpenLayers / WebGL2 / Canvas2D).

## Product job

An operational forecaster must be able to answer within seconds:

> What is happening now (`Факт`), what changed recently, what is expected next (`Nowcast` / `Прогноз`), where is the hazardous zone, which model/cycle/grid am I viewing, and how fresh and trustworthy is the data?

The primary surface is therefore the **map, radar sequence or scientific plot**, never a generic grid of equal-weight KPI cards or permanent configuration drawers.

## Default surface model

1. **Primary operational canvas:** geo-referenced weather map, Qwt profile/time-series plot or aerological diagram.
2. **Compact valid-time rail (44–64 px):** single timeline spine with exact timestamps, gap preservation, fact/nowcast/forecast boundary and local slot pending state.
3. **Explicit data identity header/chip:** human-readable parameter, unit, valid time (UTC/timezone policy), model/center/cycle, derived `+lead`, freshness age and completeness status.
4. **Contextual layer & model selectors:** compact active-layer summary + popover/inspector and searchable model/station selection.
5. **Linked inspection / crosshair:** coordinate/value probe or synchronized plot cursor that reads exact values without mutating global selection unexpectedly.

## Core meteorological UX invariants

- **Scientific truth outranks visual minimalism:** never hide valid time, model run/cycle, unit, freshness or missing-data gaps to make the interface look "clean".
- **Separate time axes cleanly:** valid time (`T`), model initialization/cycle (`run`), derived lead (`lead = valid_time - run`), data interval (`5/10/15 min`, `1/3/6 h`) and playback FPS (`1x/2x/4x`) are distinct concepts.
- **Explicit `Факт / Nowcast / Прогноз` boundary:** never blur measured observations with numerical forecasts; distinguish them with non-color cues (divider, line style, badge, stroke) in addition to color.
- **Honest temporal & spatial gaps:** missing radar/observation terms stay on their true temporal positions with reason (`нет файла`, `источник задержан`, `ошибка декодирования`); never compress time or interpolate missing measurements silently.
- **Preserve context during async updates:** keep the previous valid map/plot visible with local pending feedback while loading the next valid time, model or layer; stale responses never overwrite a newer selection.
- **Extrema-preserving scientific LOD:** display decimation for Qwt/canvas plots must preserve physical extrema (peaks, minima, jumps, fronts) and never alter underlying meteorological values.
- **Gesture axis isolation:** cursor-anchored map zoom, pan, time scrub, vertical level switch and point probe must stay orthogonal — one gesture moves one axis.
- **Hazard color discipline:** reserve alert reds/ambers for actual meteorological hazards/warnings paired with text, icons or patterns; never spend hazard colors on decorative chrome.
- **Physical domain validation wins:** no UI change affecting decoded fields, units, timestamps, isolines, grids or forecasts receives unconditional physical acceptance without domain verification. Resolve meteorologist-validator or the project's alternative as described in PRODUCT_CONTRACT; missing execution/evidence leaves the affected criterion unverified.

## Shared product contract

Use [PRODUCT_CONTRACT](PRODUCT_CONTRACT.md) for product identity, operation-specific comparison, orthogonal requested/rendered states and resolution of real domain verification. Temporal support/statistic and vertical/spatial reference matter in addition to units, valid time and grid. Carry its applicable part between designer, implementer and reviewer.

Layout widths and response times in this profile are design targets until measured for the actual project and content.

## Cross-stack support

- For native **Qt / Qwt** products: combine this profile with `profiles/qt-desktop-ui/` and `qt-cpp-design-system`.
- For **offline WebUI** weather maps: combine this profile with `offline-web-interface-engineering`, keeping assets, projections and tile sources offline-safe.

## Skill routing

Start with [`meteo-operational-flows`](../../.agents/skills/meteo-operational-flows/SKILL.md) and [`meteorologist-workstation-ux`](../../.agents/skills/meteorologist-workstation-ux/SKILL.md), then load only the affected domain skills (`radar-timeline-and-playback`, `time-data-navigation`, `viewport-map-interactions`, `meteorological-visualization`).

## Read next

- [PRODUCT_CONTRACT.md](PRODUCT_CONTRACT.md) — identity, comparability, state axes and domain-verification handoff.

- [`ROUTING.md`](ROUTING.md) — meteorological task-to-skill routing.
- [`REFERENCE_FLOWS.md`](REFERENCE_FLOWS.md) — 7 canonical meteorological operational flows.
- [`PATTERNS_AND_ANTIPATTERNS.md`](PATTERNS_AND_ANTIPATTERNS.md) — meteorological UX patterns and anti-patterns.
- [`ANTI_PATTERN_FLOW.md`](ANTI_PATTERN_FLOW.md) — fail-fast gate for operational correctness and interaction quality.
