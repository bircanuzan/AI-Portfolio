# Paid Photo Data Contributor (Smartphone, AI Training) Project

## Scope
A simulated image collection for an AI dataset. This portfolio demonstration includes no personal photos or client materials.

## Implementation
Read the brief, verify geographic eligibility and consent, capture original smartphone photos using specified angles and lighting, and manually review focus, framing and visibility. Reject duplicates, edited photos or incomplete questionnaires where prohibited. Log the disposition and retake rejected captures when permitted. Upload only via the authorized project channel.

## Quality assurance
`validate.py` checks eight synthetic submission records against an illustrative brief. Three should pass and five require review for blur, consent, originality, questionnaire completeness or wrong angle. The script tests metadata only; it does not inspect image pixels or verify actual consent. Real requirements differ by assignment.

## Reproduce
Run `python validate.py` using Python 3. Standard library only.
