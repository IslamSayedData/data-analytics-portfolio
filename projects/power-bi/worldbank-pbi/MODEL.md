# Data model

- **fact_indicators** (5,208 rows): iso3, year, gdp_per_capita, life_expectancy, unemployment_pct, internet_users_pct, population
- **dim_country** (217 rows): iso3, country, region, income_group
- **dim_year** (24 rows): year

## Relationships (all many-to-one, single direction)
- fact_indicators[iso3] -> dim_country[iso3]
- fact_indicators[year] -> dim_year[year]
