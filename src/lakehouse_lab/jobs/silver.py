from lakehouse_lab.jobs._common import parser, spark_session
from lakehouse_lab.config import LabConfig
from lakehouse_lab.spark_transforms import (
    clean_customers,
    clean_events,
    classify_orders,
    select_latest_orders
)


def main(**kwargs):
    catalog = kwargs.get("catalog") if kwargs else parser().parse_args().catalog

    spark = spark_session()
    c = LabConfig(catalog)

    # Read Bronze tables
    bronze_customers = spark.table(c.table("bronze", "customers_raw"))
    bronze_orders = spark.table(c.table("bronze", "orders_raw"))
    bronze_products = spark.table(c.table("bronze", "products_raw"))
    bronze_events = spark.table(c.table("bronze", "events_raw"))

    # Transform customers
    customers = clean_customers(bronze_customers)

    latest_orders = select_latest_orders(
        bronze_orders
    )

    # Classify orders into valid and invalid datasets
    orders, invalid_orders = classify_orders(latest_orders)

    # Transform products
    products = bronze_products.dropDuplicates(["product_id"])

    # Transform events
    events = clean_events(bronze_events)

    # Write valid Silver datasets
    for name, df in [
        ("customers", customers),
        ("orders", orders),
        ("products", products),
        ("events", events)
    ]:
        (
            df.write
            .format("delta")
            .mode("overwrite")
            .option("overwriteSchema", "true")
            .saveAsTable(c.table("silver", name))
        )

    # Quarantine invalid orders
    (
        invalid_orders.write
        .format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .saveAsTable(c.table("ops", "orders_quarantine"))
    )


if __name__ == "__main__":
    main()