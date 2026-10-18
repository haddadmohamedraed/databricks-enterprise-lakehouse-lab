from __future__ import annotations

from datetime import datetime, timezone


def build_batch_id(
    now: datetime | None = None,
) -> str:

    now = now or datetime.now(
        timezone.utc
    )

    return now.strftime(
        "batch_%Y%m%dT%H%M%S%fZ"
    )


def add_batch_metadata(
    rows: list[dict],
    batch_id: str,
    generated_at: datetime,
) -> list[dict]:

    return [
        {
            **row,
            "_source_batch_id": batch_id,
            "_source_generated_at":
                generated_at.isoformat(),
        }
        for row in rows
    ]