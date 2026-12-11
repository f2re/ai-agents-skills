# Anti-pattern diagnostic flow for Meteorological Workstations

Run this gate before accepting any meteorological UI flow. A clean visual theme that distorts valid time, mixes `Факт` with `Прогноз`, hides missing frames or drops units is a critical defect.

```text
START
  ↓
Does the map, radar canvas or scientific plot dominate the viewport?
  ├─ no / buried under dashboard cards or permanent metadata panels → REVISE: hierarchy & contextual disclosure
  └─ yes
        ↓
Can an operator identify parameter, unit, valid time (UTC/TZ), model/run, +lead & freshness in <5 s?
  ├─ no → BLOCK: missing meteorological provenance
  └─ yes
        ↓
Are `Факт`, `Nowcast` and `Прогноз` visually separated without relying on color alone?
  ├─ no → BLOCK: observed/forecast boundary violation
  └─ yes
        ↓
Do missing radar/observation terms stay on true time positions instead of compressing or inventing echoes?
  ├─ no → BLOCK: temporal honesty violation
  └─ yes
        ↓
Are valid time, model run, derived lead, data interval and playback FPS kept distinct?
  ├─ no (e.g., Model + Run + Lead + Time + Apply selector chain or 2x speed = 2h step) → REVISE: Interaction Recomposition
  └─ yes
        ↓
Can rapid stepping or a slow layer overwrite a newer valid time or wipe out the visible map?
  ├─ yes → BLOCK: enforce revision token, previous-frame retention & local pending
  └─ no
        ↓
Does plot LOD/decimation preserve extrema and keep source measurements unmutated?
  ├─ no → BLOCK: scientific data distortion
  └─ yes
        ↓
Does a single gesture change only one axis (cursor-anchored zoom vs time vs probe)?
  ├─ no → REVISE: isolate gesture axes and debounce hover vs commit
  └─ yes
        ↓
Run ui-audit-and-acceptance + domain review resolved through PRODUCT_CONTRACT.md
```

## Meteo Truth Test

Verify every modified view against real meteorological edge cases:

1. Can a stale field (`shown != requested` or delayed cycle) be mistaken for current?
2. Does switching models across incompatible grids (`net_type` / axes) silently subtract or misalign values?
3. Are physical boundaries respected (`dew point <= temperature`, explicit units, exact UTC/date transitions)?
4. Does the named comparison satisfy temporal/statistical, vertical and spatial support in [PRODUCT_CONTRACT.md](PRODUCT_CONTRACT.md)? Same units and end time are insufficient.
5. Are requested, rendered and preview identities distinct when they differ, with request state and freshness on separate axes?

Any distortion of meteorological meaning is a **BLOCK**.

## Click-Tax Test (Time/Model cluster)

Bad: `Model [▼] → Run [▼] → Lead [▼] → Time [▼] → Apply` (5 steps, repeated popups).
Target: `Context chip (ECMWF 00Z ▼) + Valid-Time spine (18:00Z, derived +18 h)` with instant `Left`/`Right` keyboard stepping and `Home` for `Latest`.

## Animation-Tax & Motion Honesty Test

- Frame stepping (`Left`/`Right`), crosshair tracking and zoom must respond at 0 ms animation delay.
- Radar playback transitions must not morph or interpolate clouds/precipitation between sparse frames unless explicitly derived and labeled.

## Acceptance outcome

- **PASS** — provenance, fact/forecast boundary, gaps, extrema-preserving LOD, local pending and physical validity all hold.
- **REVISE** — data is scientifically valid but operator intent is slowed by selector chains, permanent drawers or un-coalesced requests.
- **BLOCK** — meteorological distortion, hidden missing slots, stale valid-time overwrite, silent model fallback or missing units/freshness.
- **UNVERIFIED** — a required physical criterion lacks actual evidence or an available domain reviewer. Identify that criterion and missing capability; do not issue overall PASS. Independent UI checks can still have their own results.

The `<5 s` identification goal and `0 ms` added animation delay are design targets. Report an achieved value only after observing the specified scenario and measurement conditions.
