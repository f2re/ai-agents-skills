# Workflow, state and handoffs

Use a lecture workspace in the target project, for example `lectures/<slug>/`; preserve local conventions.

| File | Purpose |
|---|---|
| brief.json | User choices, defaults, scope, decision owner |
| CONCEPT.md | Concrete concept, goals and plan for approval |
| concept-approval.json | Actual approval reference and concept SHA256 |
| sources.json | Source access and claim support |
| lecture.md | Editable full prose after approval |
| lecture.docx | Requested Word deliverable |
| review.json | Findings, criteria and exact artifact hashes |
| state.json | Stage, versions, actual tasks, next step |

Do not commit raw private conversations, credentials, copyrighted source copies or personal teaching records into a public reusable repository.

## State machine

`briefing → concept → pending_concept_approval → researching → drafting → reviewing → ready_for_owner → accepted`.

A source or tool dependency can produce `blocked`. A concrete review defect produces `needs_fix → drafting → reviewing`. Cancellation is explicit. For a revision start from the existing approved concept and current artifacts; do not force the first-run sequence.

Concept approval is an observed human decision. Record the decision owner, actual evidence reference, time when known, and SHA256 of the exact approved concept. If the concept changes, obtain the relevant new decision. A receipt is a local provenance record, not identity verification. Reviewer acceptance is a recommendation, not human acceptance.

## Handoff contract

A delegated task contains: task_id; role; requirement IDs; input paths and SHA256 values; scope; permitted tools and writes; outputs; decision owner; real approval reference when required; expected status; unresolved questions. Fill every field from actual inputs rather than copying example placeholders.

The receiver verifies that the referenced versions exist and meet dependencies. It reports `submitted` or `blocked`, artifact paths/hashes, evidence, tests actually performed and open questions. It does not approve its own output.

A review records the hashes of the reviewed text and DOCX, execution mode, criteria with `pass/fail/unverified`, and findings with ID, location, scenario, expected behavior, defect, consequence and a check for closure. Zero findings is valid. Retain failed attempts and recheck a changed artifact; never rewrite history as an initial success.

## Execution boundaries

Only a real host API can start another agent. Report actual runtime/model provenance; absent evidence write `unverified`. Sequential role simulation is not independent review. Use one writer per shared file and separate outputs for parallel workers. The coordinator integrates. Do not publish, message others or incur purchases merely to test this workflow.

Default budget is three concurrent children and two repair rounds. Record whether the host enforces it. After interruption reconcile stored state with actual tasks/files before spawning or overwriting anything.
