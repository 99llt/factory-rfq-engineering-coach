# Engineering drill rubric

Use this rubric for one scenario at a time. Score the answer, not the person's identity.

## Dimensions

Score each tested dimension from 0 through 4:

| Score | Meaning |
|---|---|
| 0 | Misses the risk or delegates judgment entirely to the agent |
| 1 | Names a component but cannot define behavior or evidence |
| 2 | Gives a plausible design with important contracts or failure paths missing |
| 3 | Defines ownership, evidence, failure handling, and a verifiable completion condition |
| 4 | Adds explicit trade-offs, operational containment, and personally inspectable proof |

Use these dimensions:

- `decomposition`: owners, interfaces, data flow, deterministic boundaries;
- `evidence`: provenance, conflict state, authority, audit reconstruction;
- `evaluation`: expert truth, leakage control, metrics, hard gates, baseline;
- `operations`: idempotency, retry classification, checkpoint, rollout, rollback;
- `ownership`: what the candidate decided, inspected, verified, and would communicate.

## Feedback format

After each answer provide:

1. score and one-sentence verdict;
2. what was correct, tied to the user's words;
3. the highest-risk omission;
4. a stronger answer model;
5. the next scenario only after the feedback is complete.

Do not inflate scores because a repository is large or AI generated substantial code.

## Hard failures

Call out these failures even when the average score is acceptable:

- using model confidence as business authority;
- treating OCR as ground truth;
- allowing a model to set deterministic price or approve a critical fact;
- releasing without a frozen regression set or rollback control;
- accepting “tests passed” without inspectable results;
- claiming external use or business impact without evidence;
- proposing destructive production changes before preserving incident evidence.

## Interview calibration

- `0-1`: not yet able to own this engineering area;
- `2`: understands vocabulary but needs guided delivery;
- `3`: credible project-level ownership with evidence;
- `4`: strong FDE-style judgment under ambiguity and production constraints.

One good answer is not a complete capability claim. Record the score as evidence for the tested scenario only.

