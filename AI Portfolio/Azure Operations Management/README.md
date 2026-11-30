# Azure Operations Management

**Independent portfolio project — reference architecture and proposed synthetic-data lab**

## Project objective
Design an operational management framework for a multi-site infrastructure estate, covering telemetry health, device onboarding, anomaly detection, incident response, monitoring coverage, and technical program delivery. This is an independent design exercise, not a Blueprint assignment, production deployment, or claim of hands-on datacenter experience. Implementation and cloud validation are pending.

## Skills
- Technical program management: cross-functional planning, stakeholder alignment, dependency and risk management, backlog prioritization, sprint planning, delivery tracking.
- Infrastructure observability: telemetry pipelines, device health, monitoring coverage, metric freshness, missing signals, data quality checks, alert thresholds.
- Incident management: severity classification, triage, escalation, root cause analysis, corrective and preventive actions, resolution tracking and post-incident reviews.
- Infrastructure operations: device inventory, onboarding validation, power and water consumption anomaly monitoring, reliability reporting.
- Operational analytics: dashboard design, time-series analysis, trend analysis, anomaly detection, KPI/SLA/SLO reporting.
- Operational governance: runbooks, playbooks, ownership and escalation matrices, access controls, auditability and change management.

## Technology stack (proposed)
| Technology | Intended purpose |
|---|---|
| Microsoft Azure Monitor | Metrics, logs, alert rules and workbooks |
| Log Analytics / Kusto Query Language (KQL) | Telemetry queries, missing data and anomaly investigation |
| Azure Event Hubs | Reference design for high-volume telemetry ingestion |
| Azure IoT Hub | Optional device telemetry ingestion and device identity |
| Azure Functions / Logic Apps | Event-driven validation, notification and incident workflow automation |
| Azure Resource Graph / Azure Arc | Resource inventory and hybrid infrastructure visibility |
| Azure DevOps Boards / Jira | Backlog, sprint planning and incident corrective-action tracking |
| Power BI / Tableau | Operational reporting and monitoring coverage dashboards |
| Python / pandas / SQL | Synthetic telemetry generation, validation and analytical checks |
| Azure RBAC / Microsoft Entra ID | Least-privilege access and identity governance |
| GitHub | Version control, documentation and reproducibility |

## Proposed workflow
1. Generate synthetic device inventory and timestamped power, water and health signals.
2. Validate required fields, duplicate events, reporting intervals and units; identify unmonitored devices.
3. Define alert logic for sustained threshold breaches, missing telemetry and anomalous consumption.
4. Route alerts into a severity-based incident workflow with owner, SLA, escalation and corrective-action tracking.
5. Produce dashboard views for coverage, data freshness, incident counts, time to acknowledge and time to resolve.
6. Review false positives, recurring incidents and onboarding gaps; prioritize improvements in the delivery backlog.

## Planned deliverables
- Reference architecture and synthetic telemetry schema
- Sample KQL queries and alert definitions
- Device onboarding checklist and monitoring coverage matrix
- Incident response playbook and root cause analysis template
- Operational dashboard specification and KPI definitions
- Agile delivery backlog and acceptance criteria

## Evidence and limitations
The role-aligned skills are based on Blueprint's [Azure Operations Specialist description](https://job-boards.greenhouse.io/notexternal/jobs/8367697). The technology stack is a proposed design, not a list of tools mandated by that employer or evidence of prior professional use. No live infrastructure, cloud resources, client data, measured operational results, or deployment claims are included.
