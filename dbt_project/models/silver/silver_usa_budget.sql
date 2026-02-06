
WITH bronze_budget AS (
    SELECT * FROM {{ ref('bronze_usa_budget') }}
)

SELECT
    dept_id,
    dept_name,
    budget_usd,
    fiscal_year,
    processed_at AS silver_processed_at
FROM bronze_budget
