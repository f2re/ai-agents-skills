# Source, working fact and authority transitions

Use the actual project's lifecycle, ACL and GRACE rules when present. This contract makes existing authority explicit; it does not add a universal approval stage. The orchestrator hands the affected transition to the designer, implementer and reviewer.

## Distinct objects

| Object | What it establishes | What it does not establish alone |
|---|---|---|
| Immutable source/version/locator | What a particular document contained | That the source is the currently effective plan |
| Extracted candidate | What was read, with confidence and extraction method | Authority to create an assignment |
| Working fact or plan item | A persisted interpretation under project rules | Every possible downstream obligation |
| Assignment | The permitted task, person, scope and lifecycle | A second independent copy in calendar/search |
| Obligation/effective commitment | An authorized effect under the project's source status and decision rules | A conclusion obtained merely from exact name matching |
| Projection | Calendar, search, report or Plan/Fact view of the authoritative object | An independent source of business state |

An exact name in a draft plan and in an effective plan may be equally easy to recognize. The authority and allowed effect must still be determined separately. Source statuses are project data; do not guess that every uploaded plan is effective.

## Transition record

For each consequential transition record:

- Source ID, status, version and locator, or the actual authorized manual source.
- Extracted assertion, raw value and evidence; keep recognition confidence separate.
- Target object/type and expected current version/state.
- Acting person/service/role and basis of permission under the existing policy.
- Trigger, allowed operation/effect, resulting state and new owner of responsibility.
- Idempotency/conflict handling, history and recovery/rollback where supported.
- Any unresolved semantic question, its decision owner and the independent work that can proceed.

If the source status and authority already permit deterministic materialization, carry it out automatically. Safe records and valid source persistence need not wait for an unrelated ambiguous assignment. Use review-by-exception only for the unresolved transition; do not ask for approval of every extracted row.

## Competing sources and exceptions

When versions disagree, preserve both original assertions, their dates/statuses and the working correction history. Resolve the effective source with the project's explicit precedence rule or responsible human. Do not use upload order, parser confidence or the newest filename as authority. An exception has a named decision owner and a terminal resolution or explicit unresolved state; repeatedly forwarding it is not completion.

## Initialization and authorized edits

Default precedence applies when initializing the form or proposing an untouched value: saved domain fact → explicit contextual choice → domain-derived value → safe personal default → static fallback. It does not freeze an existing value against a permitted edit.

An explicit authorized edit creates a draft. Validate business constraints, actor permission and the expected object version; on successful commit it becomes the new saved fact, with history and linked projections updated. On conflict/failure retain the draft and current saved value distinctly and offer the appropriate recovery. A learned default or background extraction must not overwrite the draft, committed correction or manual decision.

## Acceptance cases

1. The same exact name in draft and effective plans produces the permitted effect for each status, with evidence, not one indiscriminate obligation.
2. Authorized change of an existing deadline survives default initialization and becomes the new fact only after the actual domain commit.
3. A stale concurrent edit does not silently replace a newer fact; source/working history remains accessible.
4. An ambiguous assignee does not block safe independent rows or source persistence; the exception identifies who can resolve it.
5. Calendar/Plan-Fact edits call the authoritative operation; projections never acquire competing ownership.

Apply a different product's explicit import/commit policy only when that product/profile is selected. Kafedra automation does not override Docomator's explicit import boundary.
