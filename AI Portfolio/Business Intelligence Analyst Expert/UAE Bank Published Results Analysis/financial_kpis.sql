-- Emirates NBD Group, published FY2024 and FY2025 results; AED billions.
-- Source: https://www.emiratesnbd.com/en/media-center/emirates-nbd-announces-fy-2024-financial-results
-- Source: https://www.emiratesnbd.com/en/media-center/emirates-nbd-announces-fy-2025-financial-results
CREATE TABLE results(year INTEGER PRIMARY KEY, income_bn REAL NOT NULL, pbt_bn REAL NOT NULL, impaired_loan_pct REAL NOT NULL);
INSERT INTO results VALUES (2024,44.1,27.1,3.3),(2025,49.3,29.8,2.4);
WITH annual AS (
 SELECT *,100.0*pbt_bn/income_bn AS pbt_margin_pct,
 LAG(income_bn) OVER(ORDER BY year) AS prior_income,
 LAG(pbt_bn) OVER(ORDER BY year) AS prior_pbt,
 LAG(impaired_loan_pct) OVER(ORDER BY year) AS prior_impaired
 FROM results
)
SELECT year,income_bn,pbt_bn,ROUND(pbt_margin_pct,2) AS pbt_margin_pct,
ROUND(100.0*(income_bn-prior_income)/NULLIF(prior_income,0),2) AS income_growth_pct,
ROUND(100.0*(pbt_bn-prior_pbt)/NULLIF(prior_pbt,0),2) AS pbt_growth_pct,
ROUND(impaired_loan_pct-prior_impaired,2) AS impaired_loan_change_pp FROM annual ORDER BY year;
