def clean_customers(df):
    from pyspark.sql import functions as F
    return (
        df.filter(F.col("customer_id").isNotNull())
          .withColumn("email", F.lower(F.trim("email")))
          .withColumn("country", F.upper(F.trim("country")))
          .dropDuplicates(["customer_id"])
    )

def normalize_orders(df):
    from pyspark.sql import functions as F

    return (
        df
        .withColumn(
            "order_ts",
            F.to_timestamp("order_ts"),
        )
        .withColumn(
            "gross_amount",
            F.col("gross_amount")
            .cast("decimal(18,2)"),
        )
        .withColumn(
            "discount_amount",
            F.col("discount_amount")
            .cast("decimal(18,2)"),
        )
        .withColumn(
            "net_amount",
            F.col("gross_amount")
            - F.col("discount_amount"),
        )
    )


def classify_orders(df):
    from pyspark.sql import functions as F

    normalized = normalize_orders(df)

    classified = (
        normalized
        .withColumn(
            "_dq_reason",
            F.concat_ws(
                ",",
                F.when(
                    F.col("order_id").isNull(),
                    F.lit("NULL_ORDER_ID"),
                ),
                F.when(
                    F.col("customer_id").isNull(),
                    F.lit("NULL_CUSTOMER_ID"),
                ),
                F.when(
                    F.col("gross_amount").isNull(),
                    F.lit("NULL_GROSS_AMOUNT"),
                ),
                F.when(
                    F.col("gross_amount") < 0,
                    F.lit("NEGATIVE_GROSS_AMOUNT"),
                ),
            ),
        )
        .withColumn(
            "_dq_valid",
            F.col("_dq_reason") == "",
        )
    )

    valid = (
        classified
        .filter(F.col("_dq_valid"))
        .drop(
            "_dq_valid",
            "_dq_reason",
        )
        #.dropDuplicates(["order_id"])
    )

    invalid = (
        classified
        .filter(~F.col("_dq_valid"))
        .drop("_dq_valid")
    )

    return valid, invalid


def clean_orders(df):
    valid, _ = classify_orders(df)
    return valid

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

def select_latest_orders(df):
    from pyspark.sql import functions as F
    from pyspark.sql.window import Window

    latest_order_window = (
        Window
        .partitionBy("order_id")
        .orderBy(
            F.to_timestamp(
                "_source_generated_at"
            ).desc(),
            F.col(
                "_source_batch_id"
            ).desc(),
        )
    )

    return (
        df
        .withColumn(
            "_version_rank",
            F.row_number().over(
                latest_order_window
            ),
        )
        .filter(
            F.col("_version_rank") == 1
        )
        .drop("_version_rank")
    )
