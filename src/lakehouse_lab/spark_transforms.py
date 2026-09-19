def clean_customers(df):
    from pyspark.sql import functions as F
    return (
        df.filter(F.col("customer_id").isNotNull())
          .withColumn("email", F.lower(F.trim("email")))
          .withColumn("country", F.upper(F.trim("country")))
          .dropDuplicates(["customer_id"])
    )

def clean_orders(df):
    from pyspark.sql import functions as F
    return (
        df.filter(F.col("order_id").isNotNull())
          .filter(F.col("customer_id").isNotNull())
          .withColumn("order_ts", F.to_timestamp("order_ts"))
          .withColumn("gross_amount", F.col("gross_amount").cast("decimal(18,2)"))
          .withColumn("discount_amount", F.col("discount_amount").cast("decimal(18,2)"))
          .withColumn("net_amount", F.col("gross_amount") - F.col("discount_amount"))
          .dropDuplicates(["order_id"])
    )

def clean_events(df):
    from pyspark.sql import functions as F
    cleaned = (
        df.filter(F.col("event_id").isNotNull())
        .withColumn("event_ts", F.to_timestamp("event_ts"))
    )
    if df.isStreaming:
        return (
            cleaned
            .withWatermark("event_ts", "30 minutes")
            .dropDuplicatesWithinWatermark(["event_id"])
        )
    return cleaned.dropDuplicates(["event_id"])
