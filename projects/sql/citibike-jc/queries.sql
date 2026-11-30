-- Citi Bike Jersey City, October 2024: 10 SQL queries
-- Run in DB Browser for SQLite or sqlite3 against citibike-jc.db

-- Query 1: Trips and average duration by rider type
-- How do members and casual riders differ?
SELECT rider_type, COUNT(*) AS trips, ROUND(AVG(duration_min),1) AS avg_min, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM trips),1) AS share_pct
FROM trips GROUP BY rider_type ORDER BY trips DESC;

-- Query 2: Trips by hour of day and rider type
-- When is the system busiest?
SELECT CAST(strftime('%H', started_at) AS INT) AS hour, rider_type, COUNT(*) AS trips
FROM trips GROUP BY hour, rider_type ORDER BY hour, rider_type;

-- Query 3: Top 10 start stations
-- Which stations start the most trips?
SELECT start_station, COUNT(*) AS trips, ROUND(AVG(duration_min),1) AS avg_min
FROM trips GROUP BY start_station ORDER BY trips DESC LIMIT 10;

-- Query 4: Net flow per station (bikes in minus bikes out)
-- Which stations run out of bikes and which fill up?
WITH out_t AS (SELECT start_station AS station, COUNT(*) AS departures FROM trips GROUP BY 1),
     in_t  AS (SELECT end_station AS station, COUNT(*) AS arrivals FROM trips GROUP BY 1)
SELECT o.station, o.departures, COALESCE(i.arrivals,0) AS arrivals, COALESCE(i.arrivals,0)-o.departures AS net_flow
FROM out_t o LEFT JOIN in_t i ON i.station=o.station
WHERE o.departures >= 200
ORDER BY net_flow DESC;

-- Query 5: Daily trips with a 7-day moving average
-- What does demand look like over the month?
WITH d AS (SELECT DATE(started_at) AS day, COUNT(*) AS trips FROM trips GROUP BY 1)
SELECT day, trips, ROUND(AVG(trips) OVER (ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW),0) AS ma7
FROM d ORDER BY day;

-- Query 6: Weekday vs weekend by rider type
-- Do casual riders ride on weekends?
SELECT CASE WHEN strftime('%w', started_at) IN ('0','6') THEN 'Weekend' ELSE 'Weekday' END AS part_of_week,
       rider_type, COUNT(*) AS trips, ROUND(AVG(duration_min),1) AS avg_min
FROM trips GROUP BY 1,2 ORDER BY 1,2;

-- Query 7: Top 10 routes
-- Which station pairs are the most popular?
SELECT start_station, end_station, COUNT(*) AS trips
FROM trips WHERE start_station <> end_station
GROUP BY 1,2 ORDER BY trips DESC LIMIT 10;

-- Query 8: Duration bands per bike type
-- Are e-bike trips shorter or longer?
SELECT bike_type,
       CASE WHEN duration_min < 5 THEN '1. under 5' WHEN duration_min < 15 THEN '2. 5-15' WHEN duration_min < 30 THEN '3. 15-30' ELSE '4. 30+' END AS band,
       COUNT(*) AS trips,
       ROUND(100.0*COUNT(*)/SUM(COUNT(*)) OVER (PARTITION BY bike_type),1) AS pct_of_bike_type
FROM trips GROUP BY 1,2 ORDER BY 1,2;

-- Query 9: Rank stations inside rider type
-- What is each rider type's favourite start station?
WITH c AS (SELECT rider_type, start_station, COUNT(*) AS trips FROM trips GROUP BY 1,2),
     r AS (SELECT *, RANK() OVER (PARTITION BY rider_type ORDER BY trips DESC) AS rnk FROM c)
SELECT rider_type, rnk, start_station, trips FROM r WHERE rnk <= 5 ORDER BY rider_type, rnk;

