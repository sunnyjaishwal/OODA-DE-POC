
  
    

    create table "iceberg"."india"."stg_india_payroll__dbt_tmp"
      
      
    as (
      

SELECT
    emp_id,
    full_name,
    dept_id,
    CAST(monthly_salary_inr AS DECIMAL(18, 2)) AS monthly_salary_inr,
    (CAST(monthly_salary_inr AS DECIMAL(18, 2)) * 12) AS annual_salary_inr,
    joining_date,
    CURRENT_TIMESTAMP AS processed_at
FROM "iceberg"."india"."india_payroll_pii"
    );

  