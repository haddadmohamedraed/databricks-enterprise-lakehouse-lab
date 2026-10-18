from __future__ import annotations

from lakehouse_lab.settings import (
    SchemaDriftScenario,
)


ORDER_PRIORITIES = [
    "STANDARD",
    "EXPRESS",
    "PRIORITY",
]

DEVICE_TYPES = [
    "WEB",
    "MOBILE",
    "TABLET",
]


def evolve_orders_schema(
    orders: list[dict],
    scenario: SchemaDriftScenario,
) -> list[dict]:
    """
    Return order records with an additive schema change.

    The original rows are never mutated.
    """

    rows = [
        dict(row)
        for row in orders
    ]

    if (
        not scenario.enabled
        or not scenario.extra_order_column
    ):
        return rows

    for row in rows:
        order_id = row["order_id"]

        row["fulfillment_priority"] = (
            ORDER_PRIORITIES[
                order_id
                % len(ORDER_PRIORITIES)
            ]
        )

    return rows


def evolve_events_schema(
    events: list[dict],
    scenario: SchemaDriftScenario,
) -> list[dict]:
    """
    Return event records with an additive schema change.
    """

    rows = [
        dict(row)
        for row in events
    ]

    if (
        not scenario.enabled
        or not scenario.extra_event_column
    ):
        return rows

    for row in rows:
        event_id = row["event_id"]

        row["device_type"] = (
            DEVICE_TYPES[
                event_id
                % len(DEVICE_TYPES)
            ]
        )

    return rows