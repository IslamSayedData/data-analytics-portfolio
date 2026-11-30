# Data model

- **fact_energy** (3,872 rows): iso_code, year, electricity_generation, renewables_share_elec, fossil_share_elec, solar_share_elec, wind_share_elec, hydro_share_elec, nuclear_share_elec, coal_share_elec, gas_share_elec, carbon_intensity_elec
- **dim_country** (163 rows): iso_code, country, population
- **dim_year** (26 rows): year

## Relationships (all many-to-one, single direction)
- fact_energy[iso_code] -> dim_country[iso_code]
- fact_energy[year] -> dim_year[year]
