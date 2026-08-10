# Evaluation and release gates

Use this reference to test extraction changes and decide whether a version may ship.

## Ground truth

- Use expert-labeled source documents as truth. OCR output and model output are competing observations, not labels.
- Label raw value, normalized value, field scope, page/coordinates, and whether the correct behavior is abstention.
- Group drawings from the same customer, template, or part family before splitting. Keep groups out of multiple splits to prevent leakage.
- Maintain a frozen regression set that is never used for prompt or model tuning.

The exact train/development/test proportions matter less than group isolation and a truly untouched final set.

## Metrics

Report at field level and document level:

- precision and recall by field;
- exact or tolerance-aware normalized-value accuracy;
- evidence-localization accuracy;
- unit-normalization error rate;
- unsupported-value rate;
- abstention precision and recall;
- duplicate-write rate;
- critical-document pass rate: every quote-critical field is correct or explicitly withheld.

Do not hide a catastrophic material error inside a weighted average.

## Risk tiers

Define tiers with domain owners. Material, dimensions, heat treatment, tolerance, threads, and surface treatment can all become critical depending on the part and process. A critical field uses a hard gate, not compensation from easier fields.

When no production evidence exists, a defensible starter proposal is:

- no new critical regression on the frozen set;
- critical-field precision at least 98%;
- critical-field recall at least 90%;
- evidence localization at least 95%;
- every unsupported critical value blocks automatic quote readiness.

Mark these as proposed thresholds until a domain owner accepts or replaces them.

## Comparison report

For every release candidate, generate:

1. dataset version and grouping rule;
2. baseline and candidate extractor versions;
3. aggregate and per-field metrics;
4. newly fixed and newly broken documents;
5. critical failures with source evidence;
6. latency, cost, duplicate rate, and abstention changes;
7. release decision and approver.

## Release sequence

1. Pass offline gold-set gates.
2. Run in shadow mode without affecting quote readiness.
3. Review disagreements and operational cost.
4. Enable a small canary behind a feature flag.
5. Monitor field quality, duplicates, latency, clarification rate, and human overrides.
6. Expand gradually or disable the flag. Preserve evidence from disabled runs for analysis.

