
  
    

    create table "iceberg"."us"."stg_us_budget__dbt_tmp"
      
      
    as (
      

SELECT
    dept_id,
    dept_name,
    CAST(annual_budget_usd AS DECIMAL(18, 2)) AS budget_usd,
    fiscal_year,
    CURRENT_TIMESTAMP AS processed_at
FROM "iceberg"."us"."global_budget"
    );

  