-- NYC Citywide Payroll FY2023: 9 SQL queries
-- Run in DB Browser for SQLite or sqlite3 against nyc-payroll.db

-- Query 1: Headcount and payroll by agency
-- Which agencies are the biggest?
SELECT agency, COUNT(*) AS employees, ROUND(SUM(total_pay)/1e6,1) AS payroll_m, ROUND(AVG(total_pay),0) AS avg_pay
FROM employees GROUP BY agency ORDER BY payroll_m DESC LIMIT 10;

-- Query 2: Overtime as a share of pay by agency
-- Where does overtime drive the pay bill?
SELECT agency, COUNT(*) AS employees, ROUND(SUM(ot_pay)/1e6,1) AS ot_m, ROUND(100.0*SUM(ot_pay)/SUM(total_pay),1) AS ot_share_pct
FROM employees GROUP BY agency HAVING COUNT(*) >= 500 ORDER BY ot_share_pct DESC LIMIT 10;

-- Query 3: Annual-salary percentiles by agency (NTILE)
-- How does pay spread inside the largest agencies?
WITH a AS (SELECT agency, base_salary, NTILE(4) OVER (PARTITION BY agency ORDER BY base_salary) AS quartile
           FROM employees WHERE pay_basis='per Annum' AND base_salary > 0),
     big AS (SELECT agency FROM a GROUP BY agency HAVING COUNT(*) >= 5000)
SELECT agency, quartile, ROUND(MIN(base_salary),0) AS min_salary, ROUND(MAX(base_salary),0) AS max_salary, COUNT(*) AS n
FROM a WHERE agency IN (SELECT agency FROM big) GROUP BY agency, quartile ORDER BY agency, quartile;

-- Query 4: Top 10 job titles by headcount with median-style average
-- Which jobs employ the most people?
SELECT title, COUNT(*) AS employees, ROUND(AVG(base_salary),0) AS avg_base
FROM employees WHERE pay_basis='per Annum' GROUP BY title ORDER BY employees DESC LIMIT 10;

-- Query 5: Top 3 earners per agency
-- Who is paid most inside each large agency?
WITH r AS (SELECT agency, title, total_pay, ROW_NUMBER() OVER (PARTITION BY agency ORDER BY total_pay DESC) AS rn,
                  COUNT(*) OVER (PARTITION BY agency) AS agency_size FROM employees)
SELECT agency, title, ROUND(total_pay,0) AS total_pay FROM r WHERE rn <= 3 AND agency_size >= 5000 ORDER BY agency, rn;

-- Query 6: Average pay by years of service
-- Does pay rise with seniority?
SELECT CASE WHEN 2023-start_year < 2 THEN '0-1 yrs' WHEN 2023-start_year < 5 THEN '2-4 yrs' WHEN 2023-start_year < 10 THEN '5-9 yrs'
            WHEN 2023-start_year < 20 THEN '10-19 yrs' ELSE '20+ yrs' END AS tenure,
       COUNT(*) AS employees, ROUND(AVG(base_salary),0) AS avg_base
FROM employees WHERE pay_basis='per Annum' AND start_year BETWEEN 1960 AND 2023 AND base_salary > 20000
GROUP BY tenure ORDER BY MIN(2023-start_year);

-- Query 7: Overtime hours above 500 per year
-- How many workers log extreme overtime?
SELECT agency, COUNT(*) AS workers_over_500h, ROUND(AVG(ot_hours),0) AS avg_ot_hours
FROM employees WHERE ot_hours > 500 GROUP BY agency ORDER BY workers_over_500h DESC LIMIT 8;

-- Query 8: Pay by work borough
-- Does the work location change pay?
SELECT borough, COUNT(*) AS employees, ROUND(AVG(total_pay),0) AS avg_total_pay
FROM employees WHERE borough IN ('MANHATTAN','BROOKLYN','QUEENS','BRONX','RICHMOND') GROUP BY borough ORDER BY avg_total_pay DESC;

-- Query 9: Share of payroll going to the top 10% of earners
-- How concentrated is the pay bill?
WITH r AS (SELECT total_pay, NTILE(10) OVER (ORDER BY total_pay DESC) AS decile FROM employees WHERE total_pay > 0)
SELECT decile, COUNT(*) AS employees, ROUND(100.0*SUM(total_pay)/(SELECT SUM(total_pay) FROM r),1) AS share_of_payroll_pct
FROM r GROUP BY decile ORDER BY decile;

