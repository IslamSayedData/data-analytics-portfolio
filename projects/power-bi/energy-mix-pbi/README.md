# World Electricity Mix: Renewables Transition Dashboard

**Tool:** Power BI  |  **Domain:** Energy

An energy analyst wants to track how fast countries move from fossil to renewable electricity, and see how Egypt compares. Averaging each country's share equally would let tiny systems distort the global picture, so the measures weight shares by electricity generated.

## Data

- **Dataset:** Our World in Data energy dataset
- **Source:** Our World in Data (GitHub)
- **Size used:** 3,872 rows
- **Period:** 2000 to 2025

**Skills:** DAX weighted averages, Star schema, Scatter and map visuals, Data cleaning, Report design

## Cleaning and preparation

1. Removed rows without an ISO country code (regions and groups) and years before 2000 (19,505 rows).
2. Dropped country-years with no generation figure or under 1 TWh.
3. Share measures are generation-weighted (SUMX of generation times share, divided by total), which is the correct way to combine country shares.
4. Shares rounded to two decimals.

## Key findings

1. Average renewables share across countries: 33.0% in 2000 to 44.7% in 2025; fossil from 61.1% to 47.9%.
2. Highest renewables share among countries above 200 TWh in 2025: Brazil (87%).
3. Egypt: renewables 19.4% in 2000, 13.0% in 2025.
4. 163 countries in the model.

## Screenshots

![energy-mix-pbi-preview1.png](images/energy-mix-pbi-preview1.png)
![energy-mix-pbi-preview2.png](images/energy-mix-pbi-preview2.png)
![energy-mix-pbi-dashboard-1.png](images/energy-mix-pbi-dashboard-1.png)
![energy-mix-pbi-dashboard-2.png](images/energy-mix-pbi-dashboard-2.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/energy-mix-pbi.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
