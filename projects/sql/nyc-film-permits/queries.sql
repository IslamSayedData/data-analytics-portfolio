-- NYC Film Permits: 8 SQL queries
-- Run in DB Browser for SQLite or sqlite3 against nyc-film-permits.db

-- Query 1: Permits by category
-- What is being filmed?
SELECT category, COUNT(*) AS permits, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM film_permits),1) AS pct FROM film_permits GROUP BY category ORDER BY permits DESC LIMIT 10;

-- Query 2: Permits by borough and event type
-- Where does filming happen?
SELECT borough, COUNT(*) AS permits, ROUND(AVG(hours),1) AS avg_hours FROM film_permits WHERE borough<>'Unknown' GROUP BY borough ORDER BY permits DESC;

-- Query 3: Permits per year
-- Is filming growing?
SELECT year, COUNT(*) AS permits FROM film_permits GROUP BY year ORDER BY year;

-- Query 4: Year-over-year change
-- How did each year compare with the last?
WITH y AS (SELECT year, COUNT(*) AS n FROM film_permits GROUP BY 1) SELECT year, n, ROUND(100.0*(n-LAG(n) OVER (ORDER BY year))/LAG(n) OVER (ORDER BY year),1) AS yoy_pct FROM y ORDER BY year;

-- Query 5: Busiest months
-- Which months are the busiest?
SELECT month, COUNT(*) AS permits, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM film_permits),1) AS pct FROM film_permits GROUP BY month ORDER BY month;

-- Query 6: Start hour profile
-- When do shoots start?
SELECT start_hour, COUNT(*) AS permits FROM film_permits GROUP BY start_hour ORDER BY start_hour;

-- Query 7: Average permit length and lead time by category
-- Which categories need the longest permits and plan furthest ahead?
SELECT category, COUNT(*) AS permits, ROUND(AVG(hours),1) AS avg_hours, ROUND(AVG(lead_days),1) AS avg_lead_days FROM film_permits GROUP BY category HAVING COUNT(*)>=200 ORDER BY avg_hours DESC;

-- Query 8: Top subcategory inside each category
-- What is the most common type within each category?
WITH c AS (SELECT category, subcategory, COUNT(*) AS n FROM film_permits GROUP BY 1,2), r AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY category ORDER BY n DESC) AS rn FROM c)
 SELECT category, subcategory, n FROM r WHERE rn=1 ORDER BY n DESC LIMIT 8;

