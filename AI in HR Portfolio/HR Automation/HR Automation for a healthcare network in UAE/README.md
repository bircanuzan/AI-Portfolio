# HR Automation for a healthcare network in UAE

**Independent synthetic portfolio case study.** Fictional client scenario, not commissioned client work or production deployment.

## Client requirement (simulated)
A fictional healthcare network needs faster HR service intake, classification and routing with sensitive requests kept under human oversight.

## Methodology
Prototype rules-based intake routing on synthetic ticket examples; route unclear or sensitive cases for review; compare expected vs actual route and log decisions; estimate touch-time scenario.

## Technology and AI used
Python, rule-based workflow prototype, human-in-the-loop routing; proposed LLM classification, Power Automate and HRIS connectors (not executed).

## Governance, operating model and limitations
No live employee messages, medical records or email integrations. No external LLM called. Human review controls override automation; audit log records rule and disposition. In production evaluate multilingual quality, false negatives, privacy and access controls before enabling any connector.

## Reproduce and validate
Run `python3 run.py` (standard library only). Assertions check the expected controls/calculations. `results.json` captures the actual local run.

## Results in metrics
```json
{
  "test_cases": 8,
  "routing_accuracy_pct": 100.0,
  "human_review_cases": 5,
  "modeled_touch_time_reduction_pct": 26.2
}
```

These are measured synthetic test outputs or explicitly modeled scenario differences, not actual client savings or performance.
