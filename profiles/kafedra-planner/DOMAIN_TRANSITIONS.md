# Kafedra evidence, authority and state transitions

Apply this contract to affected intake/materialization, assignment, default/edit or projection transitions. In an established project, use its actual entities, source statuses, rights and lifecycle. Do not introduce a new approval process or rename existing project states merely to match this document.

## Contents

- Objects and people
- Materialization contract
- Defaults and explicit editing
- Profile-specific commit policy
- Boundary cases and handoff

## Objects and people

Distinguish:

- immutable source and source revision/locator;
- extracted statement, parsing confidence and evidence;
- corrected working record and correction history;
- assignment/obligation and its authority basis;
- authoritative domain object and read projections (calendar/search/report);
- operator, source author, plan/process owner, assignee and decision owner.

One person may occupy several roles. Exact extraction establishes what the source states; organizational force depends on the source's status and the project's authority rules. Unique exact domain identity matching can establish an assignee without implying that every source can create the same active obligation.

## Materialization contract

For a transition that creates or changes a working object, record only applicable fields:

| Field | Question |
|---|---|
| Source/evidence | Which source revision, status and locator support the statement? What is known, corrected or unresolved? |
| Target | Which kind and identity of domain object is created/updated? Is this a working record, assignment or another defined state? |
| Authority basis | Which existing project rule, source status or authorized instruction permits this effect? |
| Actor | Who or which authorized service may perform the transition? |
| Preconditions | Which identity, permissions, input version and domain conditions must hold? |
| Effect | What confirmed state changes? Which projections follow the authoritative object? |
| Recovery | Where is the change recorded; how are duplicate retries prevented; what correction/undo/archive path applies? |

A reliable parser and an authority check answer different questions. A draft plan and an effective approved plan can contain the same exact assignee but authorize different target states. Use the project's actual rule; do not universally forbid materializing drafts into permitted working objects.

If the effect is already authorized, deterministic and safe under that rule, perform it automatically without a mandatory confirmation page. Do not ask the user to approve every extracted value. Unknown authority for one transition does not invalidate the saved source or block independent safe rows. Route only the unresolved semantic/authority question to its actual decision owner.

Manual corrections do not mutate the immutable source or erase the extracted evidence. A projection may initiate an authorized edit through the canonical domain operation; it must not become a second independent source of truth.

## Defaults and explicit editing

The precedence in kafedra-adaptive-controls resolves the **initial value/default**, not every later user action.

| Stage | Rule |
|---|---|
| Open an existing object | Start with the saved value; a learned preference never replaces it. |
| Create a new object / resolve an unset default | Respect explicit current choice, authoritative context and allowed personal defaults in the defined order. |
| Authorized explicit edit | Put the intended change in a working draft, validate domain constraints, permissions and source/object revision, then commit. |
| Successful commit | The confirmed new value becomes the saved fact; projections update from it. |
| Failed/stale commit | Preserve the user's draft, show the conflict/recovery path and keep confirmed data distinct. |
| Preference-store failure | Do not block the domain action; use the safe fallback. |

Saved value > current choice in an initialization list never cancels an authorized explicit edit. A programmatically rendered or unchanged submitted default does not become learned preference. Frequency never changes ACL, approvals or destructive-action meaning.

## Profile-specific commit policy

Kafedra permits already-authorized safe automatic materialization and review by exception. Docomator's explicit import commit is a different domain boundary and remains mandatory when that profile is selected. An explicit commit action is compatible with omitting an extra confirmation screen.

The default document-workspace-designer route is Kafedra. If it is explicitly reused for another product, pass active_profile and its commit policy; never infer interchangeability merely from the word “document”. Use local GRACE only where the project actually adopts it.

## Boundary cases and handoff

These are proposed verification fixtures, not claims about an existing product's runtime.

| Scenario | Required distinction |
|---|---|
| Draft and effective plan contain the same exact assignee | Same extraction confidence/identity can coexist with different authorized effects. Materialize the permitted target type only. |
| A source row has an unambiguous employee and an established rule authorizes direct task creation | Create directly with evidence and idempotency; no new per-row approval gate. |
| A user authorized to edit changes a saved due date | Initial saved value does not defeat the explicit draft; validate and commit the new value. |
| An unresolved row occurs among successful rows | Preserve successes/source/history; send only the unresolved question to its owner. |
| Calendar changes a due date | Route through the authoritative object operation; do not independently edit a duplicated projection field. |
| Docomator analysis/preview is complete | Main-data mutation still requires its explicit import commit. |

Handoff: human mandate/decision owner, affected objects and versions, source status/evidence, authorized transition and effect, UI feedback/pending/result/error/cancel/recovery, keyboard/mobile path and acceptance evidence. Compare disagreements by object, revision and authority basis before treating them as design preferences.
