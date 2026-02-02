# Ingestion Module (Meltano)

## 1. Purpose
This module handles the **Extract and Load (EL)** phase. It uses **Meltano** (a DataOps framework for Singer taps/targets) to read CSV files and upload them to MinIO (S3) in Parquet format.

## 2. Configuration (`meltano.yml`)
The project is configured with two main extractors and one loader.

### Extractors (Sources)
*   **`tap-csv-india`**:
    *   Reads `data/india_cell/india_payroll_pii.csv` (Key: `emp_id`)
    *   Reads `data/india_cell/india_vendor_invoices.csv` (Key: `invoice_id`)
*   **`tap-csv-us`**:
    *   Reads `data/us_hub/global_budget.csv` (Key: `dept_id`)

### Loaders (Destinations)
*   **`target-s3`** (Base): Configured to write **Parquet** files to `http://localhost:9000` (MinIO).
*   **`target-s3-india`**: Inherits from base, writes to bucket `india-cell`.
*   **`target-s3-us`**: Inherits from base, writes to bucket `us-hub`.

## 3. Environments
The `meltano.yml` defines three environments, though `dev` is the default:
*   `dev`
*   `staging`
*   `prod`

## 4. Execution

To run the pipelines, use the `meltano run` command.

**Command Structure:**
```bash
meltano run <tap-name> <target-name>
```

**Examples:**
1.  **Ingest India Data**:
    ```bash
    meltano run tap-csv-india target-s3-india
    ```
2.  **Ingest US Data**:
    ```bash
    meltano run tap-csv-us target-s3-us
    ```
