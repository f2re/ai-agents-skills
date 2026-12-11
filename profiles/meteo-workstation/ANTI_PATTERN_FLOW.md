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
Run ui-audit-and-acceptance + resolved project domain verification (PRODUCT_CONTRACT)
```

## Meteo Truth Test

Verify every modified view against real meteorological edge cases:

1. Can a stale field (`shown != requested` or delayed cycle) be mistaken for current?
2. Does switching models across incompatible grids (`net_type` / axes) silently subtract or misalign values?
3. Are physical boundaries respected (`dew point <= temperature`, explicit units, exact UTC/date transitions)?
4. Does the intended comparison respect temporal support/statistic, vertical reference and spatial support, with any transformation traced and checked? Same units, endpoint and grid do not justify subtracting unlike accumulation intervals.
5. Has the required physical checker actually been resolved and run on these versions? Follow [PRODUCT_CONTRACT](PRODUCT_CONTRACT.md); missing evidence remains unverified.

Any distortion of meteorological meaning is a **BLOCK**.

## Click-Tax Test (Time/Model cluster)

Bad: `Model [▼] → Run [▼] → Lead [▼] → Time [▼] → Apply` (5 steps, repeated popups).
Target: `Context chip (ECMWF 00Z ▼) + Valid-Time spine (18:00Z, derived +18 h)` with instant `Left`/`Right` keyboard stepping and `Home` for `Latest`.

## Animation-Tax & Motion Honesty Test

- Frame stepping (`Left`/`Right`), crosshair tracking and zoom must respond at 0 ms animation delay.
- Radar playback transitions must not morph or interpolate clouds/precipitation between sparse frames unless explicitly derived and labeled.

## Acceptance outcome

- **PASS** — provenance, fact/forecast boundary, gaps, extrema-preserving LOD, local pending, operation-specific comparability and required physical checks all hold with evidence for the inspected version.
- **UNVERIFIED** — an applicable mandatory criterion lacks evidence or an available checker; name the criterion and next needed action without blocking independent permitted work.
- **REVISE** — data is scientifically valid but operator intent is slowed by selector chains, permanent drawers or un-coalesced requests.
- **BLOCK** — meteorological distortion, hidden missing slots, stale valid-time overwrite, silent model fallback or missing units/freshness.
