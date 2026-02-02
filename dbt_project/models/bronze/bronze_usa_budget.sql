
SELECT
    dept_id,
    dept_name,
    CAST(annual_budget_usd AS DECIMAL(18, 2)) AS budget_usd,
    fiscal_year,
    CAST(CURRENT_TIMESTAMP AS TIMESTAMP(6) WITH TIME ZONE) AS processed_at
FROM {{ source('usa_sources', 'global_budget') }}