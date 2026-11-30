# IMDb Movies 1950-2024: Ratings, Genres and Decades Dashboard

**Tool:** Power BI  |  **Domain:** Entertainment

A streaming-catalogue analyst wants to see how ratings changed across decades and genres and which movies deserve attention. A movie can belong to several genres, so the model needs a genre bridge table, which is the main modelling lesson of this project. The cleaned CSVs are not redistributed because IMDb's terms allow personal, non-commercial use only: the package holds the model, DAX and step-by-step instructions, and the data comes from IMDb's own dataset page.

## Data

- **Dataset:** IMDb non-commercial datasets: title.basics + title.ratings
- **Source:** IMDb Datasets
- **Size used:** 17,906 rows
- **Period:** 1950-2024 releases

**Skills:** Many-to-many bridge table, Weighted averages in DAX, TOPN, Star schema, Report design

## Cleaning and preparation

1. Movies only (title type movie), adult titles removed, joined to ratings.
2. Kept movies with 5,000+ votes so ratings are not driven by a few voters, releases 1950-2024, runtime 40 to 300 minutes.
3. Genres split from the comma list into a bridge table (one row per movie and genre).
4. Weighted rating uses votes as weights; simple average shown alongside it.

## Key findings

1. 17,906 movies; average rating 6.48.
2. Average rating by decade: 7.22 in the 1950s to 6.23 in the 2020s.
3. Highest-rated genre (200+ movies): Documentary (7.36).
4. Top-rated movie: The Shawshank Redemption (9.3).

## Screenshots

![imdb-pbi-preview1.png](images/imdb-pbi-preview1.png)
![imdb-pbi-preview2.png](images/imdb-pbi-preview2.png)
![imdb-pbi-dashboard-1.png](images/imdb-pbi-dashboard-1.png)
![imdb-pbi-dashboard-2.png](images/imdb-pbi-dashboard-2.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/imdb-pbi.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
