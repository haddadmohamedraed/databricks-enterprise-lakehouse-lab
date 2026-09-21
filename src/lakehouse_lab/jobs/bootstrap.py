from lakehouse_lab.jobs._common import parser, spark_session
from lakehouse_lab.config import LabConfig
from lakehouse_lab.data_generator import generate_customers, generate_orders, generate_events, PRODUCTS

SUPPORTED_ENVS = {"dev", "test", "prod"}

def _write_json_dataset(spark, path, rows):
    """Write JSON with Spark itself so the wheel task does not depend on notebook globals/dbutils."""
    (spark.createDataFrame(rows)
          .coalesce(1)
          .write.mode("overwrite")
          .json(path))


def main(**kwargs):
    if kwargs:
        catalog = kwargs["catalog"]
        raw_volume = kwargs.get("raw_volume", "raw_landing")
        env = kwargs.get("env", "dev")
    else:
        a = parser().parse_args()
        catalog, raw_volume = a.catalog, a.raw_volume
        env = getattr(a, "env", "dev")
    if env not in SUPPORTED_ENVS:
        raise ValueError(
            f"Unsupported environment '{env}'. "
            f"Expected one of: {sorted(SUPPORTED_ENVS)}"
        )

    spark = spark_session()
    c = LabConfig(catalog, raw_volume)

    print(f"Environment : {env}")
    print(f"Catalog     : {catalog}")
    print(f"Raw volume  : {raw_volume}")

    # The bundle creates these too. Keeping IF NOT EXISTS here makes the job understandable
    # and lets the Python path run independently after the catalog exists.
    for schema in ["bronze", "silver", "gold", "semantic", "ops", "pipeline_lab"]:
        spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
    spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.bronze.{raw_volume}")

    base = c.volume_root

    _write_json_dataset(spark, f"{base}/customers", generate_customers())
    _write_json_dataset(spark, f"{base}/orders", generate_orders())
    _write_json_dataset(spark, f"{base}/events", generate_events())

    products = [
        {"product_id": p[0], "product_name": p[1], "category": p[2], "unit_price": p[3]}
        for p in PRODUCTS
    ]
    _write_json_dataset(spark, f"{base}/products", products)

    print(f"Seeded source datasets under {base}")


if __name__ == "__main__":
    main()
