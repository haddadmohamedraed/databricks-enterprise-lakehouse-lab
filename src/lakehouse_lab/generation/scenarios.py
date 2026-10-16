from __future__ import annotations

import random

from lakehouse_lab.settings import (
    BadDataScenario,
)


INVALID_COUNTRY = "INVALID_COUNTRY"


def _sample_values(
    values: list[int],
    rate: float,
    randomizer: random.Random,
) -> set[int]:
    """
    Select an exact, deterministic subset of values
    according to the configured rate.
    """

    if rate <= 0.0:
        return set()

    sample_size = int(
        round(len(values) * rate)
    )

    if sample_size == 0:
        return set()

    return set(
        randomizer.sample(
            values,
            sample_size,
        )
    )


def inject_bad_data(
    customers: list[dict],
    orders: list[dict],
    scenario: BadDataScenario,
    seed: int,
) -> tuple[list[dict], list[dict]]:
    """
    Inject deterministic data-quality problems into
    generated customer and order datasets.

    Base generators remain responsible only for
    generating valid business data.
    """

    customers = [
        dict(row)
        for row in customers
    ]

    orders = [
        dict(row)
        for row in orders
    ]

    if not scenario.enabled:
        return customers, orders

    randomizer = random.Random(seed)

    customer_ids = sorted(
        {
            row["customer_id"]
            for row in customers
        }
    )

    order_ids = sorted(
        {
            row["order_id"]
            for row in orders
        }
    )

    invalid_country_customers = (
        _sample_values(
            customer_ids,
            scenario.invalid_country_rate,
            randomizer,
        )
    )

    null_customer_orders = (
        _sample_values(
            order_ids,
            scenario.null_customer_rate,
            randomizer,
        )
    )

    negative_amount_orders = (
        _sample_values(
            order_ids,
            scenario.negative_amount_rate,
            randomizer,
        )
    )

    for customer in customers:
        if (
            customer["customer_id"]
            in invalid_country_customers
        ):
            customer["country"] = (
                INVALID_COUNTRY
            )

    for order in orders:

        if (
            order["order_id"]
            in null_customer_orders
        ):
            order["customer_id"] = None

        if (
            order["order_id"]
            in negative_amount_orders
        ):
            order["gross_amount"] = (
                -abs(
                    order["gross_amount"]
                )
            )

    return customers, orders