from lakehouse_lab.generation.schema_drift import (
    evolve_events_schema,
    evolve_orders_schema,
)

from lakehouse_lab.settings import (
    SchemaDriftScenario,
    get_environment_profile,
    get_scenario_profile,
)


def test_disabled_schema_drift_keeps_orders_unchanged():

    orders = [
        {
            "order_id": 1,
            "customer_id": 10,
        }
    ]

    scenario = SchemaDriftScenario(
        enabled=False,
        extra_order_column=True,
    )

    result = evolve_orders_schema(
        orders,
        scenario,
    )

    assert result == orders

    assert (
        "fulfillment_priority"
        not in result[0]
    )

def test_orders_schema_can_evolve():

    orders = [
        {
            "order_id": 1,
            "customer_id": 10,
        },
        {
            "order_id": 2,
            "customer_id": 20,
        },
    ]

    scenario = SchemaDriftScenario(
        enabled=True,
        extra_order_column=True,
    )

    result = evolve_orders_schema(
        orders,
        scenario,
    )

    assert all(
        "fulfillment_priority" in row
        for row in result
    )

    assert (
        "fulfillment_priority"
        not in orders[0]
    )

def test_events_schema_can_evolve():

    events = [
        {
            "event_id": 1,
            "customer_id": 10,
        },
        {
            "event_id": 2,
            "customer_id": 20,
        },
    ]

    scenario = SchemaDriftScenario(
        enabled=True,
        extra_event_column=True,
    )

    result = evolve_events_schema(
        events,
        scenario,
    )

    assert all(
        "device_type" in row
        for row in result
    )

def test_order_drift_can_be_disabled_independently():

    orders = [
        {
            "order_id": 1,
            "customer_id": 10,
        }
    ]

    scenario = SchemaDriftScenario(
        enabled=True,
        extra_order_column=False,
        extra_event_column=True,
    )

    result = evolve_orders_schema(
        orders,
        scenario,
    )

    assert (
        "fulfillment_priority"
        not in result[0]
    )

def test_dev_scenario_supports_order_schema_drift():

    profile = get_environment_profile(
        "dev"
    )

    scenario = get_scenario_profile(
        profile.scenario_profile
    )

    assert scenario.schema_drift.enabled
    assert (
        scenario.schema_drift
        .extra_order_column
    )