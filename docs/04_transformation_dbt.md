# Transformation Module (dbt)

## 1. Purpose
The **dbt (Data Build Tool)** module is responsible for the **Transformation (T)** phase. It takes the raw data ingested into MinIO (registered in Trino) and transforms it into clean, structured **Iceberg tables**.

## 2. Architecture (Medallion)
The dbt project `enterprise_lakehouse` follows the Medallion Architecture:

*   **Bronze (`models/bronze`)**: Raw/Staging data (Views).
*   **Silver (`models/silver`)**: Cleaned, verified data (Iceberg Tables).
*   **Gold (`models/gold`)**: Aggregated business logic (Iceberg Tables).

## 3. Iceberg Materialization
A key feature of this project is the integration with Iceberg.
In `dbt_project.yml`, the `silver` directory is configured to materialize tables specifically as Iceberg:

```yaml
models:
  enterprise_lakehouse:
    silver:
      +materialized: table
      +table_type: iceberg
      +format: parquet
```

This ensures that any model in `models/silver/` creates a highly performant Apache Iceberg table in the Data Lake.

## 4. Connection (`profiles.yml`)
The project uses the `dbt-trino` adapter to execute queries.

*   **Type**: `trino`
*   **Host**: `trino` (when running in Docker network) or `localhost` (if port forwarded).
*   **Catalog**: `iceberg` (Trino's Iceberg connector).
*   **Schema**: `india` (Default target).

## 5. Running Transformations

To execute the transformation pipeline:

```bash
# Enter the dbt directory
cd dbt_project

# Run all models
dbt run

# Run specific model
dbt run --select silver.india_payroll
```
