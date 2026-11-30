# Report layout spec

## Page 1: Overview
- Four KPI cards: Total Trips, Total Revenue, Avg Fare per Trip, Tip % (card)
- Line chart: Total Trips by dim_date[date]
- Column chart: Total Trips by dim_hour[hour], legend dim_hour[daypart]
- Donut chart: Total Trips by dim_payment[payment_name]
- Slicers: dim_zone[borough], dim_date[is_weekend]

## Page 2: Where and when
- Bar chart: top 10 dim_zone[zone] by Total Trips
- Matrix: dim_date[day_name] rows by dim_hour[daypart] columns, values Total Trips, conditional-format background
- Scatter: Avg Trip Miles (x) vs Avg Fare per Trip (y) by dim_zone[borough]
- Table: zone, Total Trips, Revenue per Mile, Trips Share of Total
- Slicer: dim_payment[payment_name]
