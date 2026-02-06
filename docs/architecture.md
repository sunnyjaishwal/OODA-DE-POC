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