{{ config(
    materialized='table',
    schema='us',
    table_type='iceberg'
) }}

SELECT
    dept_id,
    dept_name,
    CAST(annual_budget_usd AS DECIMAL(18, 2)) AS budget_usd,
    fiscal_year,
    CURRENT_TIMESTAMP AS processed_at
FROM {{ source('us_sources', 'global_budget') }}