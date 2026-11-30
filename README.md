# Data Analytics Portfolio

Islam Sayed. Junior Data Analyst working with Excel, SQL, Python and Power BI.

34 projects on real public datasets (plus one case study on a fictional retailer). Each folder has its own README with the business question, data source, cleaning steps and findings.

Live portfolio: https://islam-abed.pages.dev  
Contact: aslamabd422@gmail.com  
LinkedIn: https://www.linkedin.com/in/eslammsayed/

## Excel

| Project | What it covers |
|---|---|
| [Budget vs Actual Analysis](projects/excel/budget-vs-actual-analysis) | Excel workbook comparing budget with actual figures and variances. |
| [Chicago Crime 2023: Excel Dashboard on 100,000 Incidents](projects/excel/chicago-crime-excel) | An Excel workbook with 100,000 real incident rows, a formula-driven Analysis sheet (COUNTIFS and AVERAGEIFS) and a dashboard with KPI cards and native Excel cha... |
| [Delta Retail: Excel Sales Analysis Workbook](projects/excel/delta-retail-excel-sales-analysis) | Sales analysis workbook for a fictional Egyptian retailer (898 orders, 300 customers, 41 products, Jan 2024 to Nov 2025, EGP). Raw data, formula-driven analysis... |
| [Los Angeles Crime: Excel Dashboard on 100,000 Reports](projects/excel/la-crime-excel) | An Excel dashboard on 100,000 real Los Angeles crime reports with formula-driven tables and native charts. |
| [Marketing Funnel Analysis](projects/excel/marketing-funnel-analysis) | Excel workbook analysing a marketing funnel and conversion between stages. |
| [NYC Motor Vehicle Collisions: Excel Dashboard](projects/excel/nyc-collisions-excel) | A formula-driven Excel dashboard on 100,000 real NYC collision reports: where and when crashes happen, what contributes to them and how many people are hurt. |
| [NYC Restaurant Inspections: Scores, Grades and Cuisines](projects/excel/nyc-restaurant-inspections-excel) | An Excel dashboard on real NYC restaurant inspections. The raw file has one row per violation, so the first job is collapsing it to one row per inspection befor... |
| [World Electricity Mix: Renewables vs Fossil, Excel Dashboard](projects/excel/world-energy-excel) | An Excel dashboard on how countries generate electricity. Formula-driven tables track the renewables and fossil shares over time and rank countries by solar sha... |

## SQL

