# NYC Yellow Taxi January 2024: Demand and Revenue Dashboard

**Tool:** Power BI  |  **Domain:** Transport

The taxi operations team needs to know when and where demand is highest and how fare, tips and revenue per mile vary, so drivers and dispatchers can plan. The raw file has 2.9 million trips, too many rows to load comfortably, so the data is summarised to date, hour, pickup zone and payment type before it goes into Power BI.

## Data

- **Dataset:** NYC TLC Yellow Taxi Trip Records, January 2024
- **Source:** NYC Taxi & Limousine Commission
- **Size used:** 2,869,614 rows
- **Period:** January 2024

**Skills:** Star schema, DAX measures, Data reduction, Power Query, Report design

## Cleaning and preparation

1. 2,964,624 raw trips; 18 with a pickup time outside January 2024 removed.
2. 94,992 trips removed for zero or negative fare or distance, distance of 100 miles or more, or total above $500 (meter errors).
3. Trips summarised by date, hour, pickup zone and payment type: the fact table has 164,535 rows instead of 2,869,614, with sums so every measure still adds up.
4. Zone names joined from the official TLC zone lookup; payment codes translated into names.

## Key findings

1. 2,869,614 valid trips and $78.4M total revenue in the month.
2. Manhattan is the pickup borough for 90% of trips.
3. Busiest hour: 18:00 (206,263 trips); quietest: 04:00.
4. Top pickup zone: Midtown Center (140,138 trips).
5. Median tip on card payments is 26% of the fare; cash tips are not recorded in the data.

## Screenshots

![nyc-taxi-pbi-preview1.png](images/nyc-taxi-pbi-preview1.png)
![nyc-taxi-pbi-preview2.png](images/nyc-taxi-pbi-preview2.png)
![nyc-taxi-pbi-dashboard-1.png](images/nyc-taxi-pbi-dashboard-1.png)
![nyc-taxi-pbi-dashboard-2.png](images/nyc-taxi-pbi-dashboard-2.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/nyc-taxi-pbi.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
