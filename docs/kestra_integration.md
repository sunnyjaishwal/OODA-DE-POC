# Kestra Integration

This project uses [Kestra](https://kestra.io/) to orchestrate the end-to-end data pipeline, including data generation, Meltano ingestion, Spark/Iceberg registration, and dbt transformation.

## Setup

1.  **Start Infrastructure**:
    Ensure you have allocated at least 6GB of RAM to Docker.
    ```bash
    docker-compose up -d
    ```
    This will start Kestra, Postgres, MinIO, Trino, and Spark.

2.  **Access Kestra UI**:
    Open [http://localhost:9191](http://localhost:9191) in your browser.

## Running the Pipeline

1.  **Create the Flow**:
    - Navigate to the **Flows** menu in Kestra.
    - Click **Create**.
    - Copy the content of `flows/main_pipeline.yml` into the editor.
    - Click **Save**.

2.  **Execute**:
    - Click the **Execute** button (New Execution).
    - Watch the Gantt chart or Logs to see the progress.

## Pipeline Steps

The `ooda_pipeline` flow strictly follows the runbook:
1.  **Generate Data**: Runs the Python script to create synthetic CSVs.
2.  **Meltano Ingest**: Runs Meltano to load CSVs into MinIO (S3) as Parquet.
3.  **Spark Register**: Registers the Parquet files as Iceberg tables (`iceberg.india.india_payroll_pii`, etc.).
4.  **dbt Build**: Runs dbt to transform Bronze -> Silver -> Gold.

## Troubleshooting

-   **Docker Networking**: If Meltano fails to connect to MinIO, ensure `TARGET_S3_AWS_ENDPOINT_OVERRIDE` is set to `http://minio:9000` and the network is `ooda-de-poc_iceberg_net`.
-   **Volume Mounts**: If Spark cannot find the script, check if `./scripts` is mounted to `/home/iceberg/scripts` in `docker-compose.yml`.