| Project | What it covers |
|---|---|
| [COVID-19 Worldwide: Waves, Regions and Wealth](projects/sql/owid-covid) | A two-table SQLite database from the Our World in Data COVID-19 file: daily country records and a country table. Eight queries compare regions, rank countries,... |
| [Chicago Building Permits: Speed and Demand](projects/sql/chicago-permits) | A SQLite database of recent Chicago building permit applications. Eight queries measure which permits are most common, how long each type takes (with NTILE perc... |
| [Chicago Food Inspections: What Makes a Place Fail](projects/sql/chicago-food) | A SQLite database of recent Chicago food inspections. Nine queries compare facility types, risk levels and inspection types, then follow businesses across repea... |
| [Citi Bike Jersey City: Who Rides and When](projects/sql/citibike-jc) | A SQLite database built from the public Citi Bike trip file for Jersey City (October 2024). Nine queries answer who rides, when demand peaks, which stations run... |
| [Delivery Operations SQL Project](projects/sql/delivery-operations-sql) | SQLite database and queries on delivery operations data. |
| [Delta Retail: 20-Query SQL Analysis](projects/sql/delta-retail-sql-20-queries) | Four-table SQLite database with twenty commented queries, from SELECT basics to CTEs, LAG, ROW_NUMBER, RANK, NTILE and running totals: month-over-month growth,... |
| [HR Attrition SQL Project](projects/sql/hr-attrition-sql) | SQLite database and queries on employee attrition. |
| [IMDb Movies: Ratings, Genres and Runtime](projects/sql/imdb-movies) | A two-table SQLite database built from the IMDb public datasets. Nine queries cover decade trends, genre ratings (through a bridge table), runtime bands, rankin... |
| [NYC 311 Service Requests](projects/sql/nyc-311-real-data) | SQL-style analysis of NYC 311 service requests. Source: NYC Open Data, https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2010-to-Present/e... |
| [NYC Film Permits: Where and When the City Becomes a Set](projects/sql/nyc-film-permits) | A SQLite database of recent NYC film permits. Eight queries look at categories, boroughs, yearly change, seasonality, start times and how far ahead productions... |
| [NYC Payroll: Overtime and Pay Concentration](projects/sql/nyc-payroll) | A SQLite database of one fiscal year of NYC payroll records. Nine queries cover agency pay bills, overtime, salary quartiles, seniority and how concentrated pay... |
| [Seattle Police Offenses: Where and When](projects/sql/seattle-crime) | A SQLite database of Seattle police offence records. Eight queries cover categories, precincts, neighborhoods, time-of-day patterns, reporting delay and the off... |

## Python

| Project | What it covers |
|---|---|
| [Air Quality in an Italian City: Cleaning Sensor Data and Finding Patterns](projects/python/air-quality-italy) | A Python data-cleaning and time-pattern project on hourly air-quality sensor data. The file marks missing readings as -200 instead of blanks, which would wreck... |
| [Bank Marketing: Real Campaign Data](projects/python/bank-marketing-real-data) | Cleaning and analysis of the UCI Bank Marketing dataset on a Portuguese bank phone campaign. Source: UCI Machine Learning Repository, https://archive.ics.uci.ed... |
| [California Housing Prices: Predicting Median House Value](projects/python/california-housing) | A Python analysis of California block-group house values from the 1990 census. It cleans capped and missing values, engineers ratio features, compares a linear... |
| [Census Income: Who Earns Over $50K](projects/python/adult-income) | A Python classification project on the UCI Adult dataset: predict whether a person earns over 50K a year. It cleans missing values, compares two models by AUC o... |
| [Online Retail: Cleaning 541,909 Real Transactions](projects/python/online-retail-real-data) | Cleaning of 541,909 real invoice lines from a UK online gift retailer (duplicates, cancellations, fee lines, zero prices, missing customer IDs), then revenue pe... |
| [Telecom Churn Analysis](projects/python/telecom-churn-analysis) | Python analysis of customer churn in a telecom dataset. |
| [Wine Quality: What Makes a Wine Rated 7 or Higher](projects/python/wine-quality) | A Python project on the physicochemical tests and tasting scores of Portuguese Vinho Verde wines. It cleans duplicates and extreme values, explores which measur... |

## Power BI

| Project | What it covers |
|---|---|
| [COVID-19 Worldwide 2020-2023: Waves, Regions and Wealth Dashboard](projects/power-bi/covid-global-pbi) | A public-health team wants to see how COVID-19 waves differed across regions, whether wealth and vaccination changed outcomes, and how Egypt compares with nearb... |
| [Citi Bike Jersey City October 2024: Demand and Stations Dashboard](projects/power-bi/citibike-pbi) | A bike-share operator wants to see when the system is busiest, how members and casual riders differ and which stations carry the most trips, so bikes and staff... |
| [Delta Retail: Power BI Sales Performance Report](projects/power-bi/delta-retail-powerbi-report) | Three-page report with a star-schema semantic model in Power BI project (PBIP/TMDL) format. Eleven DAX measures (Total Sales, Profit Margin %, Avg Order Value,... |
| [IMDb Movies 1950-2024: Ratings, Genres and Decades Dashboard](projects/power-bi/imdb-pbi) | A streaming-catalogue analyst wants to see how ratings changed across decades and genres and which movies deserve attention. A movie can belong to several genre... |
| [NYC Yellow Taxi January 2024: Demand and Revenue Dashboard](projects/power-bi/nyc-taxi-pbi) | The taxi operations team needs to know when and where demand is highest and how fare, tips and revenue per mile vary, so drivers and dispatchers can plan. The r... |
| [World Development Indicators: Egypt vs the World Dashboard](projects/power-bi/worldbank-pbi) | A development-policy analyst wants to place Egypt next to other countries on income, health, jobs and connectivity, and to see how those measures relate. The Wo... |
| [World Electricity Mix: Renewables Transition Dashboard](projects/power-bi/energy-mix-pbi) | An energy analyst wants to track how fast countries move from fossil to renewable electricity, and see how Egypt compares. Averaging each country's share equall... |

## Notes

- Datasets belong to their publishers and are credited in each project README. Large raw files are not redistributed.
- Power BI projects: pages marked as in progress are not finished; see each README for status.
- Large database and data files (over 7 MB) are left out to keep the repository light; the queries and cleaning scripts recreate them from the public sources.
