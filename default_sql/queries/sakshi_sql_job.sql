-- Sakshi SQL Daily Report

CREATE OR REPLACE TABLE
  sakshi_catalog.sakshi_schema.employee_summary
AS
SELECT
  roll_no,
  name,
  age,
  salary,
  ROUND(salary / 100000, 2) AS salary_in_lakhs,
  CASE
    WHEN salary >= 100000 THEN 'High'
    WHEN salary >= 50000  THEN 'Medium'
    ELSE                       'Low'
  END                       AS salary_grade,
  current_date()            AS report_date
FROM sakshi_catalog.sakshi_schema.employees;

SELECT * FROM sakshi_catalog.sakshi_schema.employee_summary;
