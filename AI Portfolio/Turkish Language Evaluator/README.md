# Turkish Language Evaluator

**HumanEvoX Consultancy | Independent portfolio demonstration | Bircan Uzan**

## Purpose and scope
A role-aligned benchmark demonstrating expert task authoring, reference outputs, human evaluation criteria and deterministic QA. All data and candidate answers are synthetic; this is not commissioned Rise Data Labs work, an official assessment, or evidence of model training/deployment. [Public role requirements](https://experts.risedatalabs.com/jobs/turkish-language-evaluator-fy5mt) (reviewed 30 November 2026).

## Skills mapped to the job
Native Turkish and English; linguistic annotation; tone and register; Turkish orthography; localization; hallucination and message-drift detection; visual attribute consistency; structured corrective feedback.

## Technology stack
Python 3; UTF-8 JSON/CSV; label schema; annotation QA; proposed text/vision model assessment with human adjudication. No live model calls or real image inference.

## Workflow
1. Define realistic constraints and inputs in [case.json](case.json).
2. Produce a [reference deliverable](reference_answer.md) with transparent reasoning.
3. Grade candidate responses against [rubric.md](rubric.md), separating exact checks from expert judgment.
4. Run the deterministic evaluation and review discrepant fields; adjudicate disagreements using source evidence.
5. Use anonymized, approved feedback only if later incorporating a live model.

## Reproduce
Python 3.9+; no packages, keys or external data required. From this project folder:

```bash
python evaluate.py
python -m unittest -v
````

Expected: reference-aligned fixture 40/40 automatic points; deliberately flawed fixture below 40. The 60 human-review points are deliberately not awarded by code. These are expected synthetic fixture results, not real model performance. See [calibration protocol](rubric.md#calibration).
