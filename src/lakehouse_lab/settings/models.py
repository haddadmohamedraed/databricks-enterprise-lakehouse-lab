from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class BadDataScenario:
    enabled: bool

    null_customer_rate: float = 0.0
    negative_amount_rate: float = 0.0
    invalid_country_rate: float = 0.0


@dataclass(frozen=True)
class SchemaDriftScenario:
    enabled: bool

    extra_order_column: bool = False
    extra_event_column: bool = False


@dataclass(frozen=True)
class SkewScenario:
    enabled: bool

    hot_customer_id: int = 1
    hot_customer_rate: float = 0.0

@dataclass(frozen=True)
class CdcScenario:
    enabled: bool

    update_rate: float = 0.0
    delete_rate: float = 0.0
    new_customer_count: int = 0


@dataclass(frozen=True)
class ScenarioProfile:
    seed: int
    bad_data: BadDataScenario
    schema_drift: SchemaDriftScenario
    skew: SkewScenario
    cdc: CdcScenario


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

    fixed_now: datetime | None = None

    scenario_profile: str = "baseline"