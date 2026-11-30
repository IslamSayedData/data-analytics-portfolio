# Chicago Building Permits: Speed and Demand

**Tool:** SQL  |  **Domain:** Urban planning

A SQLite database of recent Chicago building permit applications. Eight queries measure which permits are most common, how long each type takes (with NTILE percentiles), monthly demand and the slow tail.

## Data

- **Dataset:** Chicago Building Permits (most recent 100,000 applications)
- **Source:** City of Chicago Data Portal
- **Size used:** 99,651 rows
- **Period:** 2023-09-26 to 2026-11-26

**Skills:** NTILE percentiles, LAG, RANK, Conditional aggregation, Data cleaning

## Cleaning and preparation

1. Extract: the 100,000 most recent applications (2023-09-26 to 2026-11-26).
2. 0 duplicate IDs removed; 349 rows without an application date dropped.
3. Processing time below 0 or above 1,500 days set to missing (0 rows including permits not yet issued), so averages are not distorted.
4. Permit type labels cleaned (prefix removed, title case).

## Key findings

1. Permit – Express Permit Program is the most common permit type (64,101, 64% of the extract).
2. Slowest type by median: New Construction at 49 days (75th percentile 105).
3. Issued permits are 73% of applications; the rest are in review, closed, cancelled or similar states.
4. Busiest month: 2024-08 with 3,123 applications.
5. Ward 42 files the most permits (9,167).

## Screenshots

![chicago-permits-a.png](images/chicago-permits-a.png)
![chicago-permits-b.png](images/chicago-permits-b.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/chicago-permits.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
