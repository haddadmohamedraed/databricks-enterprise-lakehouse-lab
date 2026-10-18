from datetime import datetime, timezone

from lakehouse_lab.generation.customers import (
    generate_customers,
)
from lakehouse_lab.generation.events import (
    generate_events,
)
from lakehouse_lab.generation.orders import (
    generate_orders,
)
from lakehouse_lab.generation.products import (
    generate_products,
)
from lakehouse_lab.settings import (
    get_environment_profile,
    get_scenario_profile
)
from lakehouse_lab.generation.scenarios import (
    inject_bad_data, inject_order_skew
)
from lakehouse_lab.generation.cdc import (
    generate_customer_cdc_events,
)

def generate_environment_data(
    env: str,
) -> dict[str, list[dict]]:

    profile = get_environment_profile(
        env
    )

    scenario = get_scenario_profile(
        profile.scenario_profile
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

    orders = inject_order_skew(
        orders=orders,
        scenario=scenario.skew,
        seed=scenario.seed + 100,
    )

    customers, orders = inject_bad_data(
        customers=customers,
        orders=orders,
        scenario=scenario.bad_data,
        seed=scenario.seed,
    )

    customers_cdc = (
        generate_customer_cdc_events(
            customers=customers,
            scenario=scenario.cdc,
            seed=scenario.seed + 200,
            now=now,
        )
    )

    return {
        "customers": customers,
        "orders": orders,
        "events": events,
        "products": products,
        "customers_cdc": customers_cdc
    }