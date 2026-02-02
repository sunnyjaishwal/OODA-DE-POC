# 🏛️ OODA-DE-POC: Iceberg Lakehouse

Welcome to the **OODA-DE-POC** (Observe-Orient-Decide-Act Data Engineering Proof of Concept).
This project demonstrates a complete Enterprise Lakehouse architecture using **Meltano**, **dbt**, **Trino**, and **Apache Iceberg**, running on **Docker**.

## 📚 Documentation
Complete documentation is available in the `docs/` folder:

1.  **[System Overview](docs/01_overview.md)**: High-level architecture and diagram.
2.  **[Data Generation](docs/02_data_generation.md)**: Details on the mock data and injected anomalies.
3.  **[Ingestion (Meltano)](docs/03_ingestion_meltano.md)**: How data is extracted and loaded (EL).
4.  **[Transformation (dbt)](docs/04_transformation_dbt.md)**: How data is transformed into Iceberg tables.
5.  **[Infrastructure](docs/05_infrastructure.md)**: Tech stack details (Trino, MinIO, Spark).
6.  **[🚀 RUNBOOK](docs/06_runbook.md)**: **Start here to run the project step-by-step.**

## ⚡ Quick Start (Summary)

```bash
# 1. Start Infra
docker-compose up -d

# 2. Generate Data
python data_source_generator.py

# 3. Read the Runbook for Ingestion & Transformation steps!
```

