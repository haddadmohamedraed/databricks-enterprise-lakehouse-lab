from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone


EVENT_TYPES = [
    "PAGE_VIEW",
    "ADD_TO_CART",
    "CHECKOUT",
]


def generate_events(
    start_id: int = 1,
    n: int = 500,
    seed: int = 44,
    customer_count: int = 200,
    history_minutes: int = 120,
    now: datetime | None = None,
) -> list[dict]:

    randomizer = random.Random(
        seed + start_id
    )

    now = now or datetime.now(
        timezone.utc
    )

    rows = []

    for event_id in range(
        start_id,
        start_id + n,
    ):

        rows.append(
            {
                "event_id": event_id,

                "customer_id":
                    randomizer.randint(
                        1,
                        customer_count,
                    ),

                "event_type":
                    randomizer.choice(
                        EVENT_TYPES
                    ),

                "event_ts":
                    (
                        now
                        - timedelta(
                            minutes=
                                randomizer.randint(
                                    0,
                                    history_minutes,
                                )
                        )
                    ).isoformat(),
            }
        )

    return rows