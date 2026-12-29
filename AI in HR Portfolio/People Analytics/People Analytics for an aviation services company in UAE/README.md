# People Analytics for an aviation services company in UAE

**Independent synthetic portfolio case study.** Fictional client scenario, not commissioned client work or production deployment.

## Client requirement (simulated)
A fictional aviation services company needs staffing and skills visibility by station to manage service demand and training priorities.

## Methodology
Model station-level shift demand and productive capacity using SQL; quantify staffing gaps and mandatory skills coverage; use a scenario with cross-training and redeployment.

## Technology and AI used
Python, SQLite/SQL, workforce capacity modelling; Power BI/Excel reporting design.

## Governance, operating model and limitations
No real staff records or automated shift assignments. Validate fatigue limits, licensing, coverage and labor rules with operations before action. Dashboard: demand, coverage, skills and scenario variance by station.

## Reproduce and validate
Run `python3 run.py` (standard library only). Assertions check the expected controls/calculations. `results.json` captures the actual local run.

## Results in metrics
```json
{
  "baseline_uncovered_shift_hours": 230,
  "scenario_uncovered_shift_hours": 70,
  "modeled_gap_reduction_pct": 69.6,
  "skills_coverage_pct": 90.7
}
```

These are measured synthetic test outputs or explicitly modeled scenario differences, not actual client savings or performance.
