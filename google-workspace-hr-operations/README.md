# Google Workspace HR Operations Tracker

Independent portfolio prototype for HR onboarding, contractor documentation, payroll handoffs and operational reporting using Google Sheets and Apps Script. Synthetic data only.

## Setup
1. Create a restricted Google Sheet; import `cases.csv` as a tab named Cases.
2. Set columns A–G to case ID, type, task, due date, status, owner and approval. Use data validation for status (Open, Blocked, Closed) and approval (Pending, Approved).
3. Open Extensions > Apps Script, paste `Code.gs`, save and run buildReviewQueue. The script writes a separate Review Queue tab; it does not send email, approve tasks or alter source rows.
4. Use Google Docs for version-controlled SOPs and restricted Drive folders for supporting records. Share with named role owners only. Avoid passport, bank and health information in the tracker.
5. Review the queue daily; HR assigns exceptions and records decisions. Payroll and access changes require human approval.

## Acceptance tests
- Closed case with pending approval is flagged.
- Blocked case is flagged even before due date.
- Past-due open case is flagged.
- Missing or invalid due dates are flagged.
- Approved closed case is excluded.
- Re-running replaces the report rather than duplicating rows.

The sample dates are fixed for reproducibility; run demoReviewQueue for a reference date of 11 December 2026. Live Workspace execution and authorization have not been performed.
