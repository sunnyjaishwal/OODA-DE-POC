{{ config(
    materialized='table',
    table_type='iceberg',
    format='parquet'
) }}

SELECT
    emp_id,
    full_name,
    dept_id,
    CAST(monthly_salary_inr AS DECIMAL(18, 2)) AS monthly_salary_inr,
    (CAST(monthly_salary_inr AS DECIMAL(18, 2)) * 12) AS annual_salary_inr,
    joining_date,
    CURRENT_TIMESTAMP AS processed_at
FROM {{ source('spark_raw', 'india_payroll_pii') }}