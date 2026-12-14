# Personal Portfolio Budget Tracker

New standalone software prototype created 14 December 2026 for personal project budgeting. It is independent of AI model evaluation, ML infrastructure, client deliverables and employer systems. Use synthetic project labels and amounts only. No external services, credentials, or third-party personal data are needed.

## Current functionality
- Create a project with a budget.
- Record categorized expenses in SQLite.
- Report spending, remaining budget and overspending in a CLI.
- Validate amounts and foreign keys, and run four built-in unit tests.

## Run
Requires Python 3.10+; standard library only.

```sh
python portfolio.py self-test
python portfolio.py --db demo.sqlite add-project P01 'Personal demo' 1000.00
python portfolio.py --db demo.sqlite add-expense P01 Materials 125.50
python portfolio.py --db demo.sqlite report
```

## Next task
Implement dependency-aware project prioritization under a fixed portfolio budget, with cycle detection, clear rejection reasons and regression tests. Then add CSV export and scenario comparison.

## Rights and scope
This is a newly prepared prototype, not a historical client engagement or a claim of Alignerr approval. No open-source license is granted by this README; confirm sole ownership, applicable rights and the program's licensing/approval requirements before proposing or sharing this code in any paid coding session. Do not submit the surrounding AI-Portfolio repository as the project. Do not commit local databases, secrets, or personal information.
