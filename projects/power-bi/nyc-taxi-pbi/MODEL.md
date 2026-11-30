# Data model

- **fact_trips** (164,535 rows): date, hour, zone_id, payment_type, trips, fare, tips, revenue, miles, passengers
- **dim_date** (31 rows): date, day_name, weekday_no, is_weekend
- **dim_hour** (24 rows): hour, daypart
- **dim_zone** (265 rows): zone_id, borough, zone, service_zone
- **dim_payment** (7 rows): payment_type, payment_name

## Relationships (all many-to-one, single direction)
- fact_trips[date] -> dim_date[date]
- fact_trips[hour] -> dim_hour[hour]
- fact_trips[zone_id] -> dim_zone[zone_id]
- fact_trips[payment_type] -> dim_payment[payment_type]
