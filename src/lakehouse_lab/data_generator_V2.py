from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone

from lakehouse_lab.settings import get_environment_profile


COUNTRIES = [
    "FR",
    "DE",
    "IT",
    "GB",
    "ES",
]

CHANNELS = [
    "WEB",
    "MOBILE",
    "STORE",
]

PRODUCTS = [
    (1, "Classic Bag", "BAGS", 5200.0),
    (2, "Silk Scarf", "ACCESSORIES", 620.0),
    (3, "Eau de Parfum", "FRAGRANCE", 180.0),
    (4, "Jacket", "READY_TO_WEAR", 6800.0),
    (5, "Watch", "WATCHES", 9100.0),
]


def generate_customers(
    n: int = 200,
    seed: int = 42,
) -> list[dict]:

    randomizer = random.Random(seed)

    rows = []

    for customer_id in range(1, n + 1):
        rows.append(
            {
                "customer_id": customer_id,
                "email": (
                    f"customer{customer_id}@example.com"
                ),
                "country": randomizer.choice(
                    COUNTRIES
                ),
                "segment": randomizer.choice(
                    [
                        "NEW",
                        "LOYAL",
                        "VIP",
                    ]
                ),
            }
        )

    return rows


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
                [
                    0,
                    0,
                    0.05,
                    0.10,
                ]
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
                        [
                            "PAID",
                            "SHIPPED",
                            "SHIPPED",
                            "CANCELLED",
                        ]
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

    # Intentional duplicates used later
    # by the Silver/DQ processing.
    for index in range(
        duplicate_orders
    ):
        rows.append(
            dict(
                rows[10 + index]
            )
        )

    return rows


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
                "event_id":
                    event_id,

                "customer_id":
                    randomizer.randint(
                        1,
                        customer_count,
                    ),

                "event_type":
                    randomizer.choice(
                        [
                            "PAGE_VIEW",
                            "ADD_TO_CART",
                            "CHECKOUT",
                        ]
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


def generate_products() -> list[dict]:

    return [
        {
            "product_id":
                product[0],

            "product_name":
                product[1],

            "category":
                product[2],

            "unit_price":
                product[3],
        }
        for product in PRODUCTS
    ]


def generate_environment_data(
    env: str,
) -> dict[str, list[dict]]:

    profile = get_environment_profile(
        env
    )

    now = (
        profile.fixed_now
        if profile.fixed_now
        else datetime.now(
            timezone.utc
        )
    )

    customers = generate_customers(
        n=profile.customers,
        seed=profile.customer_seed,
    )

    orders = generate_orders(
        n=profile.orders,
        seed=profile.order_seed,
        customer_count=
            profile.customers,
        history_days=
            profile.order_history_days,
        duplicate_orders=
            profile.duplicate_orders,
        now=now,
    )

    events = generate_events(
        n=profile.events,
        seed=profile.event_seed,
        customer_count=
            profile.customers,
        history_minutes=
            profile.event_history_minutes,
        now=now,
    )

    products = generate_products()

    return {
        "customers": customers,
        "orders": orders,
        "events": events,
        "products": products,
    }