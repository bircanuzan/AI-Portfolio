# Annotation Project Manager Project
Independent portfolio simulation: UK retail customer-support intent labeling. No client records or historical production claims.

## Delivery plan
Scope: 1,000 fictional support items across billing, delivery, returns and other. Label the primary intent using the written guideline; uncertain or multi-intent items go to adjudication. Never put customer identifiers into labels or notes.

Staffing: two team leads allocate daily batches to annotators, run blind calibration on a held-out reference set, and report exceptions to the PM. The PM tracks backlog, completed units, audited units, defect classes, critical privacy failures, rework, capacity and cost. Baseline labor assumption: USD 20/hour.

## Quality gates and escalation
Audit at least 10% of each batch, no critical privacy failures, and no more than 5% sample defects. Hold any failed batch, investigate disagreement by label, clarify the guideline, rework affected items, then conduct an independent re-audit. Never release held items to meet a deadline.

## Reproducible reporting
Run `python delivery.py`. Three fictional batches contain 1,000 submitted items and 100 audited items. Reference outputs: 400 releasable, 600 held, 95% sample accuracy, 52 labor hours, 19.23 submissions/hour, USD 1,040 modeled labor cost. These are simulated batch metrics, not measured client results. Six assertions check release rules and calculations. Sample accuracy is not a guarantee of population accuracy.

## Client update template
Report date | committed volume | submitted | accepted | held | audit coverage | sample defect rate | spend | ETA | blockers | owner | next action.
