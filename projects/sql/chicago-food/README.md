# Chicago Food Inspections: What Makes a Place Fail

**Tool:** SQL  |  **Domain:** Public health

A SQLite database of recent Chicago food inspections. Nine queries compare facility types, risk levels and inspection types, then follow businesses across repeat inspections with LEAD.

## Data

- **Dataset:** Chicago Food Inspections (most recent 100,000 rows)
- **Source:** City of Chicago Data Portal
- **Size used:** 83,895 rows
- **Period:** 2021-04-16 to 2026-11-25

**Skills:** LEAD / window functions, CTEs, Conditional aggregation, Text parsing, Data cleaning

## Cleaning and preparation

1. Extract: the most recent 100,000 inspection rows (2021-04-16 to 2026-11-25).
2. 0 duplicate inspection IDs removed.
3. 16,105 inspections with no clear outcome (for example out of business, no entry, not ready) excluded, leaving Pass, Pass w/ Conditions and Fail.
4. Violation counts parsed from the free-text violations field (one entry per ' | ' separator).
5. Risk category simplified to 1, 2 or 3 (high to low risk is 1 to 3).

## Key findings

1. 22.9% of inspections in the extract end in a Fail.
2. Highest fail rate by facility type: Liquor at 31.0% (323 inspections).
3. By risk category, fail rates are risk 1: 22.8%, risk 2: 22.7%, risk 3: 23.9%.
4. Complaint inspections fail 37.4% of the time, against 8.2% for License Re-Inspection.
5. After a fail, the next inspection of the same business is a Fail again 15.5% of the time.
6. Subway has the most failed inspections in the data (165).

## Screenshots

![chicago-food-a.png](images/chicago-food-a.png)
![chicago-food-b.png](images/chicago-food-b.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/chicago-food.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
