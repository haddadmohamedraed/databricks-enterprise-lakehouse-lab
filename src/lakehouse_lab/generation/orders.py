from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone

from lakehouse_lab.generation.products import PRODUCTS


CHANNELS = [
    "WEB",
    "MOBILE",
    "STORE",
]


STATUSES = [
    "PAID",
    "SHIPPED",
    "SHIPPED",
    "CANCELLED",
]


DISCOUNT_RATES = [
    0,
    0,
    0.05,
    0.10,
]


def generate_orders(
    n: int = 1_200,
    seed: int = 43,
    customer_count: int = 200,
    history_days: int = 400,
    duplicate_orders: int = 1,
    now: datetime | None = None,
) -> list[dict]:

    randomizer = random.Random(seed)

    now = now or datetime.now(
        timezone.utc
    )

    rows = []

    for order_id in range(1, n + 1):

        product = randomizer.choice(
            PRODUCTS
        )

        quantity = randomizer.randint(
            1,
            3,
        )

        gross_amount = round(
            product[3] * quantity,
            2,
        )

        discount_amount = round(
            gross_amount
            * randomizer.choice(
                DISCOUNT_RATES
            ),
            2,
        )

        rows.append(
            {
                "order_id": order_id,

                "customer_id":
                    randomizer.randint(
                        1,
                        customer_count,
                    ),

                "product_id":
                    product[0],

                "quantity":
                    quantity,

                "gross_amount":
                    gross_amount,

                "discount_amount":
                    discount_amount,

                "status":
                    randomizer.choice(
                        STATUSES
                    ),

                "channel":
                    randomizer.choice(
                        CHANNELS
                    ),

                "order_ts":
                    (
                        now
                        - timedelta(
                            days=randomizer.randint(
                                0,
                                history_days,
                            ),
                            minutes=randomizer.randint(
                                0,
                                1_440,
                            ),
                        )
                    ).isoformat(),
            }
        )

    for index in range(
        duplicate_orders
    ):
        rows.append(
            dict(
                rows[10 + index]
            )
        )

    return rows