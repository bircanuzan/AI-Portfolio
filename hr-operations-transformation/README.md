# Senior Manager – HR Operations & Transformation Project

Independent portfolio simulation for a multinational logistics organization in the GCC. All records are synthetic; no client affiliation is implied.

## Operating model
Regional HR operations owns employee master data, payroll controls and service SLAs; Finance independently reconciles headcount and payroll; HRBPs own business partnering. Country HR validates local compliance. Changes require documented approval and segregation of duties.

## Implementation
Map current-state processes, establish RACI and data dictionary, reconcile HRIS and Finance snapshots using employee IDs and effective dates, quarantine duplicates and unmatched records, and report exceptions before payroll release. Configure role-based access and employee self-service. Pilot in one market, conduct UAT, train managers, then roll out by readiness.

## KPI definitions
Headcount variance = HRIS active count minus Finance active count; payroll exception rate = exceptions / payroll records; SLA attainment = tickets resolved within target / closed tickets; first-contact resolution = tickets resolved without reassignment / closed tickets. Track by market and month. Never equate closure with correct resolution.

## Acceptance criteria
No unresolved critical payroll exceptions; independent approval for release; no duplicate active IDs; access tests pass; documented vendor transition and rollback plan. See reconcile.py for a runnable synthetic control demonstration.
