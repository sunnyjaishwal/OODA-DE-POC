{{ config(
    materialized='table',
    schema='india',
    table_type='iceberg'
) }}

WITH india_spend AS (
    SELECT
        dept_id,
        SUM(annual_salary_inr) / 83.0 AS payroll_spend_usd
    FROM {{ ref('stg_india_payroll') }}
    GROUP BY 1
),

us_budget AS (
    SELECT
        dept_id,
        dept_name,
        budget_usd
    FROM {{ ref('stg_us_budget') }}
)

SELECT
    b.dept_name,
    b.budget_usd,
    COALESCE(s.payroll_spend_usd, 0) AS actual_payroll_usd,
    (b.budget_usd - COALESCE(s.payroll_spend_usd, 0)) AS remaining_budget_usd
FROM us_budget b
LEFT JOIN india_spend s ON b.dept_id = s.dept_id