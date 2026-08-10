# RFQ domain model

Use this reference for system decomposition, data ownership, and AI boundaries.

## Bounded responsibilities

| Component | Owns | Must not own |
|---|---|---|
| Intake | Inquiry identity, files, messages, sender, timestamps | Extracted engineering truth |
| Message extraction | Candidate facts from customer language | Final conflict decisions or price |
| Drawing extraction | Page-level candidate facts and visual provenance | Customer intent or price |
| Fact registry | Candidate-fact lifecycle, versions, conflicts, confirmations | Model prompting or price calculation |
| Clarification | Questions, customer replies, and resolution links | Silent source prioritization |
| Quote readiness | Deterministic required-field rules | Generative guesses for missing critical data |
| Pricing | Approved rules, capability data, units, and versioned calculations | Unreviewed model output |
| Audit | Append-only events and actor/version metadata | Mutable operational state |

## Minimum data flow

1. Create an `inquiry_id` for the commercial request.
2. Store every message and document as immutable source records.
3. Create independent extraction runs for message and drawing inputs.
4. Write extracted values to the fact registry as candidate facts with provenance.
5. Run deterministic normalization, duplicate detection, and conflict detection.
6. Ask for clarification when required facts are missing or contradictory.
7. Promote a candidate to a confirmed fact only through an explicit authority event.
8. Produce a quote input snapshot from confirmed facts and rule versions.
9. Calculate price through deterministic rules and retain the snapshot for audit.

An identifier such as `drawing_id` links records; it is not a container that owns every piece of RFQ state.

## AI boundary

AI may:

- classify customer intent;
- extract candidate values from language or drawings;
- normalize ambiguous wording into proposed structured values;
- draft clarification questions;
- summarize evidence for a reviewer.

AI may not autonomously:

- overwrite a confirmed critical fact;
- choose between contradictory sources without an authority rule;
- invent missing dimensions, material, tolerance, heat treatment, quantity, or delivery date;
- approve supplier capability;
- calculate or approve a commercial price when deterministic rules exist;
- conceal uncertainty to make an inquiry appear quote-ready.

## Deployment shape

Prefer a modular monolith while one team owns the product and transactional consistency matters. Keep module interfaces explicit so drawing extraction can later become an isolated worker when compute profile, scaling, security, or failure isolation provides measured justification.

Do not split services merely because the diagram looks more enterprise-ready.

