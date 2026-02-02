from pyspark.sql import SparkSession
import sys

def main():
    spark = SparkSession.builder \
        .appName("IcebergIngestion") \
        .getOrCreate()

    # Log start
    print("Starting Iceberg Ingestion...")

    # Define sources and targets
    # (Source S3 Path, Target Iceberg Table)
    tables = [
        ("s3a://india-cell/raw/india_payroll_pii", "demo.india.india_payroll_pii"),
        ("s3a://india-cell/raw/india_vendor_invoices", "demo.india.india_vendor_invoices"),
        ("s3a://us-hub/raw/global_budget", "demo.usa.global_budget")
    ]

    for source_path, table_name in tables:
        try:
            print(f"Processing {table_name} from {source_path}...")
            
            # Read Parquet output from Meltano
            # We use schema merge in case schema evolved, or just read standard
            df = spark.read.option("mergeSchema", "true") \
                .option("recursiveFileLookup", "true") \
                .parquet(source_path)
            
            # Create namespaces if not exists (handling via SQL)
            namespace = table_name.split(".")[1]
            spark.sql(f"CREATE NAMESPACE IF NOT EXISTS demo.{namespace}")

            # Write to Iceberg
            # We use createOrReplace for this POC to keep it idempotent and simple
            # In prod, we might use append or merge
            df.writeTo(table_name).createOrReplace()
            
            print(f"Successfully loaded {table_name}")
            
        except Exception as e:
            # We don't want to fail the whole batch for one table in this POC, or do we?
            # Let's fail to be safe.
            print(f"Error processing {table_name}: {e}")
            sys.exit(1)

    print("Ingestion Complete.")

if __name__ == "__main__":
    main()
