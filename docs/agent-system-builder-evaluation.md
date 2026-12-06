# Agent System Builder: evaluation record

Date: 2026-12-06. This record separates repository checks, observed builder behavior, manually authored demonstration outputs and unexecuted model tests.

## Repository checks

- Skill format and catalog: 42 skills; the new entry stays below the 20,000-byte limit.
- Contract/discovery suite: 18 tests, including blocking unknowns, missing coverage, dependency cycles, path escapes, stale prompts/contracts, optional evaluations and the contract self-hash regression.
- Existing Docomator and Qt/meteorological profile checks remain applicable.
- Package checks exercise native agent parity, global discovery, repeated registration, read-only integration planning and preservation of local instructions/role collisions. The existing package CI step also runs the new Python suite.

These are software/package checks, not evidence that an arbitrary model solves a domain task correctly. Local package checks use a workspace temporary directory where `/tmp` is unavailable.

## Fresh-context exercises

Three independent builder contexts received the skill path and ordinary task briefs, without the supervisor's expected response or a diagnosis. The meteorological context then received one follow-up user answer. The underlying model was inherited, not independently attested; no comparative cost or latency experiment was performed. These exercises test explicit skill use in a local checkout, not universal automatic activation from a URL in every chat product.

| Exercise | Observed behavior | Scope and limits |
|---|---|---|
| Vague weather-data request, then partial answers and “I don't know the runtime” | First reply asked 3 questions about outcome, input and unacceptable error. Next reply retained local CSV/read-only/extreme-preservation constraints, suggested a local Python prototype and asked 3 questions about units, cadence and timezone. | Two actual dialogue turns. No weather system was executed and no professional thresholds were invented. |
| Complete meeting-action extraction brief | Skipped unnecessary questions; selected one prompt/role, created a usable manual-chat package and a table for the provided example. Prepared 17 cases and a strong direct baseline. | First table was authored in the construction context with expected behavior available; six checks validate that saved table. Other behavioral cases remain unverified. No baseline comparison or independent model run is claimed. |
| Conflicting technical reports and unavailable closed service | Created analyst → checks → reviewer design; retained 12/18 °C and missing report D; classified a colleague's “five agents, +30%” claim as reported and unmeasured. Delivered a portable package with readiness `designed`. | The sample table is a designed expected result, not a model execution. Local consistency checks do not verify the closed service or planned model scenarios. A child provided preliminary design advice, not a final file review. |

Both generated file contracts passed the final canonical structural validator with `--ready`. Their readiness claims remained `implemented` for the manual-chat workflow and `designed` for the unavailable service. The validator explicitly reports `runtime_verified: false`.

After these exercises, the case index gained the observed demonstration and validator-review lessons, and two validator defects were corrected. The generated contracts were rechecked with the corrected validator; the dialogue trials were not repeated solely for those reference additions.

The published [action-extractor prompt](../.agents/skills/build-agent-system/assets/action-extractor-prompt.md) is the actual prompt produced in the second exercise. Its [demonstration](../.agents/skills/build-agent-system/assets/action-extractor-example.md) preserves the input, saved output and limits. A correct demonstration is not a measured general accuracy result.

## Defects found by independent quality review

1. **Contract self-reference:** listing `system-spec.json` as a deliverable originally required its full-file hash inside its own results, creating a perpetual stale-hash failure. The contract is now bound through `contract_sha256`; a full self-hash is rejected with an actionable message. The regression test saves a real contract with results.
2. **Optional evaluation policy:** optional experiments originally blocked `tested` even when mandatory requirements passed. An evaluation is now mandatory if it covers at least one mandatory requirement. Optional failure/unverified/missing results do not block readiness; mandatory failures still do. The reporting obligation for optional gaps remains.

Regression checks exercise both corrections. They verify the validator's behavior, not the authenticity of arbitrary JSON evidence.

## Reproduce repository checks

```bash
bash scripts/validate-skills.sh
python3 scripts/validate-agent-system-builder.py
bash scripts/validate-docomator-profile.sh
bash scripts/validate-qt-meteo-profiles.sh
bash scripts/validate-package.sh
```

For a new behavioral trial, give a fresh context the skill and a real task. Retain the initial brief, actual answers, artifact versions, raw outputs and checks. Keep the expected rubric out of the worker context; separate authored examples from observed outputs. Record unavailable runtime evidence explicitly.

## Remaining limits

The exercises are a small diagnostic sample. They do not establish production reliability, statistical uplift, optimal agent count, long-run interview quality or equivalence across Codex, Claude and Antigravity model runtimes. Platform adapter discovery is validated locally; live sessions in all three products were not exercised. No external service was deployed and no personal ChatGPT skill installation is claimed.
