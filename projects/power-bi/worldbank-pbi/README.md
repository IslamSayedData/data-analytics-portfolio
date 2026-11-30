# World Development Indicators: Egypt vs the World Dashboard

**Tool:** Power BI  |  **Domain:** Economics

A development-policy analyst wants to place Egypt next to other countries on income, health, jobs and connectivity, and to see how those measures relate. The World Bank API returns each indicator separately, so the first step is merging five indicators into one country-year table.

## Data

- **Dataset:** World Development Indicators (GDP per capita, life expectancy, unemployment, internet users, population)
- **Source:** World Bank Open Data API
- **Size used:** 5,208 rows
- **Period:** 2000 to 2023

**Skills:** Merging indicators, Star schema, Benchmark measures, Scatter analysis, Data cleaning

## Cleaning and preparation

1. Five indicators downloaded separately and merged on country code and year (6,264 rows before filtering).
2. Removed 1,056 rows that are regional or income aggregates (for example World, Arab World) so only countries remain.
3. Kept country-years with at least two indicators present; missing values stay empty (never filled with zero).
4. Country names follow the World Bank (Egypt is 'Egypt, Arab Rep.'); region and income group from the World Bank classification.

## Key findings

1. Egypt's GDP per capita moved from $1,366 (2000) to $3,457 (2023), nominal US dollars.
2. Average life expectancy in 2022 rises from 62.0 years (Low income) to 79.2 (High income).
3. Egypt internet users: 0.6% to 74.0% of the population.
4. 217 countries are in the model.

## Screenshots

![worldbank-pbi-preview1.png](images/worldbank-pbi-preview1.png)
![worldbank-pbi-preview2.png](images/worldbank-pbi-preview2.png)
![worldbank-pbi-dashboard-1.png](images/worldbank-pbi-dashboard-1.png)
![worldbank-pbi-dashboard-2.png](images/worldbank-pbi-dashboard-2.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/worldbank-pbi.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
