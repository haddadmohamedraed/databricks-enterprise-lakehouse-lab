from __future__ import annotations

from datetime import datetime
from functools import lru_cache
from importlib.resources import files

import yaml

from lakehouse_lab.settings.models import DataProfile


@lru_cache(maxsize=1)
def _load_profiles() -> dict:
    config_path = (
        files("lakehouse_lab.settings")
        .joinpath("env_profiles.yml")
    )

    with config_path.open(
        "r",
        encoding="utf-8",
    ) as file:
        profiles = yaml.safe_load(file)

    if not isinstance(profiles, dict):
        raise ValueError(
            "env_profiles.yml must contain "
            "a mapping of environment profiles."
        )

    return profiles


def get_environment_profile(
    env: str,
) -> DataProfile:

    env = env.lower()

    profiles = _load_profiles()

    if env not in profiles:
        raise ValueError(
            f"Unsupported environment '{env}'. "
            f"Expected one of: {sorted(profiles)}"
        )

    config = profiles[env]

    fixed_now = config.get("fixed_now")

    if fixed_now is not None:
        fixed_now = datetime.fromisoformat(
            fixed_now
        )

    return DataProfile(
        customers=config["customers"],
        orders=config["orders"],
        events=config["events"],

        customer_seed=config["customer_seed"],
        order_seed=config["order_seed"],
        event_seed=config["event_seed"],

        order_history_days=
            config["order_history_days"],

        event_history_minutes=
            config["event_history_minutes"],

        duplicate_orders=config.get(
            "duplicate_orders",
            1,
        ),

        fixed_now=fixed_now,
    )