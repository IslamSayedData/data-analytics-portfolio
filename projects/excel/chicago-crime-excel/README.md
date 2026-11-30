# Chicago Crime 2023: Excel Dashboard on 100,000 Incidents

**Tool:** Excel  |  **Domain:** Public safety

An Excel workbook with 100,000 real incident rows, a formula-driven Analysis sheet (COUNTIFS and AVERAGEIFS) and a dashboard with KPI cards and native Excel charts. Change the data and every table and chart recalculates.

## Data

- **Dataset:** Crimes - 2001 to Present (2023 incidents, first 100,000 by date)
- **Source:** City of Chicago Data Portal
- **Size used:** 100,000 rows
- **Period:** 2023-04-05 to 2023-08-17

**Skills:** COUNTIFS, AVERAGEIFS, Native charts, KPI cards, Data cleaning

## Cleaning and preparation

1. 0 duplicate case IDs removed; 0 rows without a date dropped.
2. Text columns standardised (title case); empty locations labelled Unknown.
3. Added month, hour and weekday columns and converted arrest and domestic from TRUE/FALSE to 1/0 so averages give rates.
4. Workbook holds the earliest 100,000 incidents of 2023 in the extract, to keep the file light (2023-04-05 to 2023-08-17); it is not the full year.

## Key findings

1. Theft is the most common incident type (21,814 incidents, 22%), followed by Battery and Criminal Damage.
2. Overall arrest rate: 11.9%. Highest among large types: Narcotics at 98%; lowest: Deceptive Practice at 4%.
3. Busiest hour: 00:00 (7,421 incidents); quietest: 05:00.
4. Top location: Street (29,967).
5. Domestic incidents are 18.4% of the total.

## Screenshots

![chicago-crime-excel-dash.png](images/chicago-crime-excel-dash.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/chicago-crime-excel.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
