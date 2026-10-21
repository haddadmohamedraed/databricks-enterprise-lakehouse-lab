from lakehouse_lab.jobs._common import parser, spark_session
from lakehouse_lab.config import LabConfig
from lakehouse_lab.generation import generate_environment_data, evolve_orders_schema
from datetime import datetime, timezone
from lakehouse_lab.generation.landing import (
    add_batch_metadata,
    build_batch_id,
)
from lakehouse_lab.settings import (
    get_environment_profile,
    get_scenario_profile,
)


def _write_json_batch(
    spark,
    base_path: str,
    dataset_name: str,
    batch_id: str,
    rows: list[dict],
) -> None:

    batch_path = (
        f"{base_path}/"
        f"{dataset_name}/"
        f"{batch_id}"
    )

    (
        spark.createDataFrame(rows)
        .coalesce(1)
        .write
        .mode("append")
        .json(batch_path)
    )

    print(
        f"Landed {len(rows)} rows "
        f"for {dataset_name} "
        f"in {batch_path}"
    )


def main(**kwargs):

    # ---------------------------------------------------------
    # Parameters
    # ---------------------------------------------------------

    if kwargs:
        catalog = kwargs["catalog"]
        raw_volume = kwargs.get("raw_volume", "raw_landing")
        env = kwargs.get("env", "dev")
        schema_version = kwargs.get("schema_version","v1").lower()
    else:
        args = parser("env", "schema_version").parse_args()

        catalog = args.catalog
        raw_volume = args.raw_volume
        env = args.env or "dev"
        schema_version = args.schema_version or "v1"

    env = env.lower()
    schema_version = schema_version.lower()

    if schema_version not in {
        "v1",
        "v2",
    }:
        raise ValueError(
            f"Unsupported schema_version: "
            f"{schema_version}"
        )

    print(f"Environment : {env}")
    print(f"Catalog     : {catalog}")
    print(f"Raw volume  : {raw_volume}")
    print(f"Schema version  : {schema_version}")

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

    if schema_version == "v2":
        profile = get_environment_profile(env)

        scenario = get_scenario_profile(
            profile.scenario_profile
        )

        if (
                not scenario.schema_drift.enabled
                or not scenario.schema_drift.extra_order_column
        ):
            raise ValueError(
                f"Schema v2 requested, but "
                f"scenario '{profile.scenario_profile}' "
                "does not enable order schema drift."
            )

        data["orders"] = evolve_orders_schema(
            orders=data["orders"],
            scenario=scenario.schema_drift,
        )

        if (
                data["orders"]
                and "fulfillment_priority"
                not in data["orders"][0]
        ):
            raise RuntimeError(
                "Schema v2 requested but "
                "'fulfillment_priority' is missing."
            )

    base = config.volume_root

    # ---------------------------------------------------------
    # Batch metadata
    # ---------------------------------------------------------

    generated_at = datetime.now(timezone.utc)

    batch_id = build_batch_id(generated_at)

    print(f"Batch ID    : {batch_id}")
    print(f"Generated at: {generated_at.isoformat()}")

    # ---------------------------------------------------------
    # Seed raw volume — immutable batches
    # ---------------------------------------------------------

    for dataset_name, rows in data.items():

        # Empty datasets cannot be used to infer a Spark schema.
        if not rows:
            print(
                f"Skipping {dataset_name}: "
                "no rows generated"
            )
            continue

        # Add source metadata to every record.
        enriched_rows = add_batch_metadata(
            rows,
            batch_id,
            generated_at,
        )

        # Write each dataset into its own batch directory.
        _write_json_batch(
            spark=spark,
            base_path=base,
            dataset_name=dataset_name,
            batch_id=batch_id,
            rows=enriched_rows,
        )

    # ---------------------------------------------------------
    # Summary
    # ---------------------------------------------------------

    print()
    print("Bootstrap completed")
    print(f"Environment : {env}")
    print(f"Batch ID    : {batch_id}")
    print(f"Location    : {base}")

    for dataset_name, rows in data.items():
        print(
            f"{dataset_name:<15}: "
            f"{len(rows):>8} rows"
        )


if __name__ == "__main__":
    main()