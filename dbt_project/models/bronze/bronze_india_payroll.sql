
SELECT
    emp_id,
    full_name,
    dept_id,
    CAST(monthly_salary_inr AS DECIMAL(18, 2)) AS monthly_salary_inr,
    (CAST(monthly_salary_inr AS DECIMAL(18, 2)) * 12) AS annual_salary_inr,
    joining_date,
    bank_account,
    CAST(CURRENT_TIMESTAMP AS TIMESTAMP(6) WITH TIME ZONE) AS processed_at
FROM {{ source('spark_raw', 'india_payroll_pii') }}