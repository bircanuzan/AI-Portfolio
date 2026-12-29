# People Analytics for a retail banking group in UAE

**Independent synthetic portfolio case study.** Fictional client scenario, not commissioned client work or production deployment.

## Client requirement (simulated)
A fictional bank needs reliable headcount, attrition and workforce segmentation to focus retention analysis without profiling individuals.

## Methodology
Build synthetic employee movement data in SQLite; reconcile opening headcount, hires and exits; compute turnover by department using average headcount; suppress small groups.

## Technology and AI used
Python, SQLite/SQL, KPI definitions and data quality tests; Power BI dashboard design (not deployed).

## Governance, operating model and limitations
Dashboard design: executive summary, department comparison, movement bridge and metric glossary. Use restricted aggregate views; suppress groups below 10, never infer individual flight risk. Results reflect an invented reporting period, not an actual bank.

## Reproduce and validate
Run `python3 run.py` (standard library only). Assertions check the expected controls/calculations. `results.json` captures the actual local run.

## Results in metrics
```json
{
  "opening_headcount": 800,
  "closing_headcount": 846,
  "exits": 57,
  "attrition_pct": 6.93,
  "department_metrics": [
    {
      "department": "Retail",
      "opening": 320,
      "hires": 40,
      "exits": 32,
      "closing": 328,
      "attrition_pct": 9.88
    },
    {
      "department": "Operations",
      "opening": 180,
      "hires": 18,
      "exits": 9,
      "closing": 189,
      "attrition_pct": 4.88
    },
    {
      "department": "Risk",
      "opening": 100,
      "hires": 10,
      "exits": 4,
      "closing": 106,
      "attrition_pct": 3.88
    },
    {
      "department": "Technology",
      "opening": 200,
      "hires": 35,
      "exits": 12,
      "closing": 223,
      "attrition_pct": 5.67
    }
  ]
}
```

These are measured synthetic test outputs or explicitly modeled scenario differences, not actual client savings or performance.
