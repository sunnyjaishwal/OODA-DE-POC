
  
    

    create table "iceberg"."india"."payroll_ssot__dbt_tmp"
      
      
    as (
      

WITH raw_payroll AS (
    SELECT * FROM "iceberg"."india"."india_payroll_pii"
)

SELECT
    emp_id,
    full_name,
    dept_id,
    monthly_salary_inr AS monthly_salary,
    joining_date,
    CAST(CURRENT_TIMESTAMP AS TIMESTAMP(6) WITH TIME ZONE) AS dbt_updated_at
FROM raw_payroll
    );

  