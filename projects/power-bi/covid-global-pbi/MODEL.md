# Data model

- **fact_covid** (11,305 rows): month, iso_code, new_cases, new_deaths, vax_pct
- **dim_country** (237 rows): iso_code, country, continent, population, median_age, gdp_per_capita
- **dim_date** (48 rows): month, year

## Relationships (all many-to-one, single direction)
- fact_covid[month] -> dim_date[month]
- fact_covid[iso_code] -> dim_country[iso_code]
