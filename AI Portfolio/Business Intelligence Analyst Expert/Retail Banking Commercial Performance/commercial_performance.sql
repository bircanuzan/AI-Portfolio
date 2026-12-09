-- SQLite; synthetic monthly cohort fixture. Revisions are not additive.
CREATE TABLE source(cohort TEXT, revision INTEGER, product_code TEXT, new_customers INTEGER, activated INTEGER, gross_aed INTEGER, acquisition_aed INTEGER, other_cost_aed INTEGER);
INSERT INTO source VALUES
('A',1,'CC',7900,3900,5500000,3150000,1950000),
('A',2,'CC',8000,4000,5600000,3200000,2000000),
('B',1,'CC',4000,3440,2800000,1000000,1192000);
CREATE TABLE product(code TEXT PRIMARY KEY, name TEXT);
INSERT INTO product VALUES ('CC','Credit cards');
CREATE VIEW canonical AS SELECT cohort, product_code, new_customers, activated, gross_aed, acquisition_aed, other_cost_aed FROM
(SELECT *, ROW_NUMBER() OVER(PARTITION BY cohort ORDER BY revision DESC) AS rn FROM source) WHERE rn=1;
CREATE VIEW joined AS SELECT c.*,p.name FROM canonical c LEFT JOIN product p ON c.product_code=p.code;
-- independent, synthetic approved controls for canonical source
SELECT COUNT(*)=2 AS grain_ok, COUNT(DISTINCT cohort)=COUNT(*) AS unique_ok, SUM(gross_aed)=8400000 AS gross_ok, SUM(new_customers)=12000 AS count_ok FROM canonical;
SELECT (SELECT COUNT(*) FROM joined)=(SELECT COUNT(*) FROM canonical) AS cardinality_ok,
(SELECT SUM(gross_aed) FROM joined)=(SELECT SUM(gross_aed) FROM canonical) AS sum_ok,
SUM(CASE WHEN name IS NULL THEN 1 ELSE 0 END)=0 AS all_mapped FROM joined;
SELECT name, SUM(new_customers) AS customers, SUM(gross_aed) AS gross_aed,
SUM(gross_aed-acquisition_aed-other_cost_aed) AS contribution_aed,
ROUND(100.0*SUM(gross_aed-acquisition_aed-other_cost_aed)/NULLIF(SUM(gross_aed),0),2) AS margin_pct,
ROUND(1.0*SUM(acquisition_aed)/NULLIF(SUM(new_customers),0),2) AS cac_aed,
ROUND(100.0*SUM(activated)/NULLIF(SUM(new_customers),0),2) AS activation_pct
FROM joined GROUP BY name;
