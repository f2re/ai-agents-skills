# Meteorological product, state and verification contract

Use this contract when a task changes displayed data identity, comparison, time/state interpretation or physical semantics. Pass the applicable part from designer to implementer and reviewer. A local cosmetic fix need not reconstruct unrelated meteorology.

## Contents

- Product identity
- Operation-specific comparability
- Orthogonal display states
- Resolve domain verification
- Worked boundary cases
- Handoff and acceptance

## Product identity

Record known metadata and its source/version; leave missing applicable fields unknown. An irrelevant field is not_applicable with a reason. Do not infer a run, interval, vertical reference or transformation from a familiar product name.

| Dimension | Required meaning when applicable |
|---|---|
| Quantity | Physical parameter/definition, unit and scalar/vector/component convention |
| Provenance | Observation, analysis, reanalysis, forecast or derived nowcast; provider, model, cycle/run, product ID/revision |
| Time | Timestamp and time-zone policy; what valid_time denotes; temporal support (instant or interval start/end); statistic (instantaneous, accumulation, mean, minimum, maximum, probability/event period) |
| Vertical support | Level or layer bounds, coordinate (pressure/height/model level etc.), units and reference (e.g. ground or sea level), any interpolation |
| Spatial support | Domain, grid/CRS, point/node/cell/area meaning, resolution, footprint and masks |
| Quality and uncertainty | Missing/invalid values, coverage, quality flags; whether uncertainty means spread, probability, interval or other stated quantity |
| Transformations | Source identities/revisions, unit conversion, regridding, interpolation, temporal aggregation, smoothing/LOD; parameters, assumptions and intended use |

Sampling interval is the spacing between available records. Temporal support is the time span represented by a value. Playback FPS is presentation speed. These are separate even when two numerical values happen to coincide.

Keep source measurements immutable. Display LOD is a projection; preserve scientific extrema and disclose approximation where relevant. An exported product retains units, time/support, provenance and the meaning of transformations.

## Operation-specific comparability

First name the operation and intended conclusion: side-by-side inspection, direct difference, aggregation, model verification or another explicit operation. Different sources/models can be compared intentionally; preserve their differences and require semantic compatibility for that operation.

Before asserting compatibility, check quantity, units, temporal statistic/support, vertical support/reference, spatial support/CRS and quality rules. Matching a valid timestamp and grid does not establish the rest.

Return one status with compared identities, reasons and affected operation:

- **compatible** — the operation's semantic preconditions are satisfied; relevant source/model differences remain disclosed.
- **transformation_required** — a scientifically justified transformation is specified, including inputs, parameters and validation, but the required transformed product is not yet available/verified.
- **incompatible** — a known substantive mismatch prevents the proposed operation under available inputs and rules.
- **unknown** — essential metadata or evidence is unavailable; name exactly what prevents the decision.

A transformation_required verdict is not permission to show an uncomputed difference. Produce and verify the transformed product, record its lineage, then re-evaluate. Do not silently resample, invent missing periods, multiply an accumulation by a duration ratio, or interpret pressure as geometric height without the required model/inputs. Properly labelled juxtaposition may be useful even when direct subtraction is not justified.

## Orthogonal display states

Carry these axes separately; they are not one mutually exclusive status enumeration:

| Axis | Example |
|---|---|
| Requested identity | Target product/source/run/time/level and selection revision |
| Rendered identity | Exact product actually visible, its revision and transformations |
| Availability | Available, missing, not-yet-received, partial |
| Request lifecycle | Idle, pending, failed, cancelled, completed; request token/revision |
| Freshness/quality | Age, stale/delayed, valid/flagged; basis of judgment |
| Provenance class | Observed, forecast/nowcast, derived; source boundary |
| Interaction | Hover/preview versus committed selection; playback state |

A selected forecast slot can be pending while an older observed frame remains rendered. Preserve the previous valid content, but keep its own identity visible and mark the requested target as pending. Never retitle old data as the new target. Apply a response only if its revision is still relevant; partial-layer failures do not clear healthy layers.

## Resolve domain verification

meteorologist-validator is an example hook, not a guaranteed installed agent.

1. Read the project's actual scientific-validation policy and identify the available reviewer, tool or responsible human for the affected criteria. Use GRACE only if the project adopts it.
2. Record the resolved identity, scope, available capability and independence requirement. A role file/name alone is not execution evidence. Preserve existing human authorization; do not invent an extra approval gate.
3. Supply product/implementation revisions, changed semantics, sources, operation-specific comparisons, calculations or reference cases, and acceptance criteria.
4. Record each criterion as pass, fail or unverified, with reviewer/tool, inspected version, evidence and limitations.
5. If no suitable checker is available, keep the affected mandatory criterion unverified and return the precise unresolved question. Complete independent permitted work; do not claim final physical acceptance or manufacture a specialist.
6. Self-check may find defects but is labelled self_review when independent review is required. After relevant changes, recheck affected criteria against the new version.

## Worked boundary cases

These are reasoning fixtures, not measured runtime outcomes.

| Inputs and proposed operation | Required result |
|---|---|
| Rain amounts in mm, same grid, timestamp 18Z; supports 17–18Z and 15–18Z; proposed like-for-like model difference | incompatible for that same-period comparison under the given inputs. The differing accumulation windows must be preserved. Labelled side-by-side inspection can remain possible. |
| Same metadata, but the second accumulation window is absent | unknown, naming temporal support as missing; do not assume a one-hour window. |
| Three verified consecutive hourly accumulations and an explicit matching mask/aggregation rule are available for comparison with a three-hour amount | transformation_required until the aggregated product is computed and checked; record lineage and then re-evaluate. |
| Air temperature at 850 hPa and at 1500 m above ground; direct difference without conversion assumptions/data | incompatible for a same-level comparison; matching parameter/unit is insufficient. |
| Same quantity/support, values in K and degrees Celsius, documented conversion required | transformation_required until conversion is applied and checked; unit labels alone do not change stored values. |
| Target 18:30 pending; 18:20 frame remains visible | Rendered label remains 18:20, target 18:30 is pending; an older response cannot overwrite a later selection. |
| All UI checks pass but required physical review has no available executor | Physical criterion unverified; no unconditional domain PASS. |

## Handoff and acceptance

Pass: operator question; product identities and revisions; intended comparison/conclusion; compatibility verdict and reasons; permitted transformations; state/commit transitions; keyboard/recovery path; verification owner and evidence.

Acceptance requires that another specialist can identify what is displayed, what is requested, whether a proposed comparison is justified, and which physical claims were actually checked. Numeric layout/performance targets remain design defaults until measured in the relevant runtime.
