
WITH india_spend AS (
    SELECT
        dept_id,
        SUM(annual_salary_usd) AS payroll_spend_usd
    FROM {{ ref('silver_india_payroll') }}
    GROUP BY 1
),

us_budget AS (
    SELECT
        dept_id,
        dept_name,
        budget_usd
    FROM {{ ref('silver_usa_budget') }}
)

SELECT
    b.dept_name,
    b.budget_usd,
    COALESCE(s.payroll_spend_usd, 0) AS actual_payroll_usd,
    (b.budget_usd - COALESCE(s.payroll_spend_usd, 0)) AS remaining_budget_usd
FROM us_budget b
LEFT JOIN india_spend s ON b.dept_id = s.dept_id