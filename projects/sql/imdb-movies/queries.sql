-- IMDb Movies 1950-2024: 9 SQL queries
-- Run in DB Browser for SQLite or sqlite3 against imdb-movies.db

-- Query 1: Movies, average rating and votes by decade
-- How has the catalogue and its average rating changed?
SELECT decade, COUNT(*) AS movies, ROUND(AVG(rating),2) AS avg_rating, ROUND(AVG(runtime_min),0) AS avg_runtime FROM movies GROUP BY decade ORDER BY decade;

-- Query 2: Average rating by genre (every genre a movie carries)
-- Which genres are rated highest?
SELECT g.genre, COUNT(*) AS movies, ROUND(AVG(m.rating),2) AS avg_rating FROM movie_genres g JOIN movies m ON m.movie_id=g.movie_id GROUP BY g.genre HAVING COUNT(*)>=300 ORDER BY avg_rating DESC LIMIT 12;

-- Query 3: Top 10 movies by rating, 50,000+ votes
-- What are the best-rated well-known movies?
SELECT title, year, rating, votes FROM movies WHERE votes>=50000 ORDER BY rating DESC, votes DESC LIMIT 10;

-- Query 4: Best movie per decade (window)
-- Which movie tops each decade?
WITH r AS (SELECT decade, title, year, rating, votes, ROW_NUMBER() OVER (PARTITION BY decade ORDER BY rating DESC, votes DESC) AS rn FROM movies WHERE votes>=25000)
 SELECT decade, title, year, rating FROM r WHERE rn=1 ORDER BY decade;

-- Query 5: Does length matter? Rating by runtime band
-- Are longer movies rated higher?
SELECT CASE WHEN runtime_min<80 THEN '1. under 80' WHEN runtime_min<100 THEN '2. 80-99' WHEN runtime_min<120 THEN '3. 100-119' WHEN runtime_min<150 THEN '4. 120-149' ELSE '5. 150+' END AS runtime_band,
 COUNT(*) AS movies, ROUND(AVG(rating),2) AS avg_rating FROM movies GROUP BY runtime_band ORDER BY runtime_band;

-- Query 6: Rating distribution
-- What does the typical rating look like?
SELECT CAST(rating AS INT) AS rating_floor, COUNT(*) AS movies, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM movies),1) AS pct FROM movies GROUP BY rating_floor ORDER BY rating_floor;

-- Query 7: Genre share by decade
-- Which genres grew over time?
SELECT m.decade, g.genre, COUNT(*) AS movies, ROUND(100.0*COUNT(*)/SUM(COUNT(*)) OVER (PARTITION BY m.decade),1) AS share_pct
 FROM movie_genres g JOIN movies m ON m.movie_id=g.movie_id WHERE g.genre IN ('Drama','Comedy','Action','Horror','Documentary') GROUP BY m.decade, g.genre ORDER BY g.genre, m.decade;

-- Query 8: Most-voted movies
-- Which titles attract the most votes?
SELECT title, year, rating, votes FROM movies ORDER BY votes DESC LIMIT 10;

-- Query 9: Rating vs the genre average (window)
-- Which Drama movies beat the Drama average by the most?
WITH x AS (SELECT title, year, rating, votes, AVG(rating) OVER () AS genre_avg FROM movies WHERE main_genre='Drama' AND votes>=100000)
 SELECT title, year, rating, ROUND(rating-genre_avg,2) AS above_avg FROM x ORDER BY above_avg DESC LIMIT 10;

