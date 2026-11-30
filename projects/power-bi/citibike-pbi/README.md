# Citi Bike Jersey City October 2024: Demand and Stations Dashboard

**Tool:** Power BI  |  **Domain:** Transport

A bike-share operator wants to see when the system is busiest, how members and casual riders differ and which stations carry the most trips, so bikes and staff can be placed where they are needed.

## Data

- **Dataset:** Citi Bike trip data, Jersey City, October 2024
- **Source:** Citi Bike System Data
- **Size used:** 118,147 rows
- **Period:** Oct 2024

**Skills:** Star schema, Time intelligence DAX, Map visuals, Data reduction, Report design

## Cleaning and preparation

1. 118,307 raw trips; duplicates and trips under 1 minute or over 3 hours removed (docking errors and unreturned bikes).
2. Trips without a start station dropped so every trip maps to the station table.
3. Summarised to date, hour, station, rider type and bike type to keep the model small; minutes are summed so averages stay exact.
4. Station coordinates are the median of its recorded starts.

## Key findings

1. 118,147 valid trips in October 2024.
2. Members take 76% of trips.
3. Busiest hour: 17:00.
4. Top start station: Hoboken Terminal - River St & Hudson Pl (6,664 trips).

## Screenshots

![citibike-pbi-preview1.png](images/citibike-pbi-preview1.png)
![citibike-pbi-preview2.png](images/citibike-pbi-preview2.png)
![citibike-pbi-dashboard-1.png](images/citibike-pbi-dashboard-1.png)
![citibike-pbi-dashboard-2.png](images/citibike-pbi-dashboard-2.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/citibike-pbi.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
