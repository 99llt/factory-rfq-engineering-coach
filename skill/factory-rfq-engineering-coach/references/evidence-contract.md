# Candidate facts and evidence

Use this reference for provenance, conflicts, confirmation, and auditability.

## Candidate-fact contract

```json
{
  "fact_id": "fact_...",
  "inquiry_id": "inq_...",
  "field": "material",
  "raw_value": "7075-T6",
  "normalized_value": {"alloy": "7075", "temper": "T6"},
  "unit": null,
  "source_kind": "customer_message",
  "source_ref": {
    "message_id": "msg_...",
    "document_id": null,
    "page": null,
    "bbox": null,
    "crop_uri": null,
    "quoted_text": "材料用7075-T6"
  },
  "extraction": {
    "run_id": "run_...",
    "extractor": "model-or-ocr-name",
    "extractor_version": "immutable-version",
    "prompt_version": "immutable-version",
    "confidence": 0.91
  },
  "status": "candidate",
  "created_at": "ISO-8601 timestamp",
  "supersedes_fact_id": null
}
```

Drawing facts replace `message_id` and `quoted_text` with `document_id`, page, bounding box, crop URI, and recognized raw text. Keep both the image evidence and recognized string.

## State transitions

Use append-only transitions:

`candidate → confirmed | rejected | superseded | needs-clarification`

Every transition records actor, reason, timestamp, previous state, new state, and supporting source. Do not mutate the original extraction into the final answer.

## Duplicate and conflict rules

- A duplicate represents the same normalized field, value, scope, source evidence, and extractor version. Enforce an idempotency key or unique constraint.
- A conflict exists when active candidates for the same field and part scope have incompatible normalized values.
- Confidence ranks extraction uncertainty; it does not define business authority.
- Historical frequency may guide review but may not silently defeat current customer or drawing evidence.
- Critical conflicts block quote readiness until a deterministic authority rule or authenticated clarification resolves them.

Example clarification:

> 您的消息中写的是 7075，图纸标题栏标注为 6061。请确认本次报价最终采用哪一种材料？

Store the customer's complete reply as a new source record. Link the confirmed fact to that reply and preserve the conflicting candidates.

## Audit question

The contract is sufficient only if a reviewer can answer six months later:

1. What did each source say?
2. Where was it located?
3. Which extractor and version produced the candidate?
4. What conflict or missing rule fired?
5. Who or what authority resolved it?
6. Which confirmed snapshot entered pricing?

