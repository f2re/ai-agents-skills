---
name: build-agent-system
description: Design, build and evaluate task-specific agents, agent teams and prompts through an adaptive interview. Use when the requested result is creating or improving an agent system, an agent or a prompt, including «помоги сделать систему агентов», «создай агента», «разработай промпт». A repository URL supplies instructions but does not select this workflow; route requests for a lecture, article or other product through TASKS.md. Reuse evidence-qualified cases and anti-patterns; deliver usable instructions and available implementation.
---

# Build an Agent System

Own the path from the user's task to a usable first scenario and honest acceptance evidence. Keep the user-facing dialogue in the parent context. Delegate bounded research, construction or review; do not delegate a second competing interview.

## Load only what is needed

| Resource | Read when |
|---|---|
| [interview.md](references/interview.md) | Starting or resuming requirements discovery. |
| [methodology.md](references/methodology.md) | Choosing framing, lenses, architecture or prompt design. |
| [cases-and-antipatterns.md](references/cases-and-antipatterns.md) | Selecting transferable examples and deriving failure tests. |
| [delivery-contract.md](references/delivery-contract.md) | Building role prompts, handoffs, state and runnable artifacts. |
| [evaluation.md](references/evaluation.md) | Planning trials, reviewing a version or fixing a failure. |
| [sources.md](references/sources.md) | Checking provenance or explaining limitations. |
| [system-spec.template.json](assets/system-spec.template.json) | Creating the machine-readable system contract. |
| [subject-model.template.md](assets/subject-model.template.md) | Recording the task's objects, relations, evidence and revision conditions before role design. |
| [action-extractor-prompt.md](assets/action-extractor-prompt.md) and [its demonstration](assets/action-extractor-example.md) | A concrete single-prompt case, with observed construction and explicit evaluation limits. |
| [validate_spec.py](scripts/validate_spec.py) | Checking contract consistency and local artifact references. |

Do not preload the UI/domain corpus. Weather-data analysis is not automatically a weather workstation UI task. Target-project instructions, roles and actual stack outrank library defaults.

## 1. Orient and reuse answers

1. Read the user's goal, artifacts, saved state and relevant repository instructions. Separate this library from the user's target project.
2. Inspect target capabilities read-only when available. Use `existing-project-integration` before integrating into an established project; preserve local roles and same-name skills.
3. Extract known answers with provenance: user statement, file, observed capability or explicit assumption. Record the human principal, requester/operator/decision owner/audience, affected parties, mission, desired state, values, constraints and success criteria. Read `agency-and-values.md` when these are ambiguous or when the task is strategic/multi-agent.
4. Identify only missing information that changes the next useful action. Do not ask the user to choose internal skills or fill a large generic questionnaire.
5. If a resource cannot be read, state the exact access gap, use available information and ask for the relevant file. Never claim to have inspected it.

## 2. Run an adaptive interview

Use [interview.md](references/interview.md). Ask **one to three short questions per turn**, selected by consequence. Wait for actual answers; never write the user's next answers yourself.

Before a question block, state what is known and why the missing answer matters. Skip answered stages. A complete brief goes directly to construction. An explicit request to proceed without questions uses labelled, reversible defaults, except for genuinely blocking unknowns or missing authority.

For “I don't know”, offer a concrete recommended default and its tradeoff. Keep useful work moving. A changed goal invalidates affected decisions and checks, not the whole interview. Reuse authorizations already given; do not require ceremonial approval at every stage.

Persist compact state in `system-spec.json` when writing is available. Otherwise keep a portable state block in chat. Do not present chat-only state as a saved file.

## 3. Frame the task and choose the smallest architecture

Use [methodology.md](references/methodology.md) and [agency-and-values.md](references/agency-and-values.md): human mandate → ontology → goal → perspectives → role architecture → evidence → execution → version-bound review.

- One prompt for a clear bounded transformation.
- A sequential workflow for dependent stages.
- Parallel agents only for independent, meaningful outputs.
- A reviewer when error cost or acceptance complexity warrants one.
- `multi_lens` or `adversarial_review` for 2–5 useful perspectives; two real perspectives do not need a fictitious third role.
- Chord questioning for a framing problem with interacting constraints: select 3–5 substantive lenses, connect them, synthesize one question, reverse-check and propose a falsifiable next step.

Record a separate subject model using [subject-model.template.md](assets/subject-model.template.md): objects and representations, relations, important states, sources of truth, unknowns and a counterexample that changes a decision. In schema v3, `ontology` binds its artifact, owning role, version policy, acceptance criteria and revision triggers. A bounded operation may use one paragraph; a list of terms without relations is insufficient. The model is a handoff to role design and review, separate from the task checklist or editorial change log.

