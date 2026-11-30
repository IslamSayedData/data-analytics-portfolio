# COVID-19 Worldwide 2020-2023: Waves, Regions and Wealth Dashboard

**Tool:** Power BI  |  **Domain:** Public health

A public-health team wants to see how COVID-19 waves differed across regions, whether wealth and vaccination changed outcomes, and how Egypt compares with nearby countries. Daily country data is summarised to months so the report stays fast.

## Data

- **Dataset:** Our World in Data COVID-19 dataset
- **Source:** Our World in Data (GitHub)
- **Size used:** 11,305 rows
- **Period:** Jan 2020 to Dec 2023

**Skills:** Star schema, Time intelligence DAX, Map visuals, Data cleaning, Report design

## Cleaning and preparation

1. Removed regional and income-group aggregate rows (iso codes starting with OWID) so countries are not double counted.
2. Daily data summed to country-month; negative daily corrections set to missing before summing.
3. Country attributes (population, median age, GDP per capita) taken from each country's latest record.
4. Crude fatality here is deaths divided by reported cases; it depends on testing and is not an infection fatality rate.

## Key findings

1. Global peak month for new cases: 2022-01 (94.7M).
2. Highest reported deaths by continent: Europe (2.09M).
3. Top country by reported deaths: United States (1,164,476).
4. 237 countries and territories across 48 months.

## Screenshots

![covid-global-pbi-preview1.png](images/covid-global-pbi-preview1.png)
![covid-global-pbi-preview2.png](images/covid-global-pbi-preview2.png)
![covid-global-pbi-dashboard-1.png](images/covid-global-pbi-dashboard-1.png)
![covid-global-pbi-dashboard-2.png](images/covid-global-pbi-dashboard-2.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/covid-global-pbi.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
