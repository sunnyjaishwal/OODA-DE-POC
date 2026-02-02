SELECT
    bank_account,
    count(*) as employee_count,
    array_agg(full_name) as employees
FROM {{ ref('bronze_india_payroll') }}
GROUP BY bank_account
HAVING count(*) > 1
