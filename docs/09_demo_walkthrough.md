# 🚀 OODA-DE-POC: Demo Walkthrough

Welcome to the **OODA-DE-POC** Demo. This walkthrough is designed to showcase the power of a modern **Iceberg Lakehouse** built with **Trino**, **dbt**, and **Meltano**.

## 🏗️ 1. Architecture Overview
The platform follows a standard **Medallion Architecture** on top of **Apache Iceberg**, ensuring data reliability, ACID transactions, and high performance.

- **Bronze**: Raw data registered from Parquet files in S3 (MinIO).
- **Silver**: Cleaned, verified data with centralized business logic (e.g., currency conversion).
- **Gold**: Analytics-ready tables specialized for compliance and finance reporting.

### 🔑 Infrastructure Components (The "Complexity")
- **Kestra**: The Master Orchestrator that activates and monitors the entire end-to-end pipeline.
- **Spark-Iceberg**: Used for high-speed table registration and maintenance (e.g., `add_files` procedure).
- **Iceberg REST Catalog**: The centralized brain that tracks table versions and consistency across Trino and Spark.
- **MinIO**: The underlying S3 storage layer where all data and metadata reside.
- **Trino**: The primary SQL engine that powers dbt transformations and BI discovery.

```mermaid
graph TD
    subgraph "Orchestration"
        Kestra[Kestra Orchestrator]
    end

    subgraph "Data Sources"
        Gen[Python Data Gen]
    end

    subgraph "Ingestion & Registration"
        Meltano[Meltano Ingest]
        Spark[Spark / Spark-Iceberg]
    end

    subgraph "Lakehouse Storage (MinIO S3)"
        Raw[(Raw Parquet)]
        Iceberg[(Apache Iceberg Tables)]
    end

    subgraph "Metadata Layer"
        Rest[Iceberg REST Catalog]
    end

    subgraph "Compute & Transformation"
        dbt[dbt Orchestrator]
        Trino[Trino Query Engine]
    end

    subgraph "Consumption"
        Metabase[Metabase BI]
    end

    Kestra -- "Triggers" --> Gen
    Kestra -- "Triggers" --> Meltano
    Kestra -- "Triggers" --> Spark
    Kestra -- "Triggers" --> dbt
    Gen --> Meltano
    Meltano --> Raw
    Spark -- "Register files" --> Raw
    Spark -- "Register Metadata" --> Rest
    Rest -- "Tracks" --> Iceberg
    dbt -- "Drive SQL" --> Trino
    Trino -- "Fetch Metadata" --> Rest
    Trino -- "Read/Write" --> Iceberg
    Trino --> Metabase
```

---

## 🛠️ 2. The Data Flow (Demo Steps)

### Phase 1: Pipeline Activation & Ingestion
Everything is orchestrated by **Kestra**. We activate the flow which:
1.  **Generates Data**: Python script creates datasets with controlled anomalies.
2.  **Meltano Ingest**: Automatically moves CSVs from local storage to S3 Raw.
3.  **Spark Register**: Triggers Spark to register the raw files into the Iceberg Catalog.

### Phase 2: Transformation (The Medallion Journey)
This is where the magic happens. We use **dbt** to promote data through layers.

#### 🥉 Bronze Layer
Standardized views over raw S3 data.
- `bronze_india_payroll`
- `bronze_india_vendor_invoices`

#### 🥈 Silver Layer (Refined)
The "Heart" of the architecture. Here we apply:
- **Centralized Currency Conversion**: Automatic INR to USD conversion (1 USD = 83 INR).
- **Data Hardening**: Moving data from views to optimized **Iceberg Tables**.
- **Key Models**: `silver_india_payroll`, `silver_india_vendors_invoices`.

#### 🥇 Gold Layer
Business-facing analytics.
- **Ghost Employee Detection**: Identifies shared bank accounts.
- **High-Value Invoice Monitoring**: Flags breaches in spend thresholds.
- **Global Finance Summary**: Combined view of budget vs. actuals in USD.

---

## 🔬 3. Key Demo Highlights

### 💎 Apache Iceberg Features
During the demo, mention that every Silver and Gold table is an **Iceberg Table**, which provides:
- **Snapshots & Time Travel**: Reproduce reports exactly as they looked at a specific time.
- **Schema Evolution**: Add columns without breaking downstream views.
- **Partition Spec Evolution**: Change how data is stored without rewriting history.

### 💰 Centralized Logic
Show how the conversion logic moved from the Gold layer to the Silver layer, ensuring that **Metabase** and **Ad-hoc Analyst Queries** always see the same USD numbers.

---

## 📊 4. Consuming the Data
Open **Metabase** (at `http://localhost:3000`) and show the **Silver** and **Gold** schemas.
- **Discovery**: Show how easy it is for an analyst to find `amount_usd` in the Silver invoices table.
- **Dashboard**: Visualize the `global_finance_summary` to show real-time budget tracking.

---

## ✅ Summary for Stakeholders
This POC demonstrates a **production-ready** pattern for building a Data Lakehouse.
- **Cost Effective**: Runs on commodity object storage.
- **Performant**: Trino engine provides sub-second query latency.
- **Reliable**: Medallion architecture ensures a high signal-to-noise ratio.
