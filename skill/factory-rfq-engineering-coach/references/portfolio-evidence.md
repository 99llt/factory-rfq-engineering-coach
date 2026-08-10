# Portfolio evidence

Use this reference to turn the project into an honest engineering case study.

## Case-study spine

Write in this order:

1. **Problem**: who receives the RFQ, what sources arrive, and what error or delay matters.
2. **Constraint**: uncertain drawings, missing fields, deterministic quoting, solo development, or enterprise integration.
3. **Personal decision**: what the candidate chose and why, using “I decided” only when supported.
4. **System slice**: one end-to-end path from source evidence to a visible outcome.
5. **Verification**: tests, eval reports, traces, demo steps, and manual samples personally inspected.
6. **Outcome**: measured technical or business result with date and source.
7. **Limitations**: unfinished manual acceptance, missing field data, no external factory use, or unproven ROI.

## Evidence ladder

Prefer evidence in this order:

1. external user behavior or customer-confirmed outcome;
2. reproducible demo on a real or safely anonymized RFQ;
3. versioned eval and regression report;
4. repository code, tests, commits, and architecture decisions;
5. design intent without implementation.

Do not promote a lower rung into a higher claim. A GitHub repository proves an artifact exists; it does not prove the author understands every line or that a factory adopted it.

## Ownership language

Separate three contributions:

- **I decided**: domain boundary, evidence contract, release gate, trade-off, or acceptance rule the candidate can defend.
- **I verified**: report, sample, trace, or behavior the candidate personally inspected.
- **Codex assisted**: code generation, refactoring, documentation, or test scaffolding performed by the agent.

This separation strengthens the story because it makes AI-native delivery auditable.

## Portfolio deliverables

- a three-minute demo with one message, one drawing, a conflict, and a clarification;
- a one-page architecture showing data ownership and AI boundaries;
- a candidate-fact example with reopenable source evidence;
- a baseline-versus-candidate eval report;
- a feature-flag rollback demonstration;
- a case study with verified results and explicit limitations.

## Claims gate

Before publishing, attach evidence to every number and ownership statement. Replace unsupported claims with an honest status, for example:

> Built and locally validated; external factory adoption and business ROI have not yet been demonstrated.

Never invent an accuracy improvement, time saving, customer quote, deployment, or personal coding contribution.

