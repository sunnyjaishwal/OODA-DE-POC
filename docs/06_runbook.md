# End-to-End Execution Runbook

This runbook provides the sequential commands to execute the OODA-DE-POC pipeline from start to finish.

## 1. Requirement Check
*   Docker & Docker Compose installed?
*   Python 3.10+ installed?
*   `pip install -r requirements.txt` executed?

## 2. Infrastructure Setup
Start the containerized environment.

```bash
docker-compose up -d
```
*Wait ~1-2 minutes for Trino and MinIO to be fully ready.*

## 3. Data Generation
Generate the synthetic datasets containing anomalies.

```bash
# From project root
python data_source_generator.py
```
*Verify: Check `meltano_project/data/` for CSV files.*

## 4. Ingestion (EL) - Meltano
Load the CSVs into MinIO (Raw Parquet).

```bash
cd meltano_project
meltano install  # First time only

# Data for India
meltano run tap-csv-india target-s3-india

# Data for US
meltano run tap-csv-us target-s3-us

cd ..
```
*Verify: Check MinIO Console (`localhost:9001`) for `india-cell` and `us-hub` buckets.*

## 5. Table Registration (Spark)
Register the raw Parquet files as Iceberg tables in the catalog.
*Note: This step "zero-copy" imports the files.*

**A. Start PySpark**:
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

**B. Run in PySpark Interactive Shell**:
_(Copy-paste block by block)_

```python
# 1. Config
spark.conf.set("spark.sql.catalog.demo", "org.apache.iceberg.spark.SparkCatalog")
spark.conf.set("spark.sql.catalog.demo.type", "rest")
spark.conf.set("spark.sql.catalog.demo.uri", "http://iceberg-rest:8181")
spark.conf.set("spark.sql.catalog.demo.io-impl", "org.apache.iceberg.aws.s3.S3FileIO")
spark.conf.set("spark.sql.catalog.demo.s3.endpoint", "http://minio:9000")
spark.conf.set("spark.sql.catalog.demo.s3.path-style-access", "true")
spark.conf.set("spark.sql.catalog.demo.s3.access-key-id", "admin")
spark.conf.set("spark.sql.catalog.demo.s3.secret-access-key", "password")

# 2. Register India Payroll
spark.sql("CREATE NAMESPACE IF NOT EXISTS demo.india")
# Note: Adjust path date if needed based on generation
path = "s3a://india-cell/raw/india_payroll_pii/" 
df = spark.read.parquet(path)
# Create shell
df.limit(0).writeTo("demo.india.india_payroll_pii").using("iceberg").createOrReplace()
# Add files
spark.sql(f"CALL demo.system.add_files(table => 'demo.india.india_payroll_pii', source_table => '`parquet`.`{path}`')").show()

# 3. Register Invoices
# Note: Adjust path date if needed
path_inv = "s3a://india-cell/raw/india_vendor_invoices/"
df_inv = spark.read.parquet(path_inv)
df_inv.limit(0).writeTo("demo.india.india_vendor_invoices").using("iceberg").createOrReplace()
spark.sql(f"CALL demo.system.add_files(table => 'demo.india.india_vendor_invoices', source_table => '`parquet`.`{path_inv}`')").show()

# 4. Global Budget (Optional example)
# spark.sql("CREATE NAMESPACE IF NOT EXISTS demo.usa")
# ...
```

## 6. Transformation (dbt)
Transform raw Iceberg tables into trusted Silver models.

```bash
cd dbt_project

# Check connection
dbt debug

# Run transformations
dbt run
```

## 7. Analysis (Trino)
Query the final data.

```bash
docker exec -it trino trino
```

```sql
USE iceberg.india_gold;

-- 1. Check Silver Data (Cleaned Payroll)
SELECT * FROM iceberg.india_silver.payroll_ssot LIMIT 10;

-- 2. Detect "Ghost Employees" (Gold Table)
-- Pre-calculated table of shared bank accounts
SELECT * FROM compliance_ghost_employees;

-- 3. Detect "High Value Invoices" (Gold Table)
-- Pre-filtered table of threshold breaches
SELECT * FROM compliance_high_value_invoices;
```