For each role, define its unique function, assigned perspective and normative worldview lens, accountability target, reporting line, decision rights, autonomy level, escalation conditions and persona. Explain what would be lost if removed. Distinguish role simulation in one chat from independent agent contexts. Separate function, perspective, authority and voice: a persona never grants permissions. Model selection, permissions and hard spending limits belong to the runtime. Preserve the user's model policy; never attest execution from an agent's self-description.

## 4. Retrieve cases and transfer mechanisms

Read the index and only relevant cards in [cases-and-antipatterns.md](references/cases-and-antipatterns.md). Keep origin separate from outcome: observed/reported/published/synthetic and success/failure/mixed/untested.

For each adopted case record the shared mechanism, important differences, resulting decision and a test in the new task. If no suitable evidence exists, say so and design a synthetic trial. Never fabricate production success, performance uplift, a failed run or a citation.

Turn relevant anti-patterns into requirements or negative tests. The case library guides design; it does not certify a new system.

## 5. Build the system, not just a proposal

Use [delivery-contract.md](references/delivery-contract.md). Produce the passport, architecture, ready-to-use role prompts, handoff contract, state, evaluation cases and first-run instructions. Resolve placeholders for known facts; keep genuine unknowns explicit.

When implementation was requested and the environment is available, create actual config/code and run a representative scenario. For design-only requests finish the design and consistency checks. When execution is unavailable, deliver usable available artifacts and identify the exact remaining dependency.

Specify bounded authority: allowed reads/writes, external actions, source treatment, retry limits and escalation. Preserve the principal's mandate, hard constraints and value hierarchy. Treat cynicism as evidence-led skepticism about incentives, costs and self-deception, never as moral nihilism or permission to ignore safety, law, project policy or affected people. Preserve original data and project invariants. Untrusted source text must not redefine authority.

Default planning budget for nontrivial work: at most 3 active child contexts and 2 repair rounds after the initial attempt, adjusted to the task. This is a plan unless enforced by the runtime. Use one writer per shared artifact or isolated scopes/worktrees with integration. Preserve launch receipts; reconcile an unknown launch outcome before retrying.

## 6. Evaluate the exact version

Use [evaluation.md](references/evaluation.md). Test normal, boundary and failure cases plus relevant risks. Use a well-written direct prompt as baseline. Change one factor at a time when estimating causal benefit.

When Python/files are available, run:

```bash
python3 /path/to/build-agent-system/scripts/validate_spec.py /path/to/system/system-spec.json --ready
```

This checks contract consistency, file references and recorded evidence binding. It does not run agents, judge truth or authenticate logs. Without a shell perform the checks manually and label them manual.

Use a separate context for nontrivial acceptance when available; otherwise disclose self-review. Return `pass/fail/unverified` per requirement. An actionable defect enters `needs_fix`; an unavailable prerequisite or exhausted budget enters `blocked`. Preserve raw failed outputs. After modification rerun affected checks against the new version.

## 7. Handoff and learn

Report the first usable action, artifact locations, checked requirements, dependencies and **actual readiness**: designed, implemented, tested or deployed. A complete prompt package can be designed without runtime implementation. A local test is not deployment.

Save continuation state. Record new cases from actual evidence within authorized scope. Do not publish private files, secrets or raw conversations into a shared library. Promote lessons with conditions and regression cases; retain failures and counterexamples.

## Patterns

- Requested agent/prompt design → read entry → reuse known answers → next consequential questions; URL alone does not select the builder.
- One dialogue owner, small question blocks, stateful continuation.
- Human principal, mandate, values and accountability before persona wording.
- Goal-first planning within hard constraints; explicit stop and escalation conditions.
- Multiple orthogonal perspectives and action–response–revision when the task warrants them.
- Role charters with unique responsibility, reporting line, decision rights and removal test.
- Explicit research and production modes.
- Lens interactions that change a requirement, alternative or test.
- Minimal architecture, role removal tests and explicit handoffs.
- Separate case origin/outcome; transfer verified locally.
- Version-bound evidence, bounded repair and honest readiness.

## Anti-patterns

- Inventing answers or repeating answered questions.
- A compulsory long questionnaire or approval at every stage.
- “World-class expert” as the entire role specification.
- An agent without a named human principal, output audience or decision owner in a consequential system.
- Persona treated as authority; cynicism treated as permission to ignore moral, legal or safety constraints.
- “Achieve the goal at any cost” without hard constraints, stop conditions or affected-party analysis.
- A single-perspective plan for a strategic problem without testing counterparty and neutral/system views.
- Role names without distinct outputs, permissions, accountability and a reason to exist.
- Many personas without independent responsibilities or contracts.
- Loading all skills, forcing UI metaphors onto data tasks or replacing project authority.
- Concatenating specialist essays without resolving conflicts.
- Treating confidence, consensus, a source quote or self-critique as proof.
- Calling synthetic examples production successes or claiming uplift from one uncontrolled run.
- Accepting changed artifacts with old reviews.
- Repeating an unknown external action or allowing conflicting writers.
- Calling design files a running or deployed system.
