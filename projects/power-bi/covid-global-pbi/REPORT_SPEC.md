# Report layout spec

## Page 1: Global picture
- KPI cards: Total Cases, Total Deaths, Crude Fatality %, Max Vaccinated %
- Area chart: Total Cases by dim_date[month]
- Clustered column: Total Deaths by dim_country[continent]
- Filled map: Deaths per Million by country
- Slicers: dim_date[year], dim_country[continent]

## Page 2: Country compare
- Bar chart: top 10 dim_country[country] by Deaths per Million
- Line chart: Cases 3M Avg by month for up to five selected countries
- Scatter: dim_country[gdp_per_capita] (x) vs Max Vaccinated % (y), size = population
- Table: country, Total Cases, Total Deaths, Crude Fatality %
- Slicer: dim_country[country] (multi-select, start with Egypt, Saudi Arabia, Morocco, Turkey)
