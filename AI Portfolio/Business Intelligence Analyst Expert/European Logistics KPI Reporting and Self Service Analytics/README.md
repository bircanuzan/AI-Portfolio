# European logistics — KPI maintenance and self-service analytics

Independent BI portfolio project based on actual published financial results of DHL Group (Germany-headquartered logistics company). This is not a client engagement or access to internal DHL data.

## Business objective
Provide a repeatable performance review for finance and operations stakeholders across Express and Supply Chain, distinguishing profitability from revenue and cash-flow trends. The source supports full-year and fourth-quarter reporting, not monthly or site-level reporting.

## Deliverables
- [Interactive dashboard](dashboard.html): download and open in a browser; no external libraries. Select division, reporting period and year, compare KPIs with the same prior-year period, and export a filtered CSV report.
- [Reusable source/refresh template](performance.csv): eight rows transcribed from the published divisional figures. Import a revised complete file to update the dashboard. Duplicate keys, missing fields, nonnumeric financial figures, unsupported categories and lack of comparable periods are rejected before replacing prior data.
- Standard definitions: EBIT margin = EBIT / revenue; YoY % = (current - prior) / absolute prior, with zero denominator unavailable; margin movement = percentage points. EUR million throughout. FY includes Q4; never sum them. Rates are calculated from rounded published values.

## Maintenance and self-service workflow
At each reporting release, check source and period, update the versioned CSV, validate unique division/year/period keys, compare control totals with published figures, test same-period selections, publish the refreshed dashboard and record review/approval. Users select filters and export reports instead of rebuilding calculations. A rejected refresh preserves the previous valid dataset. The browser tool implements these controls; Power BI Service scheduling, gateway monitoring and row-level access are possible enterprise extensions, not deployed here.

## Business findings
Supply Chain FY 2025 vs FY 2024: revenue EUR 17,778m vs 17,693m (+0.48%); EBIT EUR 1,161m vs 1,068m (+8.71%); EBIT margin approximately 6.53% vs 6.04% (+0.49 pp); operating cash flow EUR 2,045m vs 2,340m (-12.61%). Q4 revenue grew from EUR 4,581m to 4,804m (+4.87%), but calculated margin fell from 5.68% to 5.56%. Express FY revenue fell from EUR 25,134m to 24,430m (-2.80%), while EBIT rose from 3,084m to 3,162m (+2.53%).
Recommend investigating the cash-flow deterioration and Q4 margin compression before extrapolating full-year profit growth. These results describe the company's published performance, not impact attributable to this portfolio.

## Proposed service targets (not measured client results)
Refresh within one business day of published source availability; 100% source reconciliation on the eight published rows; zero duplicate keys; each self-service export retains period, year and division. Monitor refresh failures and resolution time. Reporting efficiency savings and adoption require observed user data.

## Sources
- https://reporting-hub.group.dhl.com/2025-fy/en/combined-management-report/report-on-economic-position/supply-chain-division-1/
- https://reporting-hub.group.dhl.com/2025-fy/en/combined-management-report/report-on-economic-position/express-division-1/
