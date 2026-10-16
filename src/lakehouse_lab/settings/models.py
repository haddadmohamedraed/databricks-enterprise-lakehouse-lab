from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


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