# Enterprise AI Strategy & Prioritisation Framework

Independent advisory case study | synthetic enterprise scenario; no client deployment.

## Business problem
A multi-division organisation wants to move from disconnected AI pilots to a measurable enterprise AI portfolio. Finance, HR and service operations have different data readiness, risk and adoption needs.

## Method
1. Interview leadership and functional owners; define strategic outcomes and baseline KPIs.
2. Score data, architecture, talent, governance and operating-model readiness on a 1–5 scale; retain evidence and owner for each score.
3. Inventory use cases; estimate benefits, implementation cost, feasibility and residual risk.
4. Rank only use cases that pass security, privacy and human-accountability gates.
5. Define a 90-day pilot roadmap and quarterly steering review.

## Example scoring model
Benefit, feasibility and readiness use 1–5 scales; residual risk uses 1–5 (higher worse). Scores are illustrative, not measured client outcomes.

| Use case | Benefit | Feasibility | Readiness | Risk | Decision |
|---|---:|---:|---:|---:|---|
| Internal knowledge assistant | 5 | 4 | 4 | 2 | Pilot |
| Invoice exception triage | 4 | 4 | 3 | 3 | Pilot with approval |
| Automated hiring rejection | 4 | 3 | 2 | 5 | Hold |

```python
cases = [("Knowledge assistant",5,4,4,2),("Invoice triage",4,4,3,3),("Hiring rejection",4,3,2,5)]
for name,b,f,r,k in cases:
    score = .45*b + .30*f + .25*r
    print(name, round(score,2), "HOLD" if k >= 4 else "PILOT REVIEW")
```

## Roadmap and measures
Days 1–30: baseline, interviews, data ownership and risk review. Days 31–60: prototype, evaluation and user workshop. Days 61–90: controlled pilot, baseline comparison and go/no-go review. Measure task completion, verified accuracy, cost per task, time saved, adoption and incident rate; compare against baseline before claiming ROI.

## Skills and technology
AI strategy, AI maturity, strategic planning, portfolio prioritisation, business-case modelling, stakeholder facilitation, benefits realisation. Python scoring illustration; Excel/Power BI dashboard design; Azure AI Foundry and Copilot Studio as candidate platforms, not deployed here.
