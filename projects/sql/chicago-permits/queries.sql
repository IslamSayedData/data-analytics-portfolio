-- Chicago Building Permits: 8 SQL queries
-- Run in DB Browser for SQLite or sqlite3 against chicago-permits.db

-- Query 1: Permits by type
-- Which permit types dominate?
SELECT permit_type, COUNT(*) AS permits, ROUND(AVG(total_fee),0) AS avg_fee FROM permits GROUP BY permit_type ORDER BY permits DESC LIMIT 10;

-- Query 2: Median-style processing time by type (percentiles via NTILE)
-- How long do permits take, by type?
WITH r AS (SELECT permit_type, processing_days, NTILE(4) OVER (PARTITION BY permit_type ORDER BY processing_days) AS qt FROM permits WHERE processing_days IS NOT NULL),
 big AS (SELECT permit_type FROM r GROUP BY 1 HAVING COUNT(*)>=500)
 SELECT permit_type, COUNT(*) AS permits, ROUND(AVG(processing_days),1) AS avg_days, ROUND(MAX(CASE WHEN qt=2 THEN processing_days END),0) AS median_days, ROUND(MAX(CASE WHEN qt=3 THEN processing_days END),0) AS p75_days
 FROM r WHERE permit_type IN (SELECT permit_type FROM big) GROUP BY permit_type ORDER BY median_days DESC;

-- Query 3: Applications per month
-- How does demand move through the year?
SELECT substr(applied,1,7) AS month, COUNT(*) AS applications FROM permits GROUP BY month ORDER BY month;

-- Query 4: Month-over-month change
-- Which months jump or drop?
WITH m AS (SELECT substr(applied,1,7) AS month, COUNT(*) AS n FROM permits GROUP BY 1)
 SELECT month, n, ROUND(100.0*(n-LAG(n) OVER (ORDER BY month))/LAG(n) OVER (ORDER BY month),1) AS mom_pct FROM m ORDER BY month;

-- Query 5: Share of permits issued
-- What happens to applications?
SELECT status, COUNT(*) AS permits, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM permits),1) AS pct FROM permits GROUP BY status ORDER BY permits DESC;

-- Query 6: Reported cost bands for new construction
-- How big are construction projects?
SELECT CASE WHEN reported_cost<10000 THEN '1. under 10k' WHEN reported_cost<100000 THEN '2. 10k-100k' WHEN reported_cost<1000000 THEN '3. 100k-1M' ELSE '4. over 1M' END AS cost_band, COUNT(*) AS permits, ROUND(AVG(processing_days),1) AS avg_days
 FROM permits WHERE reported_cost>0 GROUP BY cost_band ORDER BY cost_band;

-- Query 7: Top wards by permits with rank
-- Which wards file the most permits?
SELECT ward, COUNT(*) AS permits, ROUND(SUM(total_fee)/1e3,0) AS fees_k, RANK() OVER (ORDER BY COUNT(*) DESC) AS rnk FROM permits WHERE ward IS NOT NULL GROUP BY ward ORDER BY permits DESC LIMIT 10;

-- Query 8: Slowest 1% of permits
-- How long is the long tail?
WITH r AS (SELECT permit_type, processing_days, NTILE(100) OVER (ORDER BY processing_days) AS pctile FROM permits WHERE processing_days IS NOT NULL)
 SELECT permit_type, COUNT(*) AS in_slowest_1pct, ROUND(AVG(processing_days),0) AS avg_days FROM r WHERE pctile=100 GROUP BY permit_type ORDER BY in_slowest_1pct DESC LIMIT 8;

