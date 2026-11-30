# NYC Restaurant Inspections: Scores, Grades and Cuisines

**Tool:** Excel  |  **Domain:** Public health

An Excel dashboard on real NYC restaurant inspections. The raw file has one row per violation, so the first job is collapsing it to one row per inspection before any score is averaged.

## Data

- **Dataset:** DOHMH New York City Restaurant Inspection Results
- **Source:** NYC Open Data
- **Size used:** 52,732 rows
- **Period:** 2024-10-22 to 2026-11-24

**Skills:** COUNTIFS, AVERAGEIFS, Deduplication, Native charts, Data cleaning

## Cleaning and preparation

1. The raw file has one row per violation. Collapsed to one row per restaurant per inspection date, keeping the row with the highest score (the score is repeated on each violation row, so this loses nothing). 52,732 inspections.
2. Dropped 0 older records (before 2020) and 9,157 rows with no score (inspections not scored, for example before re-opening).
3. Cuisine labels shortened by removing bracketed text; borough 0 removed.
4. Missing grades labelled Not graded (a grade is only shown for some inspection types).
5. Workbook holds the most recent 100,000 inspections in the extract.

## Key findings

1. Average inspection score: 18.2 (lower is better; under 14 earns an A).
2. 53% of inspections ended with grade A; 32% were not graded.
3. Worst average score among large cuisines: Indian (23.5); best: Middle Eastern (20.3).
4. Manhattan has the most inspections (19,965).
5. 26,692 different restaurants appear.

## Screenshots

![nyc-restaurant-inspections-excel-dash.png](images/nyc-restaurant-inspections-excel-dash.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/nyc-restaurant-inspections-excel.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
