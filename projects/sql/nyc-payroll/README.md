# NYC Payroll: Overtime and Pay Concentration

**Tool:** SQL  |  **Domain:** Public sector

A SQLite database of one fiscal year of NYC payroll records. Nine queries cover agency pay bills, overtime, salary quartiles, seniority and how concentrated pay is.

## Data

- **Dataset:** NYC Citywide Payroll Data, fiscal year 2023
- **Source:** NYC Open Data
- **Size used:** 96,859 rows
- **Period:** FY2023

**Skills:** NTILE, ROW_NUMBER, CTEs, Aggregation, Data cleaning

## Cleaning and preparation

1. Scope: the first 100,000 rows the open-data API returns for FY2023 (a fraction of the full file, grouped by agency), so results describe this extract, not the whole city workforce.
2. 694 exact duplicate employee rows removed.
3. 2,447 rows without a standard pay basis (per Annum, per Hour, per Day) or with negative pay dropped.
4. Agency, title and borough text trimmed and upper-cased so groups match.
5. Total pay = regular gross + overtime + other pay.
6. 96,859 of 100,000 rows kept. Names are not stored in the project database.

## Key findings

1. Department Of Correction has the largest pay bill at $1,103M across 10,136 employees.
2. Overtime is 26.5% of pay at Department Of Correction, the highest share among agencies with 500+ staff.
3. The top 10% of earners receive 33.0% of total pay; the bottom half receives 4.6%.
4. Average base salary goes from $66,723 (0-1 years) to $87,995 (20+ years).
5. 5,216 workers in the top 8 agencies logged more than 500 overtime hours.

## Screenshots

![nyc-payroll-agency-ot.png](images/nyc-payroll-agency-ot.png)
![nyc-payroll-tenure-decile.png](images/nyc-payroll-tenure-decile.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/nyc-payroll.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
