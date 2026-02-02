# Adding New Data Sources to the OODA-DE Pipeline

This guide outlines the four-step process for adding a new data source to the existing Medallion architecture (Bronze -> Silver -> Gold).

---

## 1. Ingestion Layer (Meltano)
First, define how the data is extracted and where it is landed in MinIO.

*   **File**: `meltano_project/meltano.yml`
*   **Actions**:
    1.  Add a new **Extractor** (tap) definition.
    2.  Inherit or define a **Loader** (target) for the specific S3/MinIO bucket.
*   **Example**:
    ```yaml
    extractors:
      - name: tap-csv-hr-records
        executable: tap-csv
        config:
          files:
            - entity: hr_data
              path: data/hr/records.csv
              keys: [emp_id]
    ```

---

## 2. Table Registration Layer (Spark-Iceberg)
Map the raw Parquet files (landed by Meltano) into the Iceberg catalog.

*   **File**: `scripts/spark_ingestion.py`
*   **Actions**:
    1.  Add an entry to the `tables` list containing the source S3 path and the target Iceberg table name.
*   **Example**:
    ```python
    tables = [
        # ...
        ("s3a://hr-cell/raw/hr_data", "demo.hr.records")
    ]
    ```

---

## 3. Transformation Layer (dbt)
standardize and model the registered data.

*   **Files**: `dbt_project/models/sources.yml` and `dbt_project/models/`
*   **Actions**:
    1.  **Define Source**: Add the table to `sources.yml`.
    2.  **Bronze**: Create a model in `models/bronze/` (e.g., `bronze_hr_records.sql`) that selects from the source.
    3.  **Silver/Gold**: Create downstream models in `models/silver/` (cleaning) and `models/gold/` (analytics).

---

## 4. Orchestration (Kestra)
Automate the sequence of events.

*   **File**: `flows/main_pipeline.yml`
*   **Actions**:
    1.  Add a new task for the Meltano ingestion job.
    2.  The existing Spark and dbt build tasks will typically pick up the changes if they are configured to run the whole project/script.

---

## Summary Checklist
| Phase | Tool | Key Config |
| :--- | :--- | :--- |
| **Extract** | Meltano | `meltano.yml` |
| **Catalog** | Spark | `spark_ingestion.py` |
| **Model** | dbt | `models/*.sql` |
| **Run** | Kestra | `main_pipeline.yml` |
