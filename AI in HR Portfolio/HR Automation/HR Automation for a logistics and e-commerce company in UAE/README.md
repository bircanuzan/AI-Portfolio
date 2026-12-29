# HR Automation for a logistics and e-commerce company in UAE

**Independent synthetic portfolio case study.** Fictional client scenario, not commissioned client work or production deployment.

## Client requirement (simulated)
A fictional logistics company needs onboarding and employee lifecycle task orchestration with exception handling and clear approval ownership.

## Methodology
Build deterministic checklist orchestration; validate mandatory documents, manager approval and payroll setup; deduplicate events and route incomplete records to HR; measure synthetic test coverage and processing scenario.

## Technology and AI used
Python, event deduplication, workflow state machine, audit controls; proposed HCM API and Power Automate integration.

## Governance, operating model and limitations
No account activation or payroll modification occurs. HR must approve exceptions; audit records each unique case and control decision. Future production design requires least-privilege service accounts, retry idempotency and reconciliation against HRIS.

## Reproduce and validate
Run `python3 run.py` (standard library only). Assertions check the expected controls/calculations. `results.json` captures the actual local run.

## Results in metrics
```json
{
  "input_events": 6,
  "unique_cases": 5,
  "duplicate_events_suppressed": 1,
  "exceptions_escalated": 3,
  "ready_cases": 2,
  "decision_test_accuracy_pct": 100
}
```

These are measured synthetic test outputs or explicitly modeled scenario differences, not actual client savings or performance.
