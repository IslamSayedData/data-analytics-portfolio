# Los Angeles Crime: Excel Dashboard on 100,000 Reports

**Tool:** Excel  |  **Domain:** Public safety

An Excel dashboard on 100,000 real Los Angeles crime reports with formula-driven tables and native charts.

## Data

- **Dataset:** Crime Data from 2020 to Present (first 100,000 rows of the API extract)
- **Source:** City of Los Angeles Open Data (LAPD)
- **Size used:** 100,000 rows
- **Period:** 2020-01-01 to 2020-12-31

**Skills:** COUNTIFS, AVERAGEIFS, Native charts, Data cleaning, KPI cards

## Cleaning and preparation

1. 0 duplicate report numbers removed.
2. Victim age of 0 or negative or over 100 is a data-entry placeholder; 24,490 such values set to blank so the average age is real.
3. Victim sex limited to M, F or Unknown/Other (the raw field has several stray codes).
4. Added year, month and hour (from the 24-hour time field).
5. Workbook holds the first 100,000 rows the API returns (not a random sample, so it describes this extract).

## Key findings

1. Vehicle - Stolen is the most common type (10,741 reports, 11%).
2. Busiest area: Pacific (11,574).
3. Peak hour: 12:00; quietest: 05:00.
4. Average victim age is 39.7; the youngest average among large types is Intimate Partner - Aggravated Assault (34.0).
5. Reports span 2020 to 2020.

## Screenshots

![la-crime-excel-dash.png](images/la-crime-excel-dash.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/la-crime-excel.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
