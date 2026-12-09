# OSINT & Information Integrity Analyst Project

## Business context
A simulated European manufacturing group needs to evaluate AI-generated reports about public supplier announcements and associated images or videos. The challenge is distinguishing verified claims from recycled information, source duplication, fabricated citations and unsupported media attribution.

## Implementation
- Eight fictional claim fixtures with structured evidence attributes and gold labels.
- Python reference grading checks source existence, recency, independence, direct support, contradictions and media provenance.
- Pairwise answer ranking prioritizes agreement with the reference verdict, citation validity and presence of reasoning.
- Unverified media is flagged for further investigation rather than treated as proof of manipulation. Real verification would require original files, reverse image search, metadata inspection and independent sources.

## Run
`python verify.py` (Python 3, standard library). Eight verdict assertions and one pairwise ranking assertion. This is a small deterministic portfolio demonstration, not a client engagement, live OSINT investigation or empirical deepfake detector. All facts are synthetic; no real-world accuracy claim.
