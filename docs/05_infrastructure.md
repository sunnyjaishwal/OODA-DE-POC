# Infrastructure Module

## 1. Overview
The infrastructure is containerized using **Docker Compose** to ensure a consistent environment. The core components are:

*   **MinIO**: Object storage (S3 compatible) for Data Lake.
*   **Trino**: Distributed SQL query engine.
*   **Spark (spark-iceberg)**: Processing engine for heavy ETL and table registration.
*   **Iceberg REST**: Catalog service for Iceberg tables.

## 2. Service Details

### MinIO
*   **Endpoint**: `http://localhost:9000` (internal: `http://minio:9000`)
*   **Console**: `http://localhost:9001`
*   **Creds**: `admin` / `password`
*   **Buckets**:
    *   `lakehouse` (Raw data)
    *   `warehouse` (Iceberg tables)
    *   `india-cell` (Meltano Target)
    *   `us-hub` (Meltano Target)

### Trino
*   **Port**: `8080`
*   **Config**: `trino/etc/catalog/iceberg.properties` defines the connection to MinIO and the Iceberg REST catalog.
*   **Usage**: Primary engine for `dbt` and analytics.

### Spark
*   **Container**: `spark-iceberg`
*   **Usage**: Used for initial table registration (converting raw Parquet to Iceberg tables) using the `add_files` procedure.

## 3. Setup & Checklist

| Component | Key Setting | Value | Reason |
| :--- | :--- | :--- | :--- |
| **S3 Access** | `path-style-access` | `true` | Required for MinIO to work correctly with DNS. |
| **Region** | `AWS_REGION` | `us-east-1` | Standard Mock region. |
| **Catalog** | `URI` | `http://iceberg-rest:8181` | Central metadata service. |
