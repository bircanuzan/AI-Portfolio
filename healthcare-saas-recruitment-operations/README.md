# Healthcare SaaS Recruitment Operations
Independent case study using fictional requisitions and synthetic data; no healthcare SaaS client engagement claimed.

## Scenario
A remote care technology company needs scalable recruiting across software, customer support, clinical operations and implementation. Recruiters manage the process end to end, with clear documentation and privacy controls.

## Delivery playbook
1. Intake: confirm business need, responsibilities, hiring urgency, employment location, compensation, essential skills and interview panel. Challenge unsupported requirements.
2. Job posting: draft a clear inclusive role advertisement, agree approved channels, track source attribution.
3. Sourcing: use LinkedIn Recruiter, referrals, job boards and targeted communities. For software engineers verify relevant stack; for clinical roles route license/credential verification to qualified HR/compliance owners.
4. CV screening: evaluate evidence against the approved essentials, record reasons consistently, route uncertain requirements to hiring manager.
5. HR interview: structured questions about relevant outcomes, communication, teamwork, motivation and availability. Use role-specific anchored ratings; never ask irrelevant sensitive questions.
6. Technical/hiring-manager interviews: schedule panel, share approved rubric, collect independent feedback before debrief, chase overdue feedback.
7. Offer and candidate experience: communicate next steps, close feedback loops, obtain authorized compensation approval, preserve confidentiality and consent. Do not include patient data in recruiting records.
8. Metrics: review time to screen, stage conversion, feedback completion, candidate satisfaction and drop-off; investigate causes rather than assuming correlation implies causation.

## ATS specification
Fields: requisition_id, candidate_id (synthetic), source, stage, owner, dates, essential criteria evidence, interview feedback status, next action and access restrictions. Keep access role-based; retention and deletion must follow applicable policy. No production integration claimed.

## Example screening rubric
| Criterion | Weight | Evidence |
|---|---:|---|
| Relevant work scope | 30% | Specific responsibilities and outcomes |
| Role-specific skills | 30% | Work sample or structured example |
| Communication | 20% | Clear collaboration example |
| Problem solving | 20% | Realistic scenario response |

Score 1–5 with evidence notes; absent evidence is pending. Hiring manager owns final decision. Clinical credentials are separately verified where required.

## Synthetic analytics
Open pipeline.csv in Excel or run `python metrics.py`. Outputs stage rates and overdue-feedback alerts. Results are demonstration values, not real hiring outcomes.
