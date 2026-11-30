# Seattle Police Offenses: Where and When

**Tool:** SQL  |  **Domain:** Public safety

A SQLite database of Seattle police offence records. Eight queries cover categories, precincts, neighborhoods, time-of-day patterns, reporting delay and the offence mix by precinct.

## Data

- **Dataset:** SPD Crime Data: 2008 to present (50,000-row extract)
- **Source:** City of Seattle Open Data
- **Size used:** 49,930 rows
- **Period:** 2008-01-01 to 2026-11-25

**Skills:** ROW_NUMBER, Window percentages, Subqueries, Date parts, Data cleaning

## Cleaning and preparation

1. Extract: 50,000 rows as returned by the open-data API (not a random sample, so counts describe this extract). Period covered: 2008-01-01 to 2026-11-25.
2. 0 duplicate offense IDs removed; 0 rows with no offence or report date dropped.
3. Reporting delay (days from offence to report) set to missing when negative or over a year.
4. Empty precinct, neighborhood and category values labelled Unknown rather than dropped.

## Key findings

1. Property Crime is the largest offence category (52% of the extract).
2. Busiest precinct: North (31% of offences).
3. Top neighborhood: - (23,405).
4. Peak hour is 00:00; busiest weekday is Fri.
5. Slowest category to be reported: All Other (average 4.5 days).

## Screenshots

![seattle-crime-a.png](images/seattle-crime-a.png)
![seattle-crime-b.png](images/seattle-crime-b.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/seattle-crime.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
