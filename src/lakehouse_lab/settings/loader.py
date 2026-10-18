from __future__ import annotations

from datetime import datetime
from functools import lru_cache
from importlib.resources import files

import yaml

from lakehouse_lab.settings.models import (
    BadDataScenario,
    CdcScenario,
    DataProfile,
    ScenarioProfile,
    SchemaDriftScenario,
    SkewScenario,
)


def _load_yaml(
    filename: str,
) -> dict:

    config_path = (
        files("lakehouse_lab.settings")
        .joinpath(filename)
    )

    with config_path.open(
        "r",
        encoding="utf-8",
    ) as file:
        content = yaml.safe_load(file)

    if not isinstance(content, dict):
        raise ValueError(
            f"{filename} must contain "
            "a YAML mapping."
        )

    return content


@lru_cache(maxsize=1)
def _load_environment_profiles() -> dict:
    return _load_yaml(
        "env_profiles.yml"
    )


@lru_cache(maxsize=1)
def _load_scenario_profiles() -> dict:
    return _load_yaml(
        "scenario_profiles.yml"
    )


def _validate_rate(
    name: str,
    value: float,
) -> float:

    value = float(value)

    if not 0.0 <= value <= 1.0:
        raise ValueError(
            f"{name} must be between "
            f"0.0 and 1.0. Got {value}."
        )

    return value


def get_environment_profile(
    env: str,
) -> DataProfile:

    env = env.lower()

    profiles = (
        _load_environment_profiles()
    )

    if env not in profiles:
        raise ValueError(
            f"Unsupported environment '{env}'. "
            f"Expected one of: "
            f"{sorted(profiles)}"
        )

    config = profiles[env]

    fixed_now = config.get(
        "fixed_now"
    )

    if fixed_now is not None:
        fixed_now = datetime.fromisoformat(
            fixed_now
        )

    return DataProfile(
        customers=config["customers"],
        orders=config["orders"],
        events=config["events"],

        customer_seed=
            config["customer_seed"],

        order_seed=
            config["order_seed"],

        event_seed=
            config["event_seed"],

        order_history_days=
            config["order_history_days"],

        event_history_minutes=
            config["event_history_minutes"],

        duplicate_orders=
            config.get(
                "duplicate_orders",
                1,
            ),

        fixed_now=fixed_now,

        scenario_profile=
            config.get(
                "scenario_profile",
                "baseline",
            ),
    )


def get_scenario_profile(
    name: str,
) -> ScenarioProfile:

    profiles = (
        _load_scenario_profiles()
    )

    if name not in profiles:
        raise ValueError(
            f"Unsupported scenario profile "
            f"'{name}'. Expected one of: "
            f"{sorted(profiles)}"
        )

    config = profiles[name]

    bad_data = config["bad_data"]
    schema_drift = config[
        "schema_drift"
    ]
    skew = config["skew"]
    cdc = config["cdc"]

    # Validate CDC new customer count
    new_customer_count = cdc.get("new_customer_count")

    if isinstance(new_customer_count, bool) or not isinstance(
            new_customer_count, int
    ):
        raise ValueError(
            "cdc.new_customer_count must be an integer"
        )

    if new_customer_count < 0:
        raise ValueError(
            "cdc.new_customer_count must be >= 0"
        )

    return ScenarioProfile(
        seed=int(config["seed"]),

        bad_data=BadDataScenario(
            enabled=bad_data["enabled"],

            null_customer_rate=
            _validate_rate(
                "null_customer_rate",
                bad_data[
                    "null_customer_rate"
                ],
            ),

            negative_amount_rate=
            _validate_rate(
                "negative_amount_rate",
                bad_data[
                    "negative_amount_rate"
                ],
            ),

            invalid_country_rate=
            _validate_rate(
                "invalid_country_rate",
                bad_data[
                    "invalid_country_rate"
                ],
            ),
        ),

        schema_drift=SchemaDriftScenario(
            enabled=
            schema_drift["enabled"],

            extra_order_column=
            schema_drift[
                "extra_order_column"
            ],

            extra_event_column=
            schema_drift[
                "extra_event_column"
            ],
        ),

        skew=SkewScenario(
            enabled=skew["enabled"],

            hot_customer_id=
            skew["hot_customer_id"],

            hot_customer_rate=
            _validate_rate(
                "hot_customer_rate",
                skew[
                    "hot_customer_rate"
                ],
            ),
        ),

        cdc=CdcScenario(
            enabled=cdc["enabled"],

            update_rate=_validate_rate(
                "update_rate",
                cdc["update_rate"],
            ),

            delete_rate=_validate_rate(
                "delete_rate",
                cdc["delete_rate"],
            ),

            new_customer_count=new_customer_count,
        ),
    )