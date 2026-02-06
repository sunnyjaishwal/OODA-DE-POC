
WITH bronze_payroll AS (
    SELECT * FROM {{ ref('bronze_india_payroll') }}
)

SELECT
    emp_id,
    full_name,
    dept_id,
    bank_account,
    joining_date,
    monthly_salary_inr,
    annual_salary_inr,
    (monthly_salary_inr / 83.0) AS monthly_salary_usd,
    (annual_salary_inr / 83.0) AS annual_salary_usd,
    processed_at AS silver_processed_at
FROM bronze_payroll
