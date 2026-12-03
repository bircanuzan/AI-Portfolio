# Customer and User Research Evaluation
Independent synthetic portfolio exercise — HumanEvoX Consultancy. All participant records, findings and survey responses below are invented for demonstration. This is not actual user research, an employer engagement, or a live LLM evaluation.

## Study plan
Research question: why do HR administrators abandon a fictional employee onboarding portal before completing an employee record? Recruit six HR administrators who have processed onboarding cases in the last 90 days; exclude product-team employees. Seek diversity of tenure and screen-reader use. Obtain consent, pseudonymize notes, avoid real employee data. Moderate a 30-minute session: current workflow (5 min), three prototype tasks (15 min), follow-up (10 min). Ask neutral prompts: "What would you do next?", "What did you expect?", "What made this difficult?" Do not coach participants through tasks. 

## Synthetic observation sheet
| ID | Find employee record | Upload evidence | Submit for approval | Observation codes |
|---|---|---|---|---|
| P01 | Pass | Pass | Fail | approval_status |
| P02 | Pass | Fail | Fail | upload_format; approval_status |
| P03 | Pass | Pass | Pass | none |
| P04 | Fail | Fail | Fail | navigation; upload_format; approval_status |
| P05 | Pass | Pass | Pass | none |
| P06 | Pass | Fail | Pass | upload_format |
Define pass as unassisted completion; fail includes assistance or abandonment. Find 5/6 (83.3%); upload 3/6 (50%); submit 3/6 (50%); all three 2/6 (33.3%). In Excel, use COUNTIF on each task column divided by COUNTA(participant IDs); use COUNTIFS for all-task pass. No generalization beyond these six fictional records.

## Thematic coding
Code navigation when the participant cannot locate the record; upload_format when accepted evidence format is unclear; approval_status when next approver or submission state is unclear. Multi-label per participant; count unique participants, not mentions. Upload format 3/6, approval status 3/6, navigation 1/6. Independently code a subset, compare code definitions, reconcile disagreements against the source note, retain a change log. Preserve contradictory observations.

## Survey instrument and illustrative analysis
Ask: "How easy or difficult was it to upload evidence?" (1 very difficult–5 very easy; not applicable separate). "How confident are you that you know the next approval step?" (1–5). "What, if anything, would you change?" (free text). Avoid leading and double-barrelled items. Fictional upload ratings [2,1,4,2,5,2] yield mean 2.67, median 2, 4/6 ratings at or below 2. Missing/N/A excluded from denominator and reported separately. This convenience sample supports hypotheses, not population estimates.

## Journey map and recommendations
| Stage | Friction | Evidence | Product hypothesis | Next test |
|---|---|---|---|---|
| Locate record | Unclear search | 1/6 fail | Add labelled search and filters | Find task with new prototype |
| Upload | Unclear accepted formats | 3/6 fail | Show format/size rules before upload | Compare unassisted upload rate |
| Submit | Ambiguous approval state | 3/6 fail | Explicit next approver and confirmation | Test status comprehension |
Prioritize upload and approval state for prototype iteration; do not claim causal improvement before retest.

## Findings deck outline
1. Decision and research question. 2. Study method, participants and limitations. 3. Task-completion counts and denominators. 4. Theme counts and anonymized example observations. 5. Journey map. 6. Product recommendations and retest plan.

## Repository tags
study:onboarding; method:moderated-usability; stage:upload/approval/navigation; evidence:synthetic; severity:task-blocker; status:hypothesis. Keep traceable participant IDs and restricted raw notes separate from the shared insight brief.

## AI evaluation rubric
Score 100: source traceability 25; calculation and denominators 25; thematic coding consistency 15; neutral instrument and study design 15; actionable journey recommendations 10; document/spreadsheet/deck clarity 10. Reject fabricated participant quotes, claim of statistically representative findings, or unsupported causality. For example, an AI response claiming 4/6 upload success must be corrected to 3/6 with row evidence. Human reviewer adjudicates ambiguous codes. No real research outcomes or measured AI performance claimed.
