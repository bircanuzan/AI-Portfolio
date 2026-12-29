# HR Transformation for an oil and gas supplier in UAE

**Independent synthetic portfolio case study.** Fictional client scenario, not commissioned client work or production deployment.

## Client requirement (simulated)
A fictional oilfield services supplier needs a controlled mobilization operating model, with evidence checks for site readiness, onboarding and workforce compliance.

## Methodology
Map candidate-to-site workflow, identify bottlenecks, assign HR/HSSE/operations ownership; compare simulated stage durations and test mandatory readiness gates.

## Technology and AI used
Python, deterministic workflow rules and scenario analysis; proposed HCM, document management and approval workflows.

## Governance, operating model and limitations
HR owns documents; HSSE approves medical/training evidence; operations approves site allocation. No automatic deployment decision. Phase gates: evidence completeness, manual clearance, site acceptance. Model assumes sequential stages; validate actual lead times and jurisdictional requirements before rollout.

## Reproduce and validate
Run `python3 run.py` (standard library only). Assertions check the expected controls/calculations. `results.json` captures the actual local run.

## Results in metrics
```json
{
  "baseline_days": 16,
  "future_state_days": 10,
  "modeled_cycle_reduction_pct": 37.5,
  "blocked_incomplete_cases": 3,
  "test_cases": 4
}
```

These are measured synthetic test outputs or explicitly modeled scenario differences, not actual client savings or performance.
