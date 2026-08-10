# Learning map

Use this map to select the next module. File order is not course order.

## Capability model

| Module ID | Capability | Failure it prevents | Observable proof |
|---|---|---|---|
| `decomposition` | Split the RFQ flow into owned modules and data contracts | Agent spaghetti and hidden authority | A data-flow diagram with owners, inputs, outputs, and failure paths |
| `evidence` | Model candidate facts, provenance, conflicts, and confirmation | Untraceable or silently selected facts | A candidate-fact record and append-only conflict history |
| `evaluation` | Build gold sets, metrics, regression gates, and rollout evidence | “The new model looks better” releases | A versioned eval report with baseline comparison and hard gates |
| `operations` | Design idempotency, retries, checkpoints, flags, and incidents | Duplicate writes and full-system rollback | A tested kill switch and incident runbook |
| `ownership` | Explain personal decisions and verified outcomes | Portfolio claims that collapse under interview | An evidence-linked case study using “I decided / I verified” |

## Routing rules

1. Start with the artifact the user already has: a scenario, architecture, repository, eval report, incident, or portfolio draft.
2. Identify the failure with the largest business consequence that the artifact cannot yet prevent.
3. Select the corresponding module. When two modules tie, take the prerequisite first:
   `decomposition` → `evidence` → `evaluation` → `operations` → `ownership`.
4. Do not reteach a module supported by current evidence. Briefly acknowledge it and move to the unresolved risk.
5. After a drill, update only the capability actually tested.

## Learning unit

For each unit:

1. State the engineering principle in plain language.
2. Apply it to one manufacturing RFQ example.
3. Name the artifact that proves the principle exists in a real system.
4. If the user wants an interview, ask one scenario and score the answer after they respond.
5. Record the checkpoint only when steps 2 and 3 are complete.

## Suggested first pass

With no prior evidence, use this path:

1. Draw the message-and-drawing data flow.
2. Define the candidate-fact contract and conflict lifecycle.
3. Build a frozen expert-labeled eval set.
4. Design rollout, monitoring, and kill switches.
5. Turn the verified decisions into a portfolio narrative.

