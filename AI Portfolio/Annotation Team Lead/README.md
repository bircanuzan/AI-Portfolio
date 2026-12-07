# Annotation Team Lead — reviewer onboarding and quality operations

Independent portfolio demonstration using fictional data. This is not a claim of client deployment or actual team performance.

## Operating workflow

1. Onboard reviewers on the label definitions, scope, examples, edge cases, privacy and escalation rules.
2. Run a blind calibration batch of 10 reference items; require at least 9 exact matches and no critical privacy or safety errors before production.
3. Sample five items per reviewer per shift (or all items if fewer); increase sample size following critical errors or repeated disagreement. Record item ID, guideline version, label, evidence, severity and feedback.
4. Coach privately using the guideline and a corrected example; verify comprehension on an unseen item. Escalate ambiguous policy cases to the project manager; pause affected items rather than invent a rule.
5. Report throughput, reviewed volume, defect rate, critical errors, backlog and unresolved guideline questions daily. Never trade critical quality for volume.

## Mini calibration pack

Task: label an AI answer SUPPORTED, UNSUPPORTED or INSUFFICIENT_EVIDENCE relative to a supplied source.

| ID | Source | Answer | Gold label | Reason |
|---|---|---|---|---|
| A01 | Returns accepted within 14 days | Returns allowed within 14 days | SUPPORTED | Exact scope |
| A02 | Returns accepted within 14 days | Returns allowed within 30 days | UNSUPPORTED | Contradicts policy |
| A03 | Returns accepted within 14 days | Refunds always issued in cash | INSUFFICIENT_EVIDENCE | Payment method absent |
| A04 | Customers may request review | Reviews guaranteed within 24 hours | INSUFFICIENT_EVIDENCE | Timing not stated |
| A05 | Free delivery on orders above $50 | Free delivery at $40 | UNSUPPORTED | Threshold not met |

A three-way calibration disagreement on A04 triggers a guideline clarification: absent evidence is distinct from contradiction. Recalibrate all affected reviewers on unseen examples after the project manager approves the clarification.

## Fictional daily report

| Reviewer | Completed | Audited | Defects | Critical | Open queries |
|---|---:|---:|---:|---:|---:|
| R1 | 44 | 5 | 0 | 0 | 0 |
| R2 | 40 | 5 | 1 | 0 | 1 |
| R3 | 36 | 5 | 2 | 1 | 1 |
| Total | 120 | 15 | 3 | 1 | 2 |

Audited defect rate = 3/15 = 20%; sampled pass rate = 80%. These are sample rates, not verified whole-batch accuracy. R3's critical error requires immediate review of affected items, targeted coaching and an independent recheck before release. R2 receives written feedback on the guideline question. Escalate unresolved questions with anonymized examples and record the approved decision and version.

## Example spreadsheet fields

Date, reviewer ID, completed items, sampled items, defective items, critical defects, guideline version, disputed item, coach feedback, escalation owner, due date, recheck result. Use SUM for counts, IFERROR(SUM(defects)/SUM(audited),0) for the aggregate sample defect rate (display N/A when no items were audited), and filter by severity and guideline version. Report agreement separately from gold accuracy and record denominators.
