---
name: meteorology-lecture
description: Apply scientific and teaching checks to conceptual lectures for meteorological education, including atmospheric mechanisms, observations, models, equations, sounding analysis and professional interpretation. Use with create-lecture when the lecture subject is meteorology or atmospheric science; do not route weather software UI or general forecasting tasks here.
---

# Meteorology lecture

This is a domain overlay. `create-lecture` owns the workflow. Load [scientific checks](references/scientific-review.md) and the repository's [meteorology profile](../../../profiles/meteorology-lectures/README.md) when that profile applies.

## Defaults confirmed for this profile

- User is concept approver and final decision owner in both personal and department modes.
- Main deliverable is a coherent full lecture in DOCX; internal ledgers and reviews are working records.
- Baseline duration is 90 minutes. More time is allowed when stated in the concept.
- Teach core physical mechanisms and a systems view, for understanding, transfer and professional application.
- Organize general to specific; phenomenon to explanation can structure individual sections.
- Keep necessary mathematics in the main explanation and fuller derivations in an identified deeper layer.
- Search sources autonomously and act as a critical expert partner.
- Before full drafting obtain approval of the central idea, goals and plan. Then research, write, review and repair autonomously within that decision.

A new explicit user instruction can override a default. Reconcile it with existing concept approval; do not silently change an approved purpose or audience. Topic and audience must be established for each lecture.

## Named roles and subject layers

Use the profile's [ROLE_MAP](../../../profiles/meteorology-lectures/ROLE_MAP.md) to select the necessary function and complete prompt. Each of Командир, Картографиня, Нестор, Серафим, Фома and Ерёма has a distinct subject overlay. Load that role's complete prompt once; do not append the same generic paragraph to every role.

Read [METHOD](../../../profiles/meteorology-lectures/METHOD.md) when planning a new lecture or repairing a shallow explanation. The method restores ontology, C → B → A, a genuine chord of perspectives, named intellectual ownership and learning actions. A single local edit does not require restarting the entire team.

## Explain physical mechanisms

Build an explanatory chain: phenomenon → system and scale → relevant variables → physical mechanism → useful mathematical expression → observable consequence → limits. State prerequisites and refresh them when needed. Distinguish what follows from an ideal model from what observations establish.

Preserve units, coordinates and sign conventions. Connect equations to physical meaning and professional interpretation. A calculation should answer a meaningful question; changed conditions should test transfer. Limitations belong beside the conclusion they limit.

Record provenance for observations and model products. Label synthetic teaching cases; an invented profile is not a radiosonde observation. Distinguish a diagnostic, forecast and conditional physical statement.

## Synthesize and review with distinct lenses

Scientific: consistency of mechanisms, assumptions, equations and evidence.
Learner: prerequisites, coherent argument, cognitive load, misconceptions and transfer.
Practitioner: what can be inferred, what cannot, and what additional observation or analysis is needed.

The coordinator joins scientific, learner and practitioner lenses into one stronger question; an interests lens exposes a conflict in incentives, time or whose costs are omitted. Record the actual tension, selected resolution, reverse check from each lens and a possible falsifier. Three adjacent summaries are not a synthesis.

Resolve disagreement through evidence and the approved learning goals, not a vote. Use separate reviewer context when available; otherwise disclose self-review. The checklist is a planning aid, not a scientific source.

The pilot concept in the profile is explicitly pending approval. Its existence does not authorize a full lecture.

## Patterns

- Select this overlay only for an educational task in meteorology or atmospheric science.
- Specify the relevant object and scale before using a stability or diagnostic term.
- Pair an idealized mechanism with its assumptions and an application limit.
- Trace claims to read sources and mark abstract-only or unavailable material honestly.
- Keep core exposition complete while offering a deeper mathematical layer.
- Require causal maps, learning-action criteria and a changed-condition professional case from their respective owners.

## Anti-patterns

- Equating a forecast index with a sufficient cause of an observed event.
- Hiding prerequisite physical assumptions in an optional appendix.
- Giving real-looking observations without provenance.
- Writing the pilot lecture before the user approves its concept.
- Claiming a reviewer persona, a valid JSON contract or a converted DOCX proves scientific quality.
- Letting a correct list of stability terms replace an explanation of what happens to a specified displaced object and why.
