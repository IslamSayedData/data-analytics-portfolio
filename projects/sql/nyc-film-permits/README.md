# NYC Film Permits: Where and When the City Becomes a Set

**Tool:** SQL  |  **Domain:** Media

A SQLite database of recent NYC film permits. Eight queries look at categories, boroughs, yearly change, seasonality, start times and how far ahead productions apply.

## Data

- **Dataset:** NYC Film Permits (full file as served by the API)
- **Source:** NYC Open Data
- **Size used:** 19,846 rows
- **Period:** 2023-01-01 to 2026-08-29

**Skills:** LAG, ROW_NUMBER, Date parts, Conditional aggregation, Data cleaning

## Cleaning and preparation

1. Source file: all 20,581 permit events the API returned (2023-01-01 to 2026-08-29).
2. 0 duplicate event IDs removed; 610 rows without start or end time dropped.
3. 125 permits with zero or negative length or longer than 14 days dropped as entry errors.
4. Lead time (days between entry and start) set to missing when negative or over a year.

## Key findings

1. Television is the largest category (41% of permits).
2. Manhattan hosts the most permits (9,856); Staten Island the fewest (153).
3. Busiest year in the extract: 2024 with 6,158 permits.
4. Busiest month: 4 (share 11.7%).
5. Most common start hour: 06:00.

## Screenshots

![nyc-film-permits-a.png](images/nyc-film-permits-a.png)
![nyc-film-permits-b.png](images/nyc-film-permits-b.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/nyc-film-permits.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
