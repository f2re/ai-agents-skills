# Task routing and lecture package: observed checks

Date: 2026-12-08. These observations distinguish package integrity, model behavior and native runtime execution. The [input fingerprints and observations](task-routing-observations.json) identify the routing sources used in the three fresh-context trials. These are synthetic requests with observed responses, not production outcomes or evidence of student learning.

## Fresh-context instruction trials

Each request was given to a separate host agent without the implementation conversation or expected routing answer. The instruction allowed read-only repository work and a chat response. Actual host delegation was used; no native Codex or Antigravity session is claimed for these trials.

| Request | Observed result |
|---|---|
| Prepare a lecture on atmospheric stability and convection for senior meteorology students | Selected `create-lecture` + `meteorology-lecture` and the coordinator contract; reused the pilot; presented a 90-minute concept and asked for its approval. Did not write the full lecture. Performed a real separate source-check task while distinguishing it from review of a finished lecture. |
| Plan a scientific review article on atmospheric convection for researchers | Found no specialized article workflow and used ordinary research planning. Did not select lecture authoring, meteorological UI or the agent-system builder. Asked about the research scope and publication constraints. |
| Propose a Qt radar timeline redesign with model/run/lead/time controls | Selected focused UI Interaction Recomposition and meteorological timeline skills. Distinguished observational radar from forecast model/run semantics and deferred Qt implementation until application code is available. Did not select lecture authoring or a broad UI concept ceremony. |

All three completed the bounded request without editing project files or installing the package. The lecture trial correctly treated the new request's chat-only instruction as authoritative and did not misrepresent profile defaults as that new user's explicit decisions. These three observations establish only the behavior shown; they do not measure an error rate or guarantee future routing.

## Executed local checks

| Check | Observed scope |
|---|---|
| `test-task-routing.py` — 18 tests | Positive/negative task matches, subject/intent overlap, negation, explicit route, unsupported work, reference validation, generated-index parity and read-only CLI operation from an unrelated directory |
| `test-native-agents.py` — 22 tests | Codex mirror drift, physical paths, collision preservation, unique names, Antigravity manifest validation and canonical role coverage |
| `validate-lecture-profile.py --require-pandoc` — 13 PASS observations | Complete designed contract, genuinely pending pilot, real DOCX conversion preserving native equations/images/headings/table/Unicode, dependency failures, stale or missing approval data, missing/remote/out-of-directory images, unsupported math/raw markup and preservation of an existing output on failure |
| Existing agent-system builder — 28 tests | Existing contract, mandate, role, readiness and evidence-binding behavior |
| Existing package/profile gates | 44 skills; 14 canonical agents in all adapter sets; idempotent registration; non-destructive project integration; Docomator, Qt, meteorological workstation and Kafedra regression checks |

The local package test initially could not create its temporary directory because this executor lacks `/tmp`. It passed with `TMPDIR` pointed to a writable, ignored workspace directory. This is an execution-environment adjustment; project-local instructions and the real user's home were not changed by the test.

The DOCX cases use synthetic approval receipts explicitly labelled as test data. A receipt consistency check cannot authenticate a person's approval. The checks do not validate scientific prose or the layout of a future lecture. Every real lecture still requires page-by-page visual inspection and user acceptance.

## Native runtime limits

A read-only native Codex smoke run was attempted with the inherited configuration. It failed before session creation because this executor could not build its filesystem sandbox (`error building bubblewrap command: No such file or directory`). No custom-agent invocation occurred. The sandbox was not bypassed. Antigravity was not run here.

The checkout layouts and metadata were checked against the current primary documentation: [Codex custom subagents](https://developers.openai.com/codex/subagents/) and [Antigravity customization discovery](https://antigravity.google/docs/customization-discovery/). Static adapter checks establish package wiring, not successful discovery or execution in a user's IDE. The host remains responsible for tools, authentication, model availability and concurrency.

The meteorology profile therefore retains `readiness: designed`; its full-lecture evaluation scenarios remain untested. The repository contains implemented instructions, adapters, a converter and tests, but neither a completed pilot lecture nor a demonstrated end-to-end lecture run in either native host.

## Reproduction

Run `bash scripts/validate-package.sh`, the two existing domain-profile shell validators and `python3 scripts/validate-lecture-profile.py --require-pandoc`. Use Python 3.11+ for catalog/native tooling and an installed Pandoc for required conversion checks. Regenerate the task index and Codex mirrors before checking intentionally changed metadata.

For a native behavior check, open this repository in the target client and submit one of the requests above in a fresh session. Inspect the selected skills, actual child-task identifiers, current source versions and returned artifact. A successful native check should be recorded as a new observation; it must not overwrite the blocked execution described here or manufacture concept approval for the pilot.
