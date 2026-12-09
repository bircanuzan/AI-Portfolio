# US aviation — SQL data quality, KPI glossary and AI reporting evaluation

Independent portfolio project using Delta Air Lines' published 2025 Form 10-K, comparing FY2024 and FY2025. Not a commissioned client engagement.

## Business objective
A finance/operations reporting workflow must ensure that AI-authored spreadsheets and executive slides use consistent accounting scope, units, denominators and reporting periods. An attractive report can still misstate profitability.

## Deliverables
- [Source CSV](source.csv), [SQL extraction and KPI queries](analysis.sql), [Python validation runner](evaluate.py), [metric glossary](metric_glossary.csv), [evaluation report](evaluation_report.csv), [corrected executive slide outline](executive_review.md).
- The candidate values are intentionally flawed AI-authored test inputs for evaluation, not claims about the airline or scores from an external model.
- CSVs can be opened in Excel; slide outline can be transferred into PowerPoint. No deployed Power BI dashboard or native PPTX is claimed.

## Workflow and validation checklist
1. Extract the published annual consolidated metrics into a typed SQL table. Use a unique year key; reject missing fields and invalid numeric values. Check source values and source grain.
2. Reconcile revenue minus expenses to operating income. Validate positive capacity and passenger traffic <= capacity. Compare same-scope periods.
3. Calculate margin, traffic, unit revenue and year-on-year changes independently in SQL; use LAG for comparatives and NULLIF for zero-denominator protection.
4. Define metric formula, unit, period, scope and validation rule in the glossary. Distinguish GAAP and adjusted measures.
5. Compare AI-authored candidate KPI values to independent references; tolerance is 0.011 for rounded ratios, exact for USD millions. Check sign, percentage point vs percent, source traceability and matching spreadsheet/slide values. Correct failed items and re-evaluate.
6. Release gate: all numerical checks must pass; human reviewer must also approve written conclusions and provenance. No numerical score proves narrative correctness.

## Results
Revenue grew 2.79% to $63.364bn, while operating income fell $173m to $5.822bn. Calculated operating margin decreased from 9.73% to 9.19% (-0.54 percentage points). Capacity grew approximately 3.35% while traffic grew 1.39%; calculated load factor fell from 85.35% to 83.74%. Review capacity, unit revenue and cost drivers; avoid unsupported causal conclusions. The eight-field authored challenge contains four deliberately planted errors; independent arithmetic comparison gives 4/8 before correction and 8/8 afterwards. This is a controlled demonstration, not observed model accuracy or client impact.

## Source
https://www.sec.gov/Archives/edgar/data/27904/000002790426000013/dal-20251231.htm — 2025 Form 10-K, annual consolidated income statement, adjusted reconciliation and operating statistics.
Run python3 evaluate.py in the project directory. It regenerates reference_kpis.csv and evaluation_report.csv.
