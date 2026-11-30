# Reference deliverable

## Task brief
A fictional client requests a workforce report. Opening headcount 200, hires 30, exits 20; 160 staff completed a training course out of 180 eligible. Recruitment spend is AED 90,000. Calculate closing headcount, turnover using average headcount, course completion, cost per hire and flag that completion is not evidence of performance improvement.

## Reference analysis and recommendation
Closing headcount = opening + hires − exits = 210. Average = 205; turnover = 20/205 = 9.76%. Completion = 160/180 = 88.89%; cost per hire = 90,000/30 = AED 3,000. Reconcile source data, label denominator and period, state that learning impact needs follow-up performance measures. Recommend monitoring turnover drivers and cost per hire without claiming causation.

## Expected structured output
```json
{
  "closing_headcount": 210,
  "average_headcount": 205,
  "turnover_pct": 9.76,
  "completion_pct": 88.89,
  "cost_per_hire": 3000
}
```

## Example evaluator feedback on the flawed fixture
Adds exits instead of subtracting them, uses inconsistent denominators and claims a causal impact not supported by course completion.

Evidence boundary: fictional input only; no external claim or measured client result.
