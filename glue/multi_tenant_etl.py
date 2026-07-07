import sys

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions

from pyspark.context import SparkContext
from pyspark.sql.functions import col, explode


# ============================================================
# Initialize Glue Job
# ============================================================

args = getResolvedOptions(sys.argv, ["JOB_NAME"])

sc = SparkContext()
glue_context = GlueContext(sc)
spark = glue_context.spark_session

job = Job(glue_context)
job.init(args["JOB_NAME"], args)

print("Glue Job Started")


# ============================================================
# S3 Paths
# ============================================================

RAW_PATH = "s3://de-multi-tenant-etl-san/raw/"
PROCESSED_PATH = "s3://de-multi-tenant-etl-san/processed/"


# ============================================================
# Read Raw JSON
# ============================================================

print("Reading raw JSON data...")

df = (
    spark.read
    .option("multiLine", "true")
    .json(RAW_PATH)
)

print("Raw Schema:")
df.printSchema()


# ============================================================
# Flatten Nested JSON
# ============================================================

print("Flattening records...")

flattened_df = (
    df
    .withColumn("record", explode(col("records")))
    .select(
        col("client_id"),

        col("record.record_id").alias("record_id"),
        col("record.customer_id").alias("customer_id"),
        col("record.customer_name").alias("customer_name"),
        col("record.email").alias("email"),
        col("record.country").alias("country"),
        col("record.city").alias("city"),

        col("record.order_amount").alias("order_amount"),
        col("record.currency").alias("currency"),
        col("record.order_status").alias("order_status"),
        col("record.order_timestamp").alias("order_timestamp"),
    )
)

print("Flattened Schema:")
flattened_df.printSchema()


# ============================================================
# Data Validation
# ============================================================

print("Removing invalid records...")

validated_df = (
    flattened_df
    .filter(col("record_id").isNotNull())
    .filter(col("customer_id").isNotNull())
    .filter(col("customer_name").isNotNull())
    .filter(col("email").isNotNull())
    .filter(col("country").isNotNull())
    .filter(col("city").isNotNull())
    .filter(col("order_amount").isNotNull())
    .filter(col("currency").isNotNull())
    .filter(col("order_status").isNotNull())
    .filter(col("order_timestamp").isNotNull())
)

print("Validated Record Count:", validated_df.count())


# ============================================================
# Remove Duplicate Records
# ============================================================

print("Removing duplicate records...")

deduplicated_df = validated_df.dropDuplicates(["record_id"])

print("Final Record Count:", deduplicated_df.count())


# ============================================================
# Preview Output
# ============================================================

deduplicated_df.printSchema()

deduplicated_df.show(
    20,
    truncate=False,
)


# ============================================================
# Write to S3 (Parquet)
# ============================================================

print("Writing cleaned data to S3...")

(
    deduplicated_df.write
    .mode("overwrite")
    .parquet(PROCESSED_PATH)
)

print("Data successfully written to:")
print(PROCESSED_PATH)


# ============================================================
# Finish Glue Job
# ============================================================

job.commit()

print("Glue Job Completed Successfully")