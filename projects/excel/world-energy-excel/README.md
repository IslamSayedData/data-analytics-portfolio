# World Electricity Mix: Renewables vs Fossil, Excel Dashboard

**Tool:** Excel  |  **Domain:** Energy

An Excel dashboard on how countries generate electricity. Formula-driven tables track the renewables and fossil shares over time and rank countries by solar share and generation.

## Data

- **Dataset:** Our World in Data energy dataset
- **Source:** Our World in Data (GitHub)
- **Size used:** 3,872 rows
- **Period:** 2000 to 2025

**Skills:** AVERAGEIFS, SUMIFS, Native line charts, Data cleaning, KPI cards

## Cleaning and preparation

1. Removed 17,828 rows that are regions or income groups (no ISO country code) and years before 2000, so each row is one country in one year.
2. Dropped country-years with no electricity generation or renewables share, and tiny systems (under 1 TWh).
3. Shares rounded to two decimals.
4. Note: the yearly line is the simple average across countries (each country counts equally), not a world total.

## Key findings

1. The average renewables share across countries moves from 33.0% in 2000 to 44.7% in 2025.
2. The average fossil share moves from 61.1% to 47.9%.
3. Highest average solar share (15+ years): Namibia (8.6%).
4. Largest total generation since 2000: China (138,106 TWh).
5. Egypt: renewables share 19.4% in 2000 and 13.0% in 2025.

## Screenshots

![world-energy-excel-dash.png](images/world-energy-excel-dash.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/world-energy-excel.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
