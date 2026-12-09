# UAE banking financial performance — public-data BI analysis

Independent analysis of published Emirates NBD Group financial results, not a commissioned bank engagement. FY2024 and FY2025 are comparable full-year periods. No private customer or transaction records are used.

## Sources
- [FY2024 results, 29 January 2025](https://www.emiratesnbd.com/en/media-center/emirates-nbd-announces-fy-2024-financial-results)
- [FY2025 results, 26 January 2026](https://www.emiratesnbd.com/en/media-center/emirates-nbd-announces-fy-2025-financial-results)

## Skills demonstrated
SQL, source verification, year-on-year KPI comparison, profitability analysis, financial reporting, analytical interpretation.

## Findings
| KPI | 2024 | 2025 |
|---|---:|---:|
| Group income, AED billion | 44.1 | 49.3 |
| Profit before tax, AED billion | 27.1 | 29.8 |
| Profit before tax / income (calculated) | 61.45% | 60.45% |
| Impaired loan ratio | 3.3% | 2.4% |

Income rose approximately 11.8% and profit before tax approximately 10.0%, using rounded published values. The calculated profit-before-tax/income ratio fell about 1 percentage point while impaired loans fell 0.9 percentage points. This ratio is an analytical calculation, not a reported product contribution margin or net interest margin. Management analysis should investigate income mix, cost growth, impairment and other drivers using detailed financial disclosures; these aggregate figures do not establish causation.

## Reproduction
Run [financial_kpis.sql](financial_kpis.sql) using SQLite. It contains the published figures, year key, year-on-year calculations and explicit denominator handling. A Power BI implementation could import the resulting table and present income, profit, margin and credit quality trends. A deployed dashboard, client savings, customer acquisition cost, activation rates and reporting SLA improvements are not established by the published data.
