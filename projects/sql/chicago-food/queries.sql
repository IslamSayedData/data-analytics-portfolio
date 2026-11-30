-- Chicago Food Inspections: 9 SQL queries
-- Run in DB Browser for SQLite or sqlite3 against chicago-food.db

-- Query 1: Results overall
-- How many inspections pass, fail or pass with conditions?
SELECT result, COUNT(*) AS inspections, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM inspections),1) AS pct FROM inspections GROUP BY result ORDER BY inspections DESC;

-- Query 2: Fail rate by facility type (20+ inspections)
-- Which kinds of places fail most?
SELECT facility_type, COUNT(*) AS inspections, ROUND(100.0*SUM(result='Fail')/COUNT(*),1) AS fail_pct FROM inspections GROUP BY facility_type HAVING COUNT(*)>=300 ORDER BY fail_pct DESC LIMIT 10;

-- Query 3: Fail rate by risk category
-- Do higher-risk places fail more?
SELECT risk, COUNT(*) AS inspections, ROUND(100.0*SUM(result='Fail')/COUNT(*),1) AS fail_pct, ROUND(AVG(violation_count),1) AS avg_violations FROM inspections WHERE risk IN ('1','2','3') GROUP BY risk ORDER BY risk;

-- Query 4: Monthly inspections and fail rate
-- Is there a seasonal pattern?
SELECT substr(inspection_date,1,7) AS month, COUNT(*) AS inspections, ROUND(100.0*SUM(result='Fail')/COUNT(*),1) AS fail_pct FROM inspections GROUP BY month ORDER BY month;

-- Query 5: Fail rate by inspection type
-- Do complaint inspections find more problems than routine ones?
SELECT inspection_type, COUNT(*) AS inspections, ROUND(100.0*SUM(result='Fail')/COUNT(*),1) AS fail_pct, ROUND(AVG(violation_count),1) AS avg_violations FROM inspections GROUP BY inspection_type HAVING COUNT(*)>=500 ORDER BY fail_pct DESC LIMIT 8;

-- Query 6: Repeat failers
-- Which businesses failed more than once in the data?
SELECT business, COUNT(*) AS failed_inspections, MIN(inspection_date) AS first_fail, MAX(inspection_date) AS last_fail FROM inspections WHERE result='Fail' GROUP BY business HAVING COUNT(*)>=3 ORDER BY failed_inspections DESC LIMIT 10;

-- Query 7: ZIP codes with the highest fail rate
-- Where are the problem areas?
SELECT zip, COUNT(*) AS inspections, ROUND(100.0*SUM(result='Fail')/COUNT(*),1) AS fail_pct FROM inspections WHERE zip IS NOT NULL GROUP BY zip HAVING COUNT(*)>=300 ORDER BY fail_pct DESC LIMIT 10;

-- Query 8: Next-inspection result after a fail (LEAD)
-- What happens at the next inspection after a fail?
WITH s AS (SELECT business, zip, inspection_date, result, LEAD(result) OVER (PARTITION BY business, zip ORDER BY inspection_date) AS next_result FROM inspections)
   SELECT next_result, COUNT(*) AS cases, ROUND(100.0*COUNT(*)/SUM(COUNT(*)) OVER (),1) AS pct FROM s WHERE result='Fail' AND next_result IS NOT NULL GROUP BY next_result ORDER BY cases DESC;

-- Query 9: Violations per inspection by year
-- Are inspections finding more or fewer violations?
SELECT year, COUNT(*) AS inspections, ROUND(AVG(violation_count),2) AS avg_violations FROM inspections GROUP BY year ORDER BY year;

