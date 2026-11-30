# Citi Bike Jersey City: Who Rides and When

**Tool:** SQL  |  **Domain:** Transport

A SQLite database built from the public Citi Bike trip file for Jersey City (October 2024). Nine queries answer who rides, when demand peaks, which stations run out of bikes and how e-bikes differ.

## Data

- **Dataset:** Citi Bike trip data, Jersey City, October 2024
- **Source:** Citi Bike System Data
- **Size used:** 117,945 rows
- **Period:** Oct 2024

**Skills:** CTEs, Window functions, Joins, Date functions, Data cleaning

## Cleaning and preparation

1. 0 duplicate ride IDs removed.
2. 158 trips under 1 minute or over 3 hours dropped (docking errors and unreturned bikes).
3. 204 trips with a missing start or end station dropped (mostly dockless e-bike trips), so every trip maps to a station.
4. 117,945 of 118,307 rows kept.

## Key findings

1. Members take 76% of trips (89,511) with an average of 7.7 min; casual riders ride 12.3 min on average.
2. Busiest hour is 17:00, followed by 18:00. Commute peaks are visible for members.
3. 35% of casual trips happen on weekends, against 21% for members.
4. Hoboken Terminal - River St & Hudson Pl starts the most trips (6,651).
5. Net flow: Grove St PATH gains 472 bikes over the month, McGinley Square loses 149: a rebalancing list for operations.

## Screenshots

![citibike-jc-hours-stations.png](images/citibike-jc-hours-stations.png)
![citibike-jc-daily.png](images/citibike-jc-daily.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/citibike-jc.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
