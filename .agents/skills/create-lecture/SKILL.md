---
name: create-lecture
description: Prepare, revise or review a complete teaching lecture from a topic and audience, including conceptual structure, source research, prose, DOCX and version-bound review. Use for «делай лекцию», «подготовь лекцию», «текст лекции», lecture drafting and lecture review. Do not use an agent-system interview for an ordinary lecture request.
---

# Create a lecture

Own the lecture workflow. Preserve the user's goal, audience, source policy, output format and authorization. Keep one dialogue owner. Use a domain overlay only when the subject warrants it.

## Load by stage

| Need | Read |
|---|---|
| Work state, approvals and handoffs | [workflow](references/workflow.md) |
| Discovery, claims and provenance | [sources](references/sources.md) |
| Coherent writing and review | [writing and review](references/writing-and-review.md) |
| Word document production | [DOCX](references/docx.md) |
| Working records | [brief](assets/brief.template.json), [state](assets/state.template.json), [sources](assets/source-ledger.template.json), [approval receipt](assets/approval-receipt.template.json) |

For meteorology education also load `meteorology-lecture` and the meteorology profile. For other subjects retain this generic workflow and find only applicable domain checks. A vague «делай лекцию» asks for missing topic and audience; it does not start an interview about building agents. An explicit request to design an agent system belongs to `build-agent-system`.

## 1. Establish the brief

Extract known answers from the actual conversation and project. Ask at most 1–3 consequential missing questions together. Record language, audience, prerequisites, topic, purpose, duration, output, source constraints and human decision owner. Distinguish user choices from proposed defaults. Do not repeat an interview for a local revision.

## 2. Build the explanation before the table of contents

Use the named roles by their intellectual function, loading only the role being assigned:

| Role | Own question | Unique handoff |
|---|---|---|
| Командир / lecture-coordinator | What independent learner action gives this lecture its purpose? | C → B → A, concept and synthesis |
| Картографиня / lecture-concept-mapper | What entities, conditions and causal links make the explanation work? | concept-map.md |
| Нестор / lecture-researcher | What supports each claim, under which assumptions? | sources.json and research-note.md |
| Ерёма / lecture-audience-advocate | Whose interests, costs and application needs shape the material? | application-audit.md, contrast case and rubric |
| Серафим / lecture-author | How will the learner reconstruct and transfer the argument? | teaching-design.md, coherent text and DOCX |
| Фома / lecture-reviewer | Where does the strongest explanation fail under a valid change of conditions? | review.json with counterexample, repair and retest |

Read canonical prompts in agents/ relative to the discovered package root, not an assumed working directory. For meteorology the profile supplies a complete prompt per role, a distinct role-overlay and a ROLE_MAP. Names identify the function; every assignment must also name the actual human principal, teacher, student level and inputs. Серафим's author-teacher function is an explicit lecture-specific adaptation of the named archetype, documented in the profile.

Before outlining, obtain a bounded ontology/causal map, preliminary evidence and interests/application analysis. The coordinator works backwards from the desired learner capability (C) through necessary mechanisms and distinctions (B) to the minimum first learning move (A). Synthesize scientific, learning and professional perspectives: identify a conflict/common limit, create one stronger question, check it back through each perspective and identify a falsifying case. Use the interests perspective where incentives/resources create a material conflict.

## 3. Make the concept reviewable

Write the central question, main idea, observable learning goals, assumed prerequisites, causal structure, timed plan, examples and any deeper layer. The meteorology profile requires the user's approval of the central idea, goals and plan before the full lecture. Preliminary source checking is allowed before approval; full prose is not.

Record actual approval with its message or other evidence reference and the unchanged concept's SHA256. Never fabricate a human statement, infer approval from silence or treat a JSON field as authenticated consent. Concept edits invalidate the recorded version; ordinary prose repairs within the approved concept do not. Ask only about a material change requiring a new decision.

## 4. Research, teach through writing and review

Use the six functions above through real host capabilities. A role is selected for a needed output; a small edit may combine functions in one context and receive a focused check. Independent concept reconnaissance can run in parallel. Full authoring depends on the approved concept and sufficiently stable map, evidence and application brief. Do not write from changing inputs.

Серафим owns teaching-design.md: learning goal → mechanism → student action → response criterion → possible misconception → corrective explanation → time. The prose must implement these transitions. A correct glossary, decorative analogy or substitution exercise is insufficient when transfer is the goal. Ерёма separately checks interests, feasibility and a changed-condition task; Фома reconstructs the strongest claim and tests its limits. Keep necessary assumptions in the main mathematical layer, even when derivations move to the deeper layer.

Give a reviewer a separate context when the host supports it. Supply the brief, approved concept, sources, current text and criteria, without the author's self-evaluation. If separate execution is unavailable, record `self_review` and the limitation; never call it independent.

After concept approval complete ordinary research, writing, scientific checks, editing and repair autonomously. Preserve useful observations and distinguish evidence from interpretation. Escalate unavailable required evidence, conflicting user constraints or a material change to the approved concept.

## 5. Deliver the actual lecture

Write coherent prose, with explanatory transitions, physical meaning of formulas, defined symbols, examples, limits and transfer to a new situation. A plan or collection of bullets is not a full lecture. Follow the agreed format. For DOCX, use native headings and equations, then render and inspect every page.

Internal source ledgers, process state and reviews remain working records unless requested as outputs. Check the final file against the reviewed source and disclose any unverified criterion. The coordinator recommends readiness; the named human owns final acceptance.

## Continuation and limits

Read state and actual artifact versions before resuming. Preserve the current writer and avoid duplicate child tasks. Working stages include `pending_concept_approval`, `drafting`, `reviewing`, `needs_fix`, `blocked`, `ready_for_owner` and `accepted`. These are separate from profile readiness.

Default planning budget: at most three active child tasks and two targeted repair rounds. This is an organizational limit unless a host actually enforces it. Stop repeated failed repairs with a concrete defect and next step; do not reset the counter.

## Patterns

- Select this skill from a lecture intent, then add only relevant domain guidance.
- Preserve approved decisions and bind reviews to exact artifact versions.
- Ground significant claims, inspect actual outputs and retain missing-evidence status.
- Build a causal model before outlining; give each named role a distinct question and accountable output.
- Link each learning goal to a student action and a criterion that rewards justified limits as well as conclusions.
- Use independent review where supported and report actual execution provenance.
- Reduce scope to the required concept stage when approval is pending.

## Anti-patterns

- Routing lecture writing to a document-workstation UI task or a new agent-system interview.
- Inventing the missing topic, audience, sources, human approval or reviewer identity.
- Treating a correct plan, successful conversion or simulated learner as proof of a successful lecture.
- Running all roles in parallel despite input dependencies.
- Adding names while preserving identical worldviews, methods and outputs.
- Calling three parallel summaries a chord without conflict, synthesis and reverse checking.
- Accepting polished reference prose as a teaching explanation when causal transitions and transfer are absent.
- Carrying approval or review forward after a material input or artifact changed.
