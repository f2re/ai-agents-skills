# Meteorological Workstation Patterns and Anti-patterns

## Pattern: valid-time spine + derived lead

Keep valid time (`T`) as the primary navigable axis. Express model/run as compact selectable context and display `lead = valid_time - run` as derived metadata rather than forcing a fourth independent dropdown.

## Pattern: compact 44–64 px radar/forecast rail

Attach a slim horizontal rail to the bottom edge of the map/plot. Every slot carries an exact timestamp, `Факт | Прогноз/Nowcast` boundary, missing-frame gaps and local slot pending state.

## Pattern: previous valid frame retention

When stepping across times or switching models, keep the previous valid weather field/image visible with local pending feedback until replacement data is committed by latest-revision token.

## Pattern: human-first model provenance

Show readable model/center name, cycle and resolution first (`ECMWF 00Z · 0.1°`); place internal `identity`, `center`, `net_type` and telegram/file keys in secondary metadata or diagnostics.

## Pattern: extrema-preserving scientific LOD

When decimating long meteorological time series or dense Qwt curves for screen width, preserve local minima/maxima and step changes without mutating source arrays, and avoid built-in filters that shave extremes.

## Pattern: compact layer summary + contextual popover

Display active layers as a compact summary control (`Слои (3): Осадки · Ветер · Фронты`) opening a trigger-anchored popover for weights, opacity and secondary layers, preserving the full map canvas.

## Pattern: non-color-only hazard and fact/forecast cues

Pair color with explicit labels (`Факт` / `Прогноз` / `Nowcast`), line styles (solid vs dashed), divider rules and hazard badges specifying phenomenon, area, time window and source basis.

---

# Anti-patterns

## Model / Run / Lead / Time selector chain

Exposing `Model + Run + Lead + Valid Time + Apply` as independent dropdowns that collide mathematically and double click tax.

## Temporal gap compression

Collapsing missing radar or observation slots out of the timeline so 18:10 → 18:30 appears continuous, or silently inventing radar echoes by smooth frame interpolation.

## Blurred observed vs forecast boundary

Rendering measured station/radar data and numerical model forecast identically or switching across `now` without a visible divider and semantic badge.

## Stale valid-time overwrite

Letting an older async map/field/plot response overwrite a newer valid time or model cycle selected by rapid wheel/keyboard navigation.

## Map-clearing global spinner

Wiping out the weather map or showing a blocking overlay spinner on every valid-time step or single-layer load failure.

## Scientific precision loss in Qwt/plots

Truncating axes to exaggerate noise, dropping units, letting `FilterPoints` erase peak gusts/temperatures, or hiding ensemble spread semantics.

## Raw technical identity as primary UI

Labeling operator choices with raw numeric center/model/grid IDs or displaying mismatched grid comparisons as if coordinates were identical.

## Forced live jump-back

Automatically resetting the timeline to `latest/live` while a forecaster is actively inspecting archive history or an earlier storm sequence.
