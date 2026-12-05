# AI Governance & Risk Assurance Toolkit — Alternative Investment Operations

Independent portfolio simulation | Synthetic evidence only | No client engagement, regulatory certification or production implementation claimed.

## Objective
Demonstrate how a hypothetical alternative investment manager can inventory AI use cases, assess inherent risk, verify controls, record evidence and make defensible release decisions. This prototype is a deterministic policy gate, not a comprehensive GRC platform or legal opinion.

## Governance architecture
The board sets risk appetite; the accountable business owner maintains the inventory and validates business purpose; technology owns access, monitoring and change control; independent risk/compliance challenges the assessment; an authorized reviewer approves high-impact outputs. Critical gaps block release, and exceptions cannot waive non-negotiable controls.

## Control matrix
| ID | Control | Evidence | Accountable function |
|---|---|---|---|
| C01 | Approved model and purpose | Versioned inventory record | Technology |
| C02 | Data authorization and minimization | Access and classification record | Data owner |
| C03 | Grounded output validation | Source-linked evaluation sample | Business owner |
| C04 | Human review of consequential outputs | Independent sign-off | Risk/business |
| C05 | Traceability and audit logging | Run ID, version, decision record | Technology |
| C06 | Incident escalation and rollback | Tested response plan | Operations |
| C07 | External disclosure and transaction restriction | Access boundary and review process | Compliance |

## Risk method
Inherent risk = likelihood × impact, each rated 1–5. Scores 15–25 are high, 8–14 medium, 1–7 low. All controls C01–C03 and C05–C06 are required before release; consequential uses also require C04 and C07. High-risk uses additionally require an independent risk approval. Missing, unknown or failed evidence blocks release. This simple gate intentionally does not claim to estimate residual risk from unvalidated controls. A reviewer must assess effectiveness separately.

## Example use cases
- Internal policy retrieval: low risk, all baseline controls pass → eligible for controlled pilot.
- Investor communication draft: high risk; independent approval missing → blocked.
- Operational reconciliation: medium risk; audit evidence missing → blocked.
- External disclosure preparation: high risk, verified control records and sign-off → eligible for human-reviewed pilot, never autonomous publication.

## Monitoring and assurance
Track control coverage, unsupported claims, human-review compliance, unresolved critical findings, incident response time and model/version drift. Suggested pilot thresholds (not measured results): 100% mandatory control evidence, 100% required approval coverage and zero critical control failures. Reassess after model changes, material workflow changes, incidents and scheduled reviews.

## Standards mapping (conceptual)
NIST AI RMF: Govern (ownership and accountability), Map (use context and risk), Measure (testing and evidence), Manage (release and incident response). This is a conceptual mapping, not a claim of conformity. Regulatory applicability, including SEC, FCA, GDPR or EU AI Act obligations, depends on jurisdiction, activities and system classification; qualified counsel and compliance officers must validate.

## Execute
```sh
python risk_gate.py
```
Python 3 standard library only. Prints structured decisions and reasons for synthetic cases and runs assertions on missing evidence, high-risk approval and allowed pilot behavior.
