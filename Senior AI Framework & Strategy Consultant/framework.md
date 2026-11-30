# Enterprise AI strategy and deployment framework
## 1. Discovery and maturity
Interview CIO, CISO, data owners, operations, HR, finance and legal. Review workflow baselines, information classification, architecture, vendor contracts, skills and risk appetite. Score six dimensions 1–5 using documented evidence: leadership, data quality, architecture, governance, capability and adoption. Require evidence for each score; 1 = absent, 3 = repeatable, 5 = measured and continuously improved.

## 2. Portfolio and business case
Score benefit (35%), feasibility (25%), alignment (25%), urgency (15%). Separately assess inherent risk 1–5 and residual risk after verified controls. High residual risk blocks deployment regardless of value. Business case: annual gross benefit = volume × minutes saved / 60 × hourly cost × expected adoption; subtract annual run cost and upfront investment for first-year net value. Validate capacity released vs actual cash savings; include uncertainty, implementation effort, monitoring and vendor costs.

## 3. Technology selection and reference architecture
| Pattern | Appropriate use | Evaluation and controls |
|---|---|---|
| Rules / automation | Deterministic approvals and routing | Exact-match tests, audit trail |
| Classical ML (logistic regression, gradient boosting) | Structured prediction with labeled data | Temporal holdout, PR-AUC, calibration, subgroup error checks, drift |
| LLM + retrieval (RAG) | Internal knowledge assistant | Permission-aware retrieval, citation accuracy, abstention, prompt-injection tests |
| Bounded agent | Multi-step workflow with tools | Allowlisted tools, least privilege, approval gates, trace logs, rollback |
Compare build/buy/hybrid using privacy, residency, latency, cost, interoperability, explainability and support. Proposed flow: authenticated user → policy gateway → orchestration → approved data/model → validation → human approval if required → monitored response. No personal data in unapproved tools. Azure AI Search may support access-controlled RAG; Azure Machine Learning may support classical ML; Copilot Studio / Power Automate may support low-code workflow; Power BI may report KPI trends. Validate each against client estate; no vendor is mandatory.

## 4. Governance and release gates
Use NIST AI RMF Govern, Map, Measure, Manage as organizing principles (https://www.nist.gov/itl/ai-risk-management-framework). Map applicable local laws and client policy with legal counsel. Maintain use-case inventory, data lineage, risk register, model/system cards, vendor assessment, security tests, incident playbook and change approvals. No automated employment decisions in this scenario. Risk owner signs off residual risk, security owner verifies controls, business owner signs off value and adoption, release owner confirms rollback. Prototype → offline evaluation → controlled pilot → human-approved launch → monitored operation. Stop on critical data leakage or unauthorized actions; investigate and retest before resuming.

## 5. Six-month plan
| Month | Delivery | Exit evidence |
|---|---|---|
| 1 | Discovery and baseline | Stakeholder-approved charter, maturity evidence |
| 2 | Strategy and use-case portfolio | Prioritization, architecture options, funding decision |
| 3 | Governance and prototype design | Risk register, test plan, approval gates |
| 4 | Pilot and technical evaluation | Held-out benchmark, security and cost findings |
| 5 | Controlled rollout and workshops | Training assessment, support readiness, approved release |
| 6 | Benefits review and handover | KPI dashboard, operating procedures, ownership and next-wave plan |

## 6. Workshops and accountability
Executive alignment (90 min): business priorities, risk appetite, investment decisions. Architecture workshop (120 min): data, models, integration, security, alternatives. Responsible AI workshop (90 min): failure cases, escalation, approval simulation. Adoption workshop (90 min): role-based skills and practice. Record decisions, accountable owners, dates and unresolved dependencies.
RACI: sponsor accountable for funding; business owner accountable for use-case value; AI lead responsible for architecture and evaluation; security/legal responsible for specialist review; governance board accountable for release risk acceptance; change lead responsible for adoption; operations owner accountable for service reliability.

## 7. Measurement
Illustrative targets, not achieved results: grounded-answer accuracy ≥90% on a held-out representative dataset; zero critical privacy/security failures in release tests; p95 latency ≤5s for knowledge assistant; ≥70% eligible-user adoption by month six; validated time saving ≥20%. Baseline before pilot, collect weekly, segment error rates, track cost per successful task and escalation rate. Define stop criteria and a rollback path. Use a quarterly steering committee review to retire, improve or scale use cases.
