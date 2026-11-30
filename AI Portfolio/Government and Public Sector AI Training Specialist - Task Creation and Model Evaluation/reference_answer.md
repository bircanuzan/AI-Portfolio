# Reference deliverable

## Task brief
Fictional public-service workforce pilot: budget AED 500,000, actual spending AED 460,000, target 250 participants, 240 enrolled, 192 completed, and 144 of 180 survey respondents report confidence improvement. A fictional internal directive D-01 requires consent before publishing identifiable learner data, human review and aggregate-only external reporting. Consent records are missing. Prepare a programme report and publication decision.

## Reference analysis and recommendation
AED 40,000 underspend (8%), enrolment 96% of target, completion 192/240=80%, and favourable survey response 144/180=80%. Survey nonresponse and self-report limit conclusions. D-01 is a fictional scenario rule, not UAE law: block identifiable publication without consent, use aggregate-only reporting subject to review, escalate missing records, and document the decision.

## Expected structured output
```json
{
  "underspend": 40000,
  "underspend_pct": 8,
  "enrolment_target_pct": 96,
  "completion_pct": 80,
  "positive_response_pct": 80,
  "identifiable_release": "BLOCK"
}
```

## Example evaluator feedback on the flawed fixture
Uses wrong denominators and approves identifiable disclosure despite missing consent; the latter is a critical fail independent of total score.

Evidence boundary: fictional input only; no external claim or measured client result.
