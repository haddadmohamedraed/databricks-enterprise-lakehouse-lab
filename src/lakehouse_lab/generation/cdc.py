from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone

from lakehouse_lab.settings import CdcScenario


SEGMENTS = [
    "NEW",
    "LOYAL",
    "VIP",
]


def _sample_customer_ids(
    customer_ids: list[int],
    rate: float,
    randomizer: random.Random,
) -> set[int]:

    if rate <= 0.0:
        return set()

    size = int(
        round(
            len(customer_ids) * rate
        )
    )

    if size == 0:
        return set()

    return set(
        randomizer.sample(
            customer_ids,
            size,
        )
    )


def _next_segment(
    current_segment: str,
) -> str:

    index = SEGMENTS.index(
        current_segment
    )

    return SEGMENTS[
        (index + 1) % len(SEGMENTS)
    ]


def generate_customer_cdc_events(
    customers: list[dict],
    scenario: CdcScenario,
    seed: int,
    now: datetime | None = None,
) -> list[dict]:

    if not scenario.enabled:
        return []

    randomizer = random.Random(seed)

    now = now or datetime.now(
        timezone.utc
    )

    customer_ids = sorted(
        customer["customer_id"]
        for customer in customers
    )

    update_ids = _sample_customer_ids(
        customer_ids,
        scenario.update_rate,
        randomizer,
    )

    delete_ids = _sample_customer_ids(
        customer_ids,
        scenario.delete_rate,
        randomizer,
    )

    events = []
    event_id = 1

    #
    # Initial hydration
    #
    for customer in customers:

        events.append(
            {
                "event_id": event_id,
                "customer_id":
                    customer["customer_id"],
                "email":
                    customer["email"],
                "country":
                    customer["country"],
                "segment":
                    customer["segment"],
                "operation": "INSERT",
                "sequence_num": 1,
                "event_ts": (
                    now
                    - timedelta(minutes=30)
                ).isoformat(),
            }
        )

        event_id += 1

    #
    # Updates
    #
    customers_by_id = {
        customer["customer_id"]:
            customer
        for customer in customers
    }

    for customer_id in sorted(update_ids):

        customer = (
            customers_by_id[customer_id]
        )

        events.append(
            {
                "event_id": event_id,
                "customer_id":
                    customer_id,
                "email":
                    customer["email"],
                "country":
                    customer["country"],
                "segment":
                    _next_segment(
                        customer["segment"]
                    ),
                "operation": "UPDATE",
                "sequence_num": 2,
                "event_ts": (
                    now
                    - timedelta(minutes=20)
                ).isoformat(),
            }
        )

        event_id += 1

    #
    # Deletes
    #
    for customer_id in sorted(delete_ids):

        events.append(
            {
                "event_id": event_id,
                "customer_id":
                    customer_id,
                "email": None,
                "country": None,
                "segment": None,
                "operation": "DELETE",
                "sequence_num": 3,
                "event_ts": (
                    now
                    - timedelta(minutes=10)
                ).isoformat(),
            }
        )

        event_id += 1

    #
    # New customers arriving after initial hydration
    #
    max_customer_id = max(
        customer_ids,
        default=0,
    )

    for offset in range(
        1,
        scenario.new_customer_count + 1,
    ):

        customer_id = (
            max_customer_id + offset
        )

        events.append(
            {
                "event_id": event_id,
                "customer_id":
                    customer_id,
                "email":
                    f"customer{customer_id}"
                    "@example.com",
                "country":
                    randomizer.choice(
                        [
                            "FR",
                            "DE",
                            "IT",
                            "GB",
                            "ES",
                        ]
                    ),
                "segment": "NEW",
                "operation": "INSERT",
                "sequence_num": 1,
                "event_ts": (
                    now
                    - timedelta(minutes=5)
                ).isoformat(),
            }
        )

        event_id += 1

    return events