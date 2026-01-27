## 🏛️ The Complete Iceberg Lakehouse Manual

### 1. Infrastructure Architecture

The diagram below illustrates how your containers interact. The **REST Catalog** acts as the gatekeeper, while **MinIO** stores the actual bytes.

* **Storage (MinIO):** Uses `lakehouse` bucket for raw Parquet and `warehouse` bucket for Iceberg metadata.
* **Metadata (Iceberg REST):** Centralizes table definitions so Spark and Trino stay in sync.
* **Compute:** Spark handles the registration (`add_files`), and Trino handles the analytics.

---

### Meltano Setup:

- Create new virtual env using python 3.10 or 3.11

- install all the packages in requirements.txt

- Install meltano package using python -m pip install meltano / pip install meltano

- Switch to meltano project root directory

- RUN meltano install—To install all the plugins available in meltano project

- RUN meltano run tap-name target-name

Make sure the infra is up and running using docker compose (Minio should be up and running)

### 2. Step 1: Launching PySpark with Correct Bundles

To bridge Spark to MinIO and Iceberg, you must include the S3A and AWS SDK packages. Run this command from your terminal:

```bash
docker exec -it spark-iceberg pyspark \
              --packages org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.4.3,org.apache.hadoop:hadoop-aws:3.3.4,com.amazonaws:aws-java-sdk-bundle:1.12.262 \
              --conf spark.hadoop.fs.s3a.endpoint=http://minio:9000 \
              --conf spark.hadoop.fs.s3a.path.style.access=true \
              --conf spark.hadoop.fs.s3a.connection.ssl.enabled=false \
              --conf spark.hadoop.fs.s3a.access.key=admin \
              --conf spark.hadoop.fs.s3a.secret.key=password \
              --conf spark.hadoop.fs.s3a.aws.credentials.provider=org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider
```

---

### 3. Step 2: "On-the-Fly" Session Configuration

Once the PySpark shell opens, run these configurations. This setup solves the **UnknownHostException** by forcing Path-Style access and mapping the `demo` catalog to your REST server.

```python
# 1. Map the 'demo' catalog to the REST service
spark.conf.set("spark.sql.catalog.demo", "org.apache.iceberg.spark.SparkCatalog")
spark.conf.set("spark.sql.catalog.demo.type", "rest")
spark.conf.set("spark.sql.catalog.demo.uri", "http://iceberg-rest:8181")

# 2. Configure Iceberg's Internal S3 Storage Handler (FileIO)
spark.conf.set("spark.sql.catalog.demo.io-impl", "org.apache.iceberg.aws.s3.S3FileIO")
spark.conf.set("spark.sql.catalog.demo.s3.endpoint", "http://minio:9000")
spark.conf.set("spark.sql.catalog.demo.s3.path-style-access", "true")
spark.conf.set("spark.sql.catalog.demo.s3.access-key-id", "admin")
spark.conf.set("spark.sql.catalog.demo.s3.secret-access-key", "password")

# 3. Configure Hadoop S3A (For reading the raw Parquet files)
spark.conf.set("spark.hadoop.fs.s3a.endpoint", "http://minio:9000")
spark.conf.set("spark.hadoop.fs.s3a.access.key", "admin")
spark.conf.set("spark.hadoop.fs.s3a.secret.key", "password")
spark.conf.set("spark.hadoop.fs.s3a.path.style.access", "true")
spark.conf.set("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
spark.conf.set("spark.hadoop.fs.s3a.aws.credentials.provider", "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider")

```

---

### 4. Step 3: Implementation Workflow

Follow this exact order to onboard data.

#### A. Initialize the Namespace

```python
spark.sql("CREATE NAMESPACE IF NOT EXISTS demo.india")
spark.sql("CREATE NAMESPACE IF NOT EXISTS demo.usa")

```

#### B. Create the Table Skeleton

Infers the schema from your raw data and creates a metadata entry.

```python
# Point to your daily partition
raw_path = "s3a://lakehouse/raw/prices/json_data/2026/01/16/"
df = spark.read.parquet(raw_path)

# Create the Iceberg table shell
df.limit(0).writeTo("demo.india.india_payroll_pii").using("iceberg").create()

```

#### C. The "Zero-Copy" Import

Attach the raw files to the Iceberg table.

```python
spark.sql(f"""
CALL demo.system.add_files(
  table => 'demo.india.india_payroll_pii',
  source_table => '`parquet`.`{raw_path}`'
)
""").show()

```

---

### 5. Step 4: Verify in Trino

Since the REST catalog is shared, Trino will see the table immediately. Ensure your `iceberg.properties` has `s3.path-style-access=true`.
- start trino container by using below command
- docker exec -it trino trino

```sql
-- In Trino CLI
SHOW SCHEMAS FROM iceberg;
SELECT * FROM iceberg.default.prices LIMIT 10;

```

---

### 🛠️ Infrastructure Checklist for Success

| Component | Setting | Value | Why? |
| --- | --- | --- | --- |
| **REST Server** | `CATALOG_WAREHOUSE` | `s3://warehouse/` | Root path for metadata files. |
| **REST Server** | `CATALOG_S3_ENDPOINT` | `http://minio:9000` | So the server can verify the bucket exists. |
| **All Services** | `S3_PATH_STYLE_ACCESS` | `true` | Prevents DNS `UnknownHost` errors. |
| **Spark** | `AWS_REGION` | `us-east-1` | Prevents SDK timeouts. |