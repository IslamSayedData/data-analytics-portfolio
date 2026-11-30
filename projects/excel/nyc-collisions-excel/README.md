# NYC Motor Vehicle Collisions: Excel Dashboard

**Tool:** Excel  |  **Domain:** Transport safety

A formula-driven Excel dashboard on 100,000 real NYC collision reports: where and when crashes happen, what contributes to them and how many people are hurt.

## Data

- **Dataset:** Motor Vehicle Collisions - Crashes (most recent reports)
- **Source:** NYC Open Data (NYPD)
- **Size used:** 100,000 rows
- **Period:** 2025-09-22 to 2026-11-24

**Skills:** COUNTIFS, AVERAGEIFS, SUM, Native charts, Data cleaning

## Cleaning and preparation

1. 0 duplicate collision IDs removed; rows without date or time dropped.
2. Borough is blank in 3,891 reports (about 4%); they are kept under Unknown instead of guessed.
3. The first contributing-factor field is Unspecified, Unknown or Does Not Apply in 62,293 reports, so the factor chart excludes those values and should be read as a share of the specified ones.
4. Injury and fatality counts filled with 0 where blank (they count people, so blank means none recorded).
5. Workbook holds the most recent 100,000 reports in the extract.

## Key findings

1. Brooklyn has the most collisions (31,949); Queens is next.
2. Top specified factor: Driver Inattention/Distraction (11,519 reports), then Failure To Yield Right-Of-Way.
3. The data records 59,445 injuries and 262 deaths: 0.59 injuries per collision.
4. Busiest hour: 17:00 (6,197 collisions).
5. Highest injuries per collision: Bronx (0.664).

## Screenshots

![nyc-collisions-excel-dash.png](images/nyc-collisions-excel-dash.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/nyc-collisions-excel.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
