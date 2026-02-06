# OODA-DE-POC: Enterprise Iceberg Lakehouse

## 1. Overview
The **OODA-DE-POC** (Observe-Orient-Decide-Act Data Engineering Proof of Concept) is a modern data platform built to demonstrate an **Iceberg Lakehouse** architecture. It integrates synthetic data generation, ELT (Extract, Load, Transform) pipelines, and a high-performance query engine.

### Key Features
*   **Storage**: MinIO (S3-compatible object storage) storing data in Parquet and Iceberg formats.
*   **Compute**: Spark (for heavy lifting/maintenance) and Trino (for analytical queries).
*   **Table Format**: Apache Iceberg, enabling ACID transactions, time travel, and schema evolution on the data lake.
*   **Pipelines**:
    *   **Generation**: Python script generating datasets with controlled anomalies.
    *   **Ingestion**: Meltano (Singer taps/targets) moving CSVs to S3 (Raw).
    *   **Transformation**: dbt (Data Build Tool) modeling data from Raw to Silver (Iceberg) layers.

## 2. Architecture Diagram

```mermaid
graph LR
    subgraph "Source"
        Gen[Data Generator] --> CSVs[CSV Files]
    end

    subgraph "Ingestion (Meltano)"
        CSVs --> Tap[Tap-CSV]
        Tap --> Target[Target-S3]
    end

    subgraph "Lakehouse Storage (MinIO)"
        Target --> Raw[S3: Raw (Parquet)]
        Raw --> Silver[S3: Warehouse (Iceberg)]
    end

    subgraph "Compute & Transformation"
        Spark[Spark] -- "Register/Compact" --> Raw
        Trino[Trino] -- "Query" --> Raw
        dbt[dbt] -- "Transform SQL" --> Trino
        Trino -- "Write" --> Silver
    end
```

## 3. Module Guide
This documentation is split into the following sections:

1.  **[Data Generation](02_data_generation.md)**: How to create the mock datasets.
2.  **[Ingestion (Meltano)](03_ingestion_meltano.md)**: How to load data into the Raw layer.
3.  **[Transformation (dbt)](04_transformation_dbt.md)**: How to curate data into Iceberg tables.
4.  **[Infrastructure](05_infrastructure.md)**: Details on Trino, MinIO, and Spark setup.
5.  **[Runbook](06_runbook.md)**: Step-by-step guide to run the entire pipeline end-to-end.
6.  **[Demo Walkthrough](09_demo_walkthrough.md)**: Comprehensive guide for the POC Demo.
