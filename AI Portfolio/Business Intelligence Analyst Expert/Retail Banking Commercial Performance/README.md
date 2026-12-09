# Retail banking commercial performance — SQL and BI

Independent synthetic portfolio case for a fictional GCC retail bank. This is not a commissioned client engagement. All amounts, operational baselines and targets are illustrative. The SQL fixture is executable in SQLite; the Power BI implementation below is a design specification, not a deployed PBIX or a measured production performance claim.

## Skills demonstrated
SQL extraction and deduplication, join cardinality, reconciliation, dimensional modeling, Power Query, DAX, Power BI dashboard design, commercial variance analysis, executive recommendations and KPI governance.

## Business problem
Transaction, CRM and sales target data arrive separately. Finance reports net contribution while commercial teams report gross revenue. Management needs to understand whether growth in credit card acquisition translates into profitability.

## Workflow
1. Establish business requirements and metric definitions with finance and commercial stakeholders. Define the fact grain, reporting period, approved target version and business owners.
2. Extract records with SQL. Rank revisions by business key and version using ROW_NUMBER; retain the latest authoritative record, not arbitrary duplicates. Check dimension key uniqueness; validate count and sums before and after joins; isolate unmatched keys.
3. Reconcile SQL outputs independently against source control totals; use Excel SUMIFS and PivotTables as an additional control. Never conceal discrepancies.
4. Power Query design: trim identifiers, type dates and decimals, merge against an approved crosswalk, quarantine unmatched IDs, and preserve source lineage.
5. Power BI design: separate transaction and monthly target facts, conformed product/date/branch dimensions; use customer dimension only where grain supports it. Use one-to-many single-direction relationships, date table, incremental refresh where appropriate, and role-level security for approved audiences.
6. DAX measures: Gross Revenue = SUM(Fact[GrossRevenue]); Net Contribution = SUM(Fact[GrossRevenue])-SUM(Fact[AcquisitionCost])-SUM(Fact[OtherDirectCost]); Margin = DIVIDE([Net Contribution],[Gross Revenue]); CAC = DIVIDE(SUM(Fact[AcquisitionCost]),SUM(Fact[NewCustomers])); Activation = DIVIDE(SUM(Fact[Activated]),SUM(Fact[NewCustomers])). Compare with approved target measures at compatible grain.
7. Dashboard pages: executive summary, product performance, customer segments, exceptions. Include actual vs target, variance, drill-through, and definitions. Report net contribution as a defined internal metric, not statutory net profit.

## Technical challenges and resolution
- Repeated source records: use versioned deduplication at the cohort key in the fixture; validate source controls. A transactional production implementation needs a verified transaction key and explicit reversal treatment.
- Identifier mismatch: use an approved crosswalk, unique key validation and quarantine for unmapped entries. No fuzzy match without review.
- Revenue definition mismatch: distinguish gross revenue from net contribution and use a common KPI glossary.
- Performance: push filters/projections upstream, avoid unnecessary high-cardinality columns, use measures and benchmark actual load/refresh time before asserting improvement.

## Synthetic output and management recommendation
Credit cards: 12,000 new customers vs target 10,000 (+20%); gross revenue AED 8.4m vs AED 8m (+5%); contribution margin 12% vs 20% (-8 percentage points); CAC AED 350 vs AED 250 (+40%); activation 62% vs 80% (-18 percentage points). Contribution AED 1.008m vs target AED 1.6m (AED 592,000 below target). The fixture splits these metrics by acquisition cohort. High acquisition costs and low activation coexist with weak margins; further causal validation is needed.
Recommendation: investigate activation barriers, test targeted activation campaigns and review acquisition incentives before expanding spend. Track incremental contribution and activation with a controlled comparison.

## Illustrative operational targets (not measured)
Monthly preparation 24h to 4h (83% reduction); reporting SLA 5 working days to 1; duplicate rate 3.5% to 0.1%; reconciliation 99.9% or better with explicit tolerance and escalation; ad hoc requests 40 to 12/month; load time 18s to 4s; refresh success 90% to 99%. Measure with timestamped run logs, source control totals, exception counts and agreed denominators.

## Run
Open [commercial_performance.sql](commercial_performance.sql) in SQLite (e.g. sqlite3 :memory: < commercial_performance.sql). The fixture uses integer AED and cohort-level aggregates, not actual bank transactions. The SQL emits checks and KPI comparisons. Power BI, Excel and PowerPoint are described as design/workflow components, not executed artifacts.
