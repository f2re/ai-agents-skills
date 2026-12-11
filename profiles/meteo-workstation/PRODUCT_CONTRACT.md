# Meteorological product identity and comparability

Use this contract when a view changes meteorological identity, combines layers or compares products. The designer passes the filled contract to the implementer and the actual domain reviewer. Reuse the project's metadata and names; mark missing information `unknown` rather than inventing it.

## Product identity

| Part | Required meaning when applicable |
|---|---|
| Quantity | Physical parameter, definition, units, sign/convention and missing-value meaning |
| Origin | Source, model or instrument, product type (`observation`, `analysis`, `nowcast`, `forecast`), model cycle/run and relevant data/method version |
| Time | Valid instant or interval with explicit timezone; start/end of temporal support; statistical operator (`instantaneous`, accumulation, mean, maximum, etc.); lead and sampling interval separately |
| Vertical support | Level or layer, coordinate type (pressure, height, model level, etc.), units and reference (surface/sea level/etc.); bounds when a layer is represented |
| Spatial support | Point, grid cell, area or trajectory; grid/CRS/coordinates, resolution, footprint/averaging and geographic coverage |
| Processing | Calibration, interpolation, regridding, aggregation or derivation, including source versions, method, parameters, assumptions and applicable limits |
| Quality | Quality flags/masks, missing areas/times, completeness, freshness/latency and the uncertainty meaning, when supplied |

An absent dimension can be `not_applicable` with a reason. Unknown metadata is not evidence that two products agree. Sampling every hour does not establish that a quantity is an hourly accumulation. A matching end time does not establish matching temporal support.

## Comparison decision

Evaluate the requested operation first: overlay for orientation, paired inspection, direct difference, aggregation and skill evaluation need different conditions. Compare the relevant parts of identity and record one result:

| Verdict | Meaning | Permitted next action |
|---|---|---|
| `compatible` | Evidence establishes the conditions required by the named operation | Perform that operation; retain identities, units and quality masks |
| `transformation_required` | An identified and justified transformation can align the necessary support | Specify method, source inputs, assumptions, limits and reviewer; validate the transformed result before treating it as compatible |
| `incompatible` | A known mismatch prevents the requested operation with available information/methods | Keep products separate or change the question; explain the mismatch |
| `unknown` | Relevant identity or transformation evidence is missing | Name the missing field/criterion; allow independently valid inspection with explicit labels |

Return: operation, exact input versions, relevant matches/mismatches, verdict, basis, transformation if any, residual uncertainty, domain verification status and recipient. A visual resampling step does not itself justify a physical conversion. Do not silently promote `transformation_required` to `compatible` before the transformation and validation have happened.

### Distinguishing cases

- **1 h versus 3 h accumulated precipitation, same mm/grid/18Z:** direct subtraction is not established. If the three matching hourly increments and reset/quality semantics are available, aggregate to the same support and validate; do not divide a 3 h total by three to invent the actual last hour.
- **Pressure level versus height above surface:** matching labels or numeric level values do not establish vertical correspondence. A transformation requires actual coordinate/atmospheric information and a defensible method; otherwise keep the mismatch or unknown explicit.
- **Different grids:** establish coordinate alignment, sampling/area meaning, mask handling and method limits before a quantitative difference. A shared viewport is insufficient.

## Requested and rendered identity

Pass separate fields through selection, fetch, cache and render:

- `requested_identity` and `request_revision`: the latest committed request.
- `rendered_identity` and `rendered_revision`: the actual data on screen.
- `preview_identity`: an uncommitted hover/scrub target when used.
- Availability (`available`, `missing`, `unknown`), request state (`idle`, `pending`, `failed`, `cancelled`), freshness, quality/completeness and origin/type as independent axes.

A selected nowcast can be pending while an older observation remains rendered and stale relative to the selection. This is a valid combination, not a contradictory single status. The selection label describes intent; the map legend/probe describes rendered data. Show both when they differ, including the old term. Preserve useful old content, but never relabel it as the requested field.

Commit a response only if its full identity/revision remains applicable to the current request and project view. Cancellation or a late response cannot change the current selection. Data freshness and mismatch with requested identity are separate: a current-cycle field may still be the wrong term for the requested view.

## Resolve the real domain reviewer

1. Read project authority and identify the changed physical criteria.
2. Resolve a project role, tool or named human with that scope. Record actual identifier, availability, remit and evidence source. `meteorologist-validator` is only an example local name, not a canonical agent shipped by this catalog.
3. Give the reviewer exact product/implementation versions, operation, transformations and expected criteria. A tool validates only its documented scope; grid syntax alone does not establish physical comparability.
4. If no suitable reviewer/tool is available, mark each required physical criterion `unverified` with the missing capability. Continue independent layout, keyboard or state work. Do not claim overall scientific acceptance or invent a reviewer.
5. A conflict between the Design Direction Contract and physical meaning returns to the parent with the smallest proposed conceptual correction. Keep physical meaning explicit while the parent resolves the direction within its mandate.

Static file checks establish contract presence and wiring. They do not establish product truth, native-host loading or successful operational use.
