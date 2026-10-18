from datetime import datetime, timezone

from lakehouse_lab.generation.cdc import (
    generate_customer_cdc_events,
)

from lakehouse_lab.settings import (
    CdcScenario,
)


NOW = datetime(
    2026,
    1,
    1,
    12,
    0,
    tzinfo=timezone.utc,
)


def _customers(n: int) -> list[dict]:
    return [
        {
            "customer_id": i,
            "email":
                f"customer{i}@example.com",
            "country": "FR",
            "segment": "NEW",
        }
        for i in range(1, n + 1)
    ]

def test_disabled_cdc_returns_no_events():

    scenario = CdcScenario(
        enabled=False,
    )

    events = generate_customer_cdc_events(
        customers=_customers(100),
        scenario=scenario,
        seed=42,
        now=NOW,
    )

    assert events == []

def test_cdc_is_deterministic():

    scenario = CdcScenario(
        enabled=True,
        update_rate=0.10,
        delete_rate=0.05,
        new_customer_count=3,
    )

    first = generate_customer_cdc_events(
        _customers(100),
        scenario,
        seed=42,
        now=NOW,
    )

    second = generate_customer_cdc_events(
        _customers(100),
        scenario,
        seed=42,
        now=NOW,
    )

    assert first == second

def test_cdc_event_counts():

    scenario = CdcScenario(
        enabled=True,
        update_rate=0.10,
        delete_rate=0.05,
        new_customer_count=3,
    )

    events = generate_customer_cdc_events(
        _customers(100),
        scenario,
        seed=42,
        now=NOW,
    )

    inserts = [
        event
        for event in events
        if event["operation"] == "INSERT"
    ]

    updates = [
        event
        for event in events
        if event["operation"] == "UPDATE"
    ]

    deletes = [
        event
        for event in events
        if event["operation"] == "DELETE"
    ]

    assert len(inserts) == 103
    assert len(updates) == 10
    assert len(deletes) == 5

    assert len(events) == 118

def test_customer_sequences_are_unique():

    scenario = CdcScenario(
        enabled=True,
        update_rate=0.50,
        delete_rate=0.25,
        new_customer_count=2,
    )

    events = generate_customer_cdc_events(
        _customers(100),
        scenario,
        seed=42,
        now=NOW,
    )

    seen = set()

    for event in events:

        identity = (
            event["customer_id"],
            event["sequence_num"],
        )

        assert identity not in seen

        seen.add(identity)