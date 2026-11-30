# Report layout spec

## Page 1: World mix
- KPI cards: Total Generation TWh, Renewables Share %, Fossil Share %, Carbon Intensity
- Stacked area: Total Generation TWh by year split by source (use the share measures)
- Line chart: Renewables Share % by dim_year[year]
- Slicer: dim_country[country], dim_year[year]

## Page 2: Country compare
- Bar chart: top 15 countries by Renewables Share % for the selected year (filter Total Generation TWh above 100)
- Scatter: Total Generation TWh (x, log) vs Carbon Intensity (y) by country
- Line chart: Renewables Share % for Egypt, Morocco, Saudi Arabia, Turkey
- Table: country, Total Generation TWh, Renewables Share %, Solar Share %
