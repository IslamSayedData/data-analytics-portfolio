-- Seattle Police Offenses: 8 SQL queries
-- Run in DB Browser for SQLite or sqlite3 against seattle-crime.db

-- Query 1: Offenses by category
-- What are the most common offence categories?
SELECT category, COUNT(*) AS offenses, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM offenses),1) AS pct FROM offenses GROUP BY category ORDER BY offenses DESC LIMIT 10;

-- Query 2: Offenses by precinct
-- Which precincts see the most?
SELECT precinct, COUNT(*) AS offenses, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM offenses),1) AS pct FROM offenses GROUP BY precinct ORDER BY offenses DESC;

-- Query 3: Top neighborhoods
-- Where are offences concentrated?
SELECT neighborhood, COUNT(*) AS offenses FROM offenses WHERE neighborhood<>'Unknown' GROUP BY neighborhood ORDER BY offenses DESC LIMIT 10;

-- Query 4: Offenses by hour of day
-- When do offences happen?
SELECT hour, COUNT(*) AS offenses FROM offenses GROUP BY hour ORDER BY hour;

-- Query 5: Weekday profile
-- Which days are busiest?
SELECT CASE weekday WHEN 0 THEN 'Mon' WHEN 1 THEN 'Tue' WHEN 2 THEN 'Wed' WHEN 3 THEN 'Thu' WHEN 4 THEN 'Fri' WHEN 5 THEN 'Sat' ELSE 'Sun' END AS day, COUNT(*) AS offenses FROM offenses GROUP BY weekday ORDER BY weekday;

-- Query 6: Top 3 sub-categories in each category (window)
-- What drives each category?
WITH c AS (SELECT category, sub_category, COUNT(*) AS n FROM offenses GROUP BY 1,2), r AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY category ORDER BY n DESC) AS rn FROM c)
 SELECT category, sub_category, n FROM r WHERE rn<=3 AND category IN (SELECT category FROM offenses GROUP BY 1 ORDER BY COUNT(*) DESC LIMIT 4) ORDER BY category, rn;

-- Query 7: Reporting delay by category
-- How long do victims take to report?
SELECT category, COUNT(*) AS offenses, ROUND(AVG(report_lag_days),1) AS avg_lag_days, ROUND(100.0*SUM(report_lag_days<1)/COUNT(report_lag_days),1) AS reported_within_1_day_pct FROM offenses WHERE report_lag_days IS NOT NULL GROUP BY category HAVING COUNT(*)>=200 ORDER BY avg_lag_days DESC LIMIT 8;

-- Query 8: Crime against person, property or society by precinct
-- How does the mix differ by precinct?
SELECT precinct, crime_against, COUNT(*) AS offenses, ROUND(100.0*COUNT(*)/SUM(COUNT(*)) OVER (PARTITION BY precinct),1) AS pct_in_precinct FROM offenses WHERE precinct<>'Unknown' AND crime_against IN ('PERSON','PROPERTY','SOCIETY') GROUP BY precinct, crime_against ORDER BY precinct, crime_against;

