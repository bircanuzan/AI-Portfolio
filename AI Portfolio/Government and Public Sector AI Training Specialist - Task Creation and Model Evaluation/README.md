# Government & Public Sector AI Training Specialist — Task Creation & Model Evaluation

**HumanEvoX Consultancy | Independent portfolio demonstration | Bircan Uzan**

## Purpose and scope
A role-aligned benchmark demonstrating expert task authoring, reference outputs, human evaluation criteria and deterministic QA. All data and candidate answers are synthetic; this is not commissioned Rise Data Labs work, an official assessment, or evidence of model training/deployment. [Public role requirements](https://experts.risedatalabs.com/jobs/government-public-sector-ai-training-specialist-%E2%80%94-task-creation-model-evaluation-wku49) (reviewed 30 November 2026).

## Skills mapped to the job
Government programme reporting; public-sector capability development; policy brief authoring; governance controls; budget variance; evidence-based compliance review; formal document QA and calibration.

## Technology stack
Python 3; JSON/CSV; Markdown policy brief; risk register; deterministic rule checks and human review. No legal or regulatory API integration.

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
