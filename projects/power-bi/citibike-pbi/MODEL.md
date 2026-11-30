# Data model

- **fact_trips** (64,354 rows): date, hour, station, rider_type, bike_type, trips, minutes
- **dim_date** (31 rows): date, day_name, is_weekend
- **dim_station** (83 rows): station, lat, lng
- **dim_rider** (2 rows): rider_type

## Relationships (all many-to-one, single direction)
- fact_trips[date] -> dim_date[date]
- fact_trips[station] -> dim_station[station]
- fact_trips[rider_type] -> dim_rider[rider_type]
