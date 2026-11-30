# IMDb Movies: Ratings, Genres and Runtime

**Tool:** SQL  |  **Domain:** Entertainment

A two-table SQLite database built from the IMDb public datasets. Nine queries cover decade trends, genre ratings (through a bridge table), runtime bands, ranking inside groups and rating versus the average. The database is not redistributed because IMDb's terms allow personal, non-commercial use only: the download holds the queries and README, and the data comes from IMDb's own dataset page.

## Data

- **Dataset:** IMDb non-commercial datasets: title.basics + title.ratings
- **Source:** IMDb Datasets
- **Size used:** 44,980 rows
- **Period:** 1950-2024 releases

**Skills:** Joins with a bridge table, ROW_NUMBER, Window AVG, Conditional bands, Data cleaning

## Cleaning and preparation

1. Started with 762,073 titles of type movie; 352,413 have a rating record.
2. 4,737 adult titles removed.
3. Kept movies with at least 1,000 votes so averages are not driven by a handful of ratings (49,603).
4. Kept releases 1950-2024 with runtime 40-300 minutes: 44,980 movies.
5. Genres split into a bridge table (movie_genres) so one movie can count in several genres; main_genre is the first listed genre.

## Key findings

1. The average rating moves from 6.65 in the 1950s to 6.05 in the 2020s, while the number of movies per decade grows from 1,630 to 7,920.
2. Highest-rated genre (300+ movies): Documentary at 7.20; lowest of those listed: Crime.
3. Top well-known movie (50,000+ votes): The Shawshank Redemption (1994, 9.3).
4. Runtime band with the best average rating: 150+ minutes at 6.83; under 80 minutes averages 5.87.
5. The most-voted movie is The Shawshank Redemption with 3,268,579 votes.

## Screenshots

![imdb-movies-a.png](images/imdb-movies-a.png)
![imdb-movies-b.png](images/imdb-movies-b.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/imdb-movies.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
