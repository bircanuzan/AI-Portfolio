# HR lifecycle operations | Employee Relations & Transitions

Two AI-assisted portfolio demonstrations using synthetic data. No production deployment, live vendor integration, real employee data or legal advice is represented.

## 1. ER&T ticket routing and operational reporting
Run `python case_routing.py` (Python 3.10+, standard library). The demo assigns case queues, prioritizes urgent cases, monitors SLA deadlines, flags missing evidence and aggregates dashboard metrics. Assertions exercise routing, exception handling and human review. 

Zendesk implementation design: custom ticket fields, assignment groups, triggers, priority and SLA policies. Export non-sensitive aggregate metrics to Google Sheets. Production validation would require authenticated API access, permissions, schema mapping, business-hours calendars and secure logging.

## 2. Employee transitions workflow
Run `python transition_approval.py`. This demo implements stage gates, role-based authorizations, evidence requirements, signature event replay protection, payroll confirmation and an audit trail. Tests include unauthorized approvals, missing evidence, duplicate signature event and premature closure.

Kissflow implementation design: workflow form, conditional routing, role permissions and approval checklist. DocuSign integration design: map verified envelope completion to case ID, validate webhook authentication, deduplicate events and reconcile failed deliveries. Google Workspace design: restricted document access, minimal data collection, retention and status reporting.

## SOP and governance
1. Intake: verify country, case category and evidence completeness.
2. Triage: route to the accountable ER or transitions specialist; escalate urgent cases.
3. Review: human ER and legal approval before signature, where appropriate.
4. Signature: confirm authorized document execution and reconcile event IDs.
5. Payroll: confirm applicable settlement before closure.
6. Monitor: report backlog, SLA breaches, blocked cases and root causes; review corrective actions with operations and product stakeholders.

AI may suggest classifications or draft summaries but must not make employment decisions. Restrict personal data access, preserve evidence and audit approvals. These demos are illustrative local simulations, not verified implementations of named platforms.
