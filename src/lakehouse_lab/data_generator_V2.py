from __future__ import annotations

import random
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from importlib.resources import files

import yaml


COUNTRIES = ["FR", "DE", "IT", "GB", "ES"]
CHANNELS = ["WEB", "MOBILE", "STORE"]

PRODUCTS = [
    (1, "Classic Bag", "BAGS", 5200.0),
    (2, "Silk Scarf", "ACCESSORIES", 620.0),
    (3, "Eau de Parfum", "FRAGRANCE", 180.0),
    (4, "Jacket", "READY_TO_WEAR", 6800.0),
    (5, "Watch", "WATCHES", 9100.0),
]


@dataclass(frozen=True)
class DataProfile:
    customers: int
    orders: int
    events: int

    customer_seed: int
    order_seed: int
    event_seed: int

    order_history_days: int
    event_history_minutes: int

    duplicate_orders: int = 1

    # Mainly useful for TEST:
    # fixed timestamp => exactly reproducible source dataset.
    fixed_now: datetime | None = None


def _load_environment_profiles() -> dict:
    config_path = files("lakehouse_lab").joinpath(
        "env_profiles.yml"
    )

    with config_path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def get_environment_profile(env: str) -> DataProfile:
    env = env.lower()

    profiles = _load_environment_profiles()

    if env not in profiles:
        raise ValueError(
            f"Unsupported environment '{env}'. "
            f"Expected one of: {sorted(profiles)}"
        )

    config = profiles[env]

    fixed_now = config.get("fixed_now")

    if fixed_now:
        fixed_now = datetime.fromisoformat(fixed_now)

    return DataProfile(
        customers=config["customers"],
        orders=config["orders"],
        events=config["events"],
        customer_seed=config["customer_seed"],
        order_seed=config["order_seed"],
        event_seed=config["event_seed"],
        order_history_days=config["order_history_days"],
        event_history_minutes=config["event_history_minutes"],
        duplicate_orders=config.get(
            "duplicate_orders",
            1,
        ),
        fixed_now=fixed_now,
    )


def generate_customers(
    n: int = 200,
    seed: int = 42,
):
    r = random.Random(seed)

    rows = []

    for i in range(1, n + 1):
        country = r.choice(COUNTRIES)

        rows.append(
            {
                "customer_id": i,
                "email": f"customer{i}@example.com",
                "country": country,
                "segment": r.choice(
                    ["NEW", "LOYAL", "VIP"]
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
):
    r = random.Random(seed)

    now = now or datetime.now(timezone.utc)

    rows = []

    for i in range(1, n + 1):
        product = r.choice(PRODUCTS)

        quantity = r.randint(1, 3)

        gross = round(
            product[3] * quantity,
            2,
        )

        discount = round(
            gross * r.choice(
                [0, 0, 0.05, 0.10]
            ),
            2,
        )

        rows.append(
            {
                "order_id": i,
                "customer_id": r.randint(
                    1,
                    customer_count,
                ),
                "product_id": product[0],
                "quantity": quantity,
                "gross_amount": gross,
                "discount_amount": discount,
                "status": r.choice(
                    [
                        "PAID",
                        "SHIPPED",
                        "SHIPPED",
                        "CANCELLED",
                    ]
                ),
                "channel": r.choice(CHANNELS),
                "order_ts": (
                    now
                    - timedelta(
                        days=r.randint(
                            0,
                            history_days,
                        ),
                        minutes=r.randint(
                            0,
                            1_440,
                        ),
                    )
                ).isoformat(),
            }
        )

    # Intentional duplicates for testing deduplication.
    for i in range(duplicate_orders):
        rows.append(
            dict(rows[10 + i])
        )

    return rows


def generate_events(
    start_id: int = 1,
    n: int = 500,
    seed: int = 44,
    customer_count: int = 200,
    history_minutes: int = 120,
    now: datetime | None = None,
):
    r = random.Random(seed + start_id)

    now = now or datetime.now(timezone.utc)

    rows = []

    for i in range(
        start_id,
        start_id + n,
    ):
        rows.append(
            {
                "event_id": i,
                "customer_id": r.randint(
                    1,
                    customer_count,
                ),
                "event_type": r.choice(
                    [
                        "PAGE_VIEW",
                        "ADD_TO_CART",
                        "CHECKOUT",
                    ]
                ),
                "event_ts": (
                    now
                    - timedelta(
                        minutes=r.randint(
                            0,
                            history_minutes,
                        )
                    )
                ).isoformat(),
            }
        )

    return rows


def generate_products():
    return [
        {
            "product_id": product[0],
            "product_name": product[1],
            "category": product[2],
            "unit_price": product[3],
        }
        for product in PRODUCTS
    ]


def generate_environment_data(
    env: str,
):
    profile = get_environment_profile(env)

    now = (
        profile.fixed_now
        if profile.fixed_now
        else datetime.now(timezone.utc)
    )

    customers = generate_customers(
        n=profile.customers,
        seed=profile.customer_seed,
    )

    orders = generate_orders(
        n=profile.orders,
        seed=profile.order_seed,
        customer_count=profile.customers,
        history_days=profile.order_history_days,
        duplicate_orders=profile.duplicate_orders,
        now=now,
    )

    events = generate_events(
        n=profile.events,
        seed=profile.event_seed,
        customer_count=profile.customers,
        history_minutes=profile.event_history_minutes,
        now=now,
    )

    products = generate_products()

    return {
        "customers": customers,
        "orders": orders,
        "events": events,
        "products": products,
    }