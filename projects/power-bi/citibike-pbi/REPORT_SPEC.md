# Report layout spec

## Page 1: Demand
- KPI cards: Total Trips, Avg Trip Minutes, Member Share, E-bike Share
- Line chart: Total Trips and Trips 7D Avg by dim_date[date]
- Line chart: Total Trips by fact_trips[hour], legend dim_rider[rider_type]
- Slicers: dim_date[is_weekend], fact_trips[bike_type]

## Page 2: Stations
- Map: bubbles at dim_station[lat], dim_station[lng], size = Total Trips
- Bar chart: top 10 dim_station[station] by Total Trips
- Table: station, Total Trips, Avg Trip Minutes, Member Share
- Slicer: dim_rider[rider_type]
