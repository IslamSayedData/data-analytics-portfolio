# Air Quality in an Italian City: Cleaning Sensor Data and Finding Patterns

**Tool:** Python  |  **Domain:** Environment

A Python data-cleaning and time-pattern project on hourly air-quality sensor data. The file marks missing readings as -200 instead of blanks, which would wreck every average if left in. The analysis fixes that, then looks at daily and weekly pollution rhythms.

## Data

- **Dataset:** Air Quality (UCI), hourly readings from a road-level sensor array in an Italian city
- **Source:** UCI Machine Learning Repository (De Vito et al., 2008)
- **Size used:** 9,357 rows
- **Period:** Mar 2004 to Apr 2005

**Skills:** pandas, Missing-value handling, Datetime features, Time patterns, matplotlib

## Cleaning and preparation

1. 0 empty trailing rows removed; European decimal commas converted; date and time merged into one timestamp.
2. -200 is the sensor's missing-value marker. It was replaced with a real missing value. Missing share: CO 18%, NOx 18%, NO2 18%, benzene 4%, temperature 4%.
3. Averages ignore missing readings instead of treating them as zero or -200.
4. Added hour, weekday and month fields.

## Key findings

1. CO peaks at 19:00 (3.73 mg/m3) and is lowest at 05:00 (0.71), a traffic-shaped curve.
2. Weekday average CO is higher than weekends: Mon-Fri 2.36 vs Sat-Sun 1.65 mg/m3.
3. Highest monthly average: 2004-12 (2.75); lowest: 2005-04 (1.21).
4. CO correlates most with C6H6(GT) (r = 0.93).
5. Leaving the -200 marker in would pull the CO mean far below its real value, which is why the cleaning step comes first.

## Screenshots

![air-quality-italy-profile.png](images/air-quality-italy-profile.png)
![air-quality-italy-monthly_missing.png](images/air-quality-italy-monthly_missing.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/air-quality-italy.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
