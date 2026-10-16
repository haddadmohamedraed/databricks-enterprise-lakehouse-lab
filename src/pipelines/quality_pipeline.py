from pyspark import pipelines as dp
from pyspark.sql import functions as F

catalog = spark.conf.get("lab.catalog")
raw_volume = spark.conf.get("lab.raw_volume")
base = f"/Volumes/{catalog}/bronze/{raw_volume}"

@dp.table(name="orders_stream_bronze", comment="Streaming ingestion from the UC volume using Auto Loader")
def orders_stream_bronze():
    return (
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.schemaEvolutionMode", "addNewColumns")
        .option("rescuedDataColumn", "_rescued_data")
        .load(f"{base}/orders")
        .withColumn("_ingested_at", F.current_timestamp())
    )

@dp.table(name="orders_stream_silver", comment="Validated streaming orders")
@dp.expect_or_drop("valid_order_id", "order_id IS NOT NULL")
@dp.expect_or_drop("valid_customer_id", "customer_id IS NOT NULL")
@dp.expect_or_drop("non_negative_amount", "gross_amount >= 0")
def orders_stream_silver():
    return (
        spark.readStream.table("orders_stream_bronze")
        .withColumn("order_ts", F.to_timestamp("order_ts"))
        .withColumn("net_amount", F.col("gross_amount") - F.col("discount_amount"))
    )

@dp.materialized_view(name="daily_sales", comment="Daily aggregated sales materialized view")
def daily_sales():
    return (
        spark.read.table("orders_stream_silver")
        .groupBy(F.to_date("order_ts").alias("order_date"), "channel")
        .agg(F.sum("net_amount").alias("revenue"), F.countDistinct("order_id").alias("orders"))
    )
