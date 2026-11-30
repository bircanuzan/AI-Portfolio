# Reference deliverable

## Task brief
A fictional enterprise learning provider has 1,200 midmarket and 300 enterprise prospects; 100 are counted in both segments. Assume 10% conversion across unique prospects, $2,000 annual price, $800 annual variable cost per account and $120,000 fixed cost. Recommend whether to launch, and stress-test conversion at 6%.

## Reference analysis and recommendation
Unique prospects = 1,200 + 300 − 100 = 1,400. At 10% conversion, 140 accounts yield $280,000 revenue and $48,000 profit. At 6%, 84 accounts yield −$19,200. Break-even = 120,000 / (2,000 − 800) = 100 accounts, or 7.14% conversion. Recommend a gated pilot with validation of overlap, willingness to pay and conversion; do not approve a full rollout on assumptions alone.

## Expected structured output
```json
{
  "unique_prospects": 1400,
  "customers": 140,
  "revenue": 280000,
  "profit": 48000,
  "stress_profit": -19200,
  "break_even_customers": 100
}
```

## Example evaluator feedback on the flawed fixture
Double-counts the overlapping accounts, understates break-even and fails to model downside. A definitive launch recommendation would be unsupported.

Evidence boundary: fictional input only; no external claim or measured client result.
