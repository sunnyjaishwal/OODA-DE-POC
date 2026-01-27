{{ config(
    materialized='table',
    schema='india',
    table_type='iceberg'
) }}

WITH raw_payroll AS (
    SELECT * FROM {{ source('spark_raw', 'india_payroll_pii') }}
)

SELECT
    emp_id,
    full_name,
    dept_id,
    monthly_salary_inr AS monthly_salary,
    joining_date,
    CAST(CURRENT_TIMESTAMP AS TIMESTAMP(6) WITH TIME ZONE) AS dbt_updated_at
FROM raw_payroll