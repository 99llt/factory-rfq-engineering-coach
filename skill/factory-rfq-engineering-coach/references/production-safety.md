# Production safety

Use this reference for retries, idempotency, checkpoints, rollout, and incidents.

## Failure classification

Retry only transient failures such as timeouts, rate limits, and temporary dependency errors. Use bounded exponential backoff with jitter and a retry budget.

Do not retry deterministic failures such as invalid schemas, unsupported file types, or a prompt that consistently violates the output contract. Route them to correction or human review.

A circuit breaker protects a failing dependency after repeated failures across requests. It is not another name for “retry three times.”

## Idempotency and checkpoints

- Key an extraction attempt by document identity, content hash, extractor version, and task scope.
- Enforce uniqueness when writing candidate facts so retries cannot duplicate them.
- Save page-level or region-level checkpoints for long drawing jobs.
- Resume from the last valid checkpoint and retain already verified evidence.
- Keep state transitions transactional with an outbox when downstream events must be published.

## Rollout controls

Prepare controls before release:

- a field- or extractor-specific feature flag;
- tenant or traffic-percentage targeting;
- a known-good previous extraction path;
- backward-compatible schema changes;
- dashboards and alerts for quality proxies, latency, errors, duplicates, cost, and manual overrides.

Disabling a feature is configuration-driven containment. Asking an agent to edit production code during the incident is not a rollback plan.

## First 30 minutes of an incident

1. Confirm impact, start time, affected versions, tenants, and fields.
2. Preserve logs, traces, example IDs, and metrics before changing state.
3. Contain the smallest faulty scope with the feature flag; keep unaffected extraction running.
4. Stop automatic downstream promotion when evidence integrity is uncertain.
5. Diagnose read-only first: compare deploy diff, traces, duplicate keys, queue retries, database constraints, and model latency.
6. Repair data through an idempotent, reviewed job; never run an improvised destructive query.
7. Reopen only after offline reproduction, regression gates, shadow evidence, and canary metrics pass.

## Recovery evidence

Require a timeline, root cause, affected-record count, containment proof, data-repair proof, regression test, and prevention owner. “Codex found and fixed it” is not incident evidence.

