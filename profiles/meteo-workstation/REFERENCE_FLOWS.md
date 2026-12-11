# Meteorological Workstation Reference Flows

These flows define end-to-end operational behavior for weather maps, radar/forecast timelines, model selectors and scientific plots.

## 1. Forecast time navigation (`Model/Run context + Valid-Time spine + derived +Lead`)

```text
Context chip: [ECMWF · 00Z (2026-09-01) ▼]   [Valid: 18:00Z  +18 h]   [Текущие | Архив]
  ↓ User steps Left/Right, wheels or drags valid-time spine
Immediate visual marker move + adaptive step ladder on rapid input (1 h → 3 h → 6 h → 12 h)
  ↓ coalesce / short debounce + cancel prior revision
Keep previous valid field/isolines on map + mark target valid time pending
  ├─ Ready → atomic swap; recompute derived lead = valid_time - run
  ├─ Beyond run horizon → do not jump cycles silently; offer explicit [Next available run] or mark unavailable
  └─ Stale reply from older step → discard silently (never overwrite newer valid time)
```

Rules:
- keep map extent, zoom and selected station unchanged across valid-time steps;
- never expose `lead` as a fourth competing dropdown when `Model + Run + Valid Time` already fixes it;
- reset adaptive acceleration shortly after input stops and display transient effective step (`шаг 3 ч`) when it increases.

## 2. Radar, satellite & nowcast timeline playback

```text
Compact rail (44–64 px): [|<] [▶/⏸] [>|] [Live/Последний]  ──●───○──|──◇──◇──  18:20Z (Факт)
  ↓ Click slot / Left-Right / Space / Drag scrub
Immediate slot selection + local pending indicator on target slot (0 ms keyboard transition)
  ↓ neighbor prefetch (±1..2 cached frames)
Missing slot at 18:10Z remains on its true time slot as outlined gap ("нет файла" / "задержка")
  ↓ Crossing observed → nowcast boundary
Thin divider + non-color stroke change separates Факт from Прогноз/Nowcast
  ├─ Play reaches uncached frame → pause locally or indicate wait; never fake smooth echo interpolation
  └─ Failed frame → keep map on last valid frame + per-slot [Повтор] without forcing jump back to Live
```

Rules:
- separate data interval (`5/10/15 min`) from playback wall-clock speed (`1/2/4 fps`);
- never force-jump back to `Live` while the operator is inspecting an earlier frame or archive slice.

## 3. Map viewport zoom, semantic LOD & point probe

```text
Pointer / Wheel / Key zoom or pan over weather map
  ├─ Wheel/trackpad → cursor-anchored zoom (normalized pixelDelta/angleDelta)
  ├─ Pan/zoom → world coordinate under pointer stays locked; loading layers do not block interaction
  └─ Cross semantic LOD threshold → apply hysteresis band + label visibility ("Изолинии: шаг 2 гПа")
  ↓ Hover vs Click Probe
Hover shows lightweight cached readout if non-intrusive (never reloads map layers)
Click/Probe requests exact point profile (value · unit · coordinates · valid time · model · freshness)
```

Rules:
- pan/zoom preserves selected valid time, model and active tool;
- probe/inspection never resets zoom or implicitly toggles layers.

## 4. Multi-layer map composition & partial-layer recovery

```text
Compact summary trigger: [Слои (3): Осадки · Ветер · Фронты ▼]  →  Trigger-anchored popover
  ↓ Toggle/reorder layer or adjust opacity
Affected layer requests update locally with its own revision token; healthy layers stay interactive
  ├─ Layer fails or times out → mark only that layer pill/row [⚠ Ошибка · Повтор]
  ├─ Layer older than active valid time → mark layer freshness explicitly ("данные 17:00Z, устарело")
  └─ Retry single failed layer → reloads only that layer without clearing healthy overlays
```

Rules:
- do not replace the map with a permanent checkbox sidebar that eats horizontal workspace;
- never show a global modal error or full-screen spinner when one optional overlay fails.

## 5. Linked Qwt & scientific plots (meteogram, vertical section, aerology)

```text
User moves crosshair / selects valid time across linked plots or map
  ↓ Hover preview (fast cached readout; zero map reload)
Snap crosshair to discrete forecast/observation timestamps unless continuous interpolation is explicit
  ↓ Extrema-preserving LOD / rendering
Render Qwt curves off-thread / decimate display only while preserving physical peaks, minima & inversions
  ↓ Ensemble / multi-model view
Distinguish spread / percentiles / probability / min-max explicitly; show human model names & units
  ↓ Explicit click / commit on plot timestamp
Sync map & sibling plots coherently without resetting zoom, altitude range or selected station
```

Rules:
- keep Qwt `FilterPoints` disabled over custom extrema-preserving LOD so sharp weather peaks are never shaved;
- keep transient overlays (crosshair, probe marker) separate from heavy base scene buffers;
- preserve exact physical scales, units and UTC headers on export (`QwtPlotRenderer`).

## 6. Model, cycle & grid comparison

Before comparison, name the operation and use [PRODUCT_CONTRACT](PRODUCT_CONTRACT.md). Check temporal support/statistic, vertical/spatial reference and transformations as well as units, time and grid. Preserve a compatible / transformation_required / incompatible / unknown verdict with its reasons. Different sources are allowed when intended; unlike product meanings are not silently equated.


```text
Searchable Model Selector: [ECMWF · 0.1° · 00Z ▼]  (human name first; identity/center/net_type in secondary details)
  ↓ User switches model or run cycle
Attempt to keep current valid time `T`
  ├─ Target model covers `T` → preserve `T`, load target field, recompute derived `+lead`
  ├─ Target model lacks `T` → show explicit status ("Срок 18:00Z недоступен в этом выпуске") + [Ближайший срок]
  └─ Switching back / comparing two models → preserve grid compatibility notice (do not silently subtract mismatched grids)
```

Rules:
- never expose raw `center=98 / net_type=3 / identity` as the primary label;
- never silently substitute another model, cycle or legacy fallback source without making the shown identity explicit.

## 7. Hazard monitoring & `Текущие / Архив` mode switching

```text
Hazard indicator / alert strip: [⚠ Шквал · ЦФО · 14:00–17:00Z · Радар/SIGMET]
  ↓ Activate hazard item
Pan/zoom map to affected area + align valid time to hazard onset (explicit undo/back to prior view)
  ↓ Mode switch [Текущие | Архив]
`Текущие`: live/recent valid-time spine without archive date clutter
`Архив`: disclose date/range picker inline near timeline without hiding map/plot
  ↓ Switching back to `Текущие`
Restore live boundary cleanly while keeping active layers and map region intact
```

Rules:
- a hazard banner must always name phenomenon, area/station, time window and data basis — never just a red bar;
- color is never the sole channel for warnings or observed/forecast state.
