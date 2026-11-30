# Report layout spec

## Page 1: Egypt in context
- KPI cards: Egypt GDP pc, Avg Life Expectancy, Avg Internet Users %, Avg Unemployment %
- Line chart: Avg GDP per Capita by dim_year[year] for Egypt and up to four selected peers
- Bar chart: Gap to Egypt by dim_country[country] for the selected year
- Slicers: dim_country[region], dim_country[income_group], dim_year[year]

## Page 2: Global relationships
- Scatter: Avg GDP per Capita (x, log scale) vs Avg Life Expectancy (y), size = Total Population, colour = region
- Column chart: Avg Internet Users % by income_group
- Table: country, GDP pc, life expectancy, unemployment, internet users
- Slicer: dim_year[year] (single select, default 2022)
