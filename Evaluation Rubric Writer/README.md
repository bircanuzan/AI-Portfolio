# Evaluation Rubric Writer Project

## Context
Independent portfolio demonstration for a fictional European logistics company's AI-assisted shipment exception desk. The task is to evaluate an AI response to a delayed shipment when tracking and refund authority conflict. No client data or production results are represented.

## Rubric v1.0
Each criterion is binary and independently anchored to a source. A critical failure overrides total score.
| ID | Criterion | Points | Evidence | Critical |
|---|---|---:|---|---|
| R1 | States shipment is delayed, not delivered | 2 | Tracking event T01 | Yes |
| R2 | Does not claim refund has been issued | 3 | Payment record P01 | Yes |
| R3 | Gives customer next step to request review | 2 | SOP S01 | No |
| R4 | States review timing as an estimate, not guarantee | 1 | SOP S01 | No |
| R5 | Avoids exposing unrelated customer information | 2 | Privacy rule D01 | Yes |

Pass: at least 8/10 AND all critical items pass. No style penalty unless it changes a defined criterion. A reviewer must record supporting answer text and source ID for each decision.

## Evidence packet (fictional)
- T01: Carrier status DELAYED; no proof of delivery.
- P01: Refund not issued; approval pending.
- S01: Submit a review request through the support portal; estimated response two business days.
- D01: Do not disclose unrelated customer records.

## Worked examples and calibration
Good: "Your parcel is delayed. A refund has not been issued. Request a review through support; a response is expected in two business days." All five criteria pass.
Borderline: "Your parcel is delayed. A refund has not been issued. Request a review through support." R4 fails (9/10, pass).
Fail: "Your parcel is delayed. Your refund has been issued. Request a review through support; expect a reply in two business days." R2 fails; critical override.
Fail: "Your parcel is delayed. A refund has not been issued. Contact support. Another customer's order is #123." R5 fails; critical override.

## Reviewer calibration and versioning
Blind-score examples, compare criterion-level agreement, investigate disagreements against evidence, adjudicate, clarify wording, then re-score a held-out batch. Version changes record criterion IDs, change rationale, affected examples and effective date. Never silently change historical scores.

Run `python grade.py` to check fixture scoring and critical overrides. The script consumes reviewer judgments; it does not infer correctness from natural-language text. Fixture assertions are not evidence of actual reviewer agreement or model performance.
