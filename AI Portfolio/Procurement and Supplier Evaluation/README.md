# Procurement & Supplier Evaluation — independent portfolio demonstration

Synthetic AI-assisted case, not client work or a claim of procurement certification or historical RFP ownership.

## Case and sourcing brief
A fictional enterprise needs 1,000 support hours per month for 12 months. RFP requires documented data protection controls, monthly SLA reporting, 99.5% service availability and an escalation process. Mandatory security evidence must pass before scoring. Evaluate normalized annual costs, quality, delivery and governance. No real vendors are represented.

| Supplier | Monthly base USD | Setup USD | Security evidence | Quality /5 | Delivery /5 | Governance /5 |
|---|---:|---:|---|---:|---:|---:|
| A | 42,000 | 20,000 | Pass | 4 | 4 | 5 |
| B | 39,000 | 48,000 | Pass | 3 | 4 | 3 |
| C | 35,000 | 12,000 | Missing | 5 | 5 | 4 |

Annual TCO = monthly base × 12 + setup. A = $524,000; B = $516,000; C = $432,000 but ineligible pending evidence. Normalize price only among eligible bids: cheapest eligible TCO / bidder TCO × 100. Weight cost 40%, quality 25%, delivery 20%, governance 15%. A = 94.39 (39.39 + 20 + 16 + 15); B = 80 (40 + 15 + 16 + 9). Recommend A subject to approval and contract diligence; B is $8,000 cheaper, so document the trade-off rather than claiming savings.

## Contract and SLA checklist
- Define availability denominator, exclusions, reporting period and evidence owner.
- Require incident notification, response targets, escalation, credits and dispute mechanism; do not assume terms absent from draft.
- Check scope, rate changes, renewal notice, termination assistance, subcontracting and data handling.
- Record missing terms in a risk log with owner and due date; require authorized legal/procurement review.
- For a 30-day month with no exclusions, 99.5% availability permits 3.6 hours of downtime.

## AI output evaluation
A candidate answer that ranks C first because it is cheapest fails mandatory eligibility even if calculations are correct. Test altered setup cost, missing security evidence and denominator changes. Verify the final scorecard and recommendation against the same input version.
Rubric: eligibility gate 25, TCO and score math 25, evidence traceability 20, SLA and contract risk 20, decision clarity 10. Material gate bypass or invented contract language is critical failure. No live model run or workbook execution is claimed.