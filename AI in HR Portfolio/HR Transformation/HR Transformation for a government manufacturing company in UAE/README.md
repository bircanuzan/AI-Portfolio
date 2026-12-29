# HR Transformation for a government manufacturing company in UAE

**Independent synthetic portfolio case study.** Fictional client scenario, not commissioned client work or production deployment.

## Client requirement (simulated)
A fictional UAE government-owned manufacturer needs a future-state HR service model, clearer ownership and a phased rollout across plants.

## Methodology
Map as-is demand and service times; prioritize workflows; define a shared-service RACI, stage gates and capacity scenario. Compare weighted baseline and target effort; validate totals.

## Technology and AI used
Python, CSV, weighted capacity modelling; proposed HRIS integration and Power BI reporting (not deployed).

## Governance, operating model and limitations
RACI: HR shared services owns routine cases; plant HR handles exceptions; IT owns integration; HR governance approves launch. Phase 1 discovery and service catalog; phase 2 pilot two plants; phase 3 rollout after SLA, data quality and employee feedback gates. Model assumes unchanged volume and target times; not realized savings.

## Reproduce and validate
Run `python3 run.py` (standard library only). Assertions check the expected controls/calculations. `results.json` captures the actual local run.

## Results in metrics
```json
{
  "monthly_transactions": 1970,
  "baseline_hours": 640.0,
  "target_hours": 306.7,
  "modeled_effort_reduction_pct": 52.1
}
```

These are measured synthetic test outputs or explicitly modeled scenario differences, not actual client savings or performance.
