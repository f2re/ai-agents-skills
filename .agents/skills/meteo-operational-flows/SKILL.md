---
name: meteo-operational-flows
description: End-to-end meteorological operational UI/UX flows covering valid-time navigation, radar gaps/playback, map zoom/LOD/probe, partial-layer recovery, linked Qwt/scientific plots, model/cycle/grid comparison, hazards and Current/Archive switching across Qt/Qwt and offline WebUI.
---

# Meteorological Operational Flows

Use this skill for end-to-end operator interactions in meteorological workstations (both **Qt/Qwt desktop** and **offline WebUI maps**). See [`profiles/meteo-workstation/`](../../../profiles/meteo-workstation/README.md) for worked sequence diagrams, patterns and fail-fast gates.

Do **not** load meteorological skills for document-only workflows (such as Docomator or Kafedra Planner).

## Product and handoff contract

For changed product identity, comparison or display-state semantics, apply [PRODUCT_CONTRACT](../../../profiles/meteo-workstation/PRODUCT_CONTRACT.md). Return the operator question, versioned product identity, intended comparison, compatibility verdict, requested/rendered state axes and actual domain-verification evidence. Load only the applicable dimensions.

## Core operational flows

### 1. Forecast navigation (`Model/Run context + Valid-Time spine + derived +Lead`)

- Keep valid time (`T`) as the primary navigable axis; express model/center/run as compact context and show `lead = valid_time - run` as derived metadata instead of a fourth independent selector.
- Support adaptive stepping on rapid wheel/keyboard repeat (`1 h → 3 h → 6 h → 12 h`) with transient effective-step visibility (`шаг 3 ч`), coalescing and revision-token cancellation.
- Never jump silently across unavailable model runs or substitute another source without explicit provenance.

### 2. Radar, satellite & nowcast playback

- Keep the timeline rail compact (`44–64 px`) with exact timestamps on the selected frame, latest/live marker, hour/date transitions and accessible hover/focus readouts.
- Mark the `Факт | Прогноз/Nowcast` boundary with non-color cues (divider + badge + stroke/fill pattern).
- Preserve missing terms on their true temporal positions as honest gaps (`нет файла`, `источник задержан`) — never compress time or interpolate unmeasured echoes.
- Keep data interval (`5/10/15 min`) distinct from playback FPS (`1/2/4 fps`), prefetch ±1–2 neighboring frames, keep previous valid map frames during local pending, and never force-jump back to `Live` while browsing history.

### 3. Map viewport zoom, LOD & point probe

- Anchor wheel/trackpad zoom around the pointer coordinate and normalize `pixelDelta` vs `angleDelta`; keep pan/zoom responsive while layers load.
- Apply hysteresis at semantic LOD thresholds and avoid changing selected valid time or active tool during pan/zoom.
- Keep hover readouts fast and side-effect-free; reserve heavy profile/vertical-section fetches for explicit probe clicks.

### 4. Multi-layer composition & partial-layer recovery

- Summarize active layers cleanly with a contextual popover/inspector rather than a permanent sidebar checkbox wall.
- Isolate pending/stale/failed status per layer (`[⚠ Ошибка · Повтор]`) so one failed overlay never clears healthy layers or blocks map interaction.

### 5. Linked Qwt & scientific plots, model comparison & hazards

- Synchronize crosshair valid time across linked plots (snapping to discrete forecast timestamps), separating hover preview from global selection commit.
- Apply extrema-preserving display LOD/decimation without mutating source data (and disable Qwt `FilterPoints` over custom LOD).
- Preserve `T` when switching compatible models, show human-readable names/units before internal `identity/center/net_type`, disclose archive calendars only in `Архив` mode, and include phenomenon + area + window + source basis on every hazard alert.
- For any change affecting physical quantities, units, grids, isolines or time semantics, require final meteorological verification. Resolve meteorologist-validator or the project's alternative through PRODUCT_CONTRACT into an actually available role, tool or responsible human. An unavailable mandatory criterion remains unverified; continue independent permitted work without declaring domain acceptance.

## Patterns

- Valid-time spine with compact model/run context and derived `+lead` metadata.
- Previous valid frame/field retention with local slot/layer pending and monotonic revision tokens.
- True temporal gap preservation and non-color `Факт | Прогноз/Nowcast` separation.
- Extrema-preserving scientific LOD and synchronized discrete crosshair.
- Contextual layer summary + popover with independent per-layer retry.

## Anti-patterns

- Exposing `Model + Run + Lead + Time + Apply` as sequential dropdowns.
- Compressing missing radar slots or morphing/interpolating synthetic clouds between sparse frames.
- Mixing `Факт` and `Прогноз`, or letting playback speed (`2x`) alter forecast time steps (`2 h`).
- Wiping the weather map with a blocking global spinner between steps or on single-layer errors.
- Allowing a stale async response to overwrite a newer selected valid time or model cycle.
- Using internal `identity/center/net_type` codes as primary UI labels or silently subtracting incompatible grids.
