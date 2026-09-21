from lakehouse_lab.jobs._common import parser, spark_session
from lakehouse_lab.config import LabConfig
from lakehouse_lab.data_generator_V2 import generate_environment_data


def _write_json_dataset(spark, path, rows):
    """
    Write a generated dataset as JSON into the environment raw volume.
    """
    (
        spark.createDataFrame(rows)
        .coalesce(1)
        .write
        .mode("overwrite")
        .json(path)
    )


def main(**kwargs):
    # ---------------------------------------------------------
    # Parameters
    # ---------------------------------------------------------

    if kwargs:
        catalog = kwargs["catalog"]
        raw_volume = kwargs.get("raw_volume", "raw_landing")
        env = kwargs.get("env", "dev")
    else:
        # _common.parser supports additional arguments through parser(*extra)
        args = parser("env").parse_args()

        catalog = args.catalog
        raw_volume = args.raw_volume
        env = args.env or "dev"

    env = env.lower()

    print(f"Environment : {env}")
    print(f"Catalog     : {catalog}")
    print(f"Raw volume  : {raw_volume}")

    # ---------------------------------------------------------
    # Spark / project configuration
    # ---------------------------------------------------------

    spark = spark_session()

    config = LabConfig(
        catalog=catalog,
        raw_volume=raw_volume,
    )

    # ---------------------------------------------------------
    # Unity Catalog objects
    # ---------------------------------------------------------

    # Normally created by the Bundle.
    # Keeping IF NOT EXISTS makes bootstrap independently runnable.
    schemas = [
        "bronze",
        "silver",
        "gold",
        "semantic",
        "ops",
        "pipeline_lab",
    ]

    for schema in schemas:
        spark.sql(
            f"CREATE SCHEMA IF NOT EXISTS "
            f"{catalog}.{schema}"
        )

    spark.sql(
        f"CREATE VOLUME IF NOT EXISTS "
        f"{catalog}.bronze.{raw_volume}"
    )

    # ---------------------------------------------------------
    # Generate environment-specific source data
    # ---------------------------------------------------------

    data = generate_environment_data(env)

    # Example:
    #
    # {
    #     "customers": [...],
    #     "orders": [...],
    #     "events": [...],
    #     "products": [...]
    # }

    base = config.volume_root

    # ---------------------------------------------------------
    # Seed raw volume
    # ---------------------------------------------------------

    for dataset_name, rows in data.items():
        path = f"{base}/{dataset_name}"

        _write_json_dataset(
            spark=spark,
            path=path,
            rows=rows,
        )

        print(
            f"Seeded {dataset_name}: "
            f"{len(rows)} rows -> {path}"
        )

    # ---------------------------------------------------------
    # Summary
    # ---------------------------------------------------------

    print()
    print("Bootstrap completed")
    print(f"Environment : {env}")
    print(f"Location    : {base}")

    for dataset_name, rows in data.items():
        print(
            f"{dataset_name:<10}: {len(rows):>8} rows"
        )


if __name__ == "__main__":
    main()