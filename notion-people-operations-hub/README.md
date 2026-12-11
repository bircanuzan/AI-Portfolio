# Notion People Operations Hub

Independent portfolio prototype for a distributed, contractor-heavy team. All examples are synthetic; no client data or live workspace is used.

## Workspace setup
Import `lifecycle.csv` into a restricted Notion database. Set Employee ID as title, Stage as Select, Owner as Person (map demo labels manually), Due as Date, Evidence as Text and Approval as Select. Create views: My tasks (owner = me), Overdue (due before today and stage not Closed), Pending approval (approval = Pending), and Offboarding (type = Offboarding). Create a separate restricted policy library with owner, version, effective date and review date.

## Operating procedure
1. HR opens a case with a unique ID; confirm approved employment/contractor status before provisioning.
2. Assign tasks for signed agreement, HRIS record, orientation and access; never store identity documents in the tracker.
3. Finance confirms payroll eligibility; IT confirms access changes; HR records evidence references and approval.
4. Close only after evidence and approval are present. Exceptions go to HR lead, not to an automated approval.
5. Offboarding includes access revocation, asset return and finance handoff. Restrict sensitive evidence to appropriate owners.

## Acceptance checks
- P-001: pending approval blocks closure.
- P-002: closed item has evidence and approved status.
- P-003: open offboarding task appears in the offboarding view.
- P-004: blocked case is escalated; no automated status override.

Use the demo data to build these views and inspect results. This is an importable workspace design, not a deployed Notion integration.
