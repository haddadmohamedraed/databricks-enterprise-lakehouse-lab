from datetime import (
    datetime,
    timezone,
)

from lakehouse_lab.generation.landing import (
    add_batch_metadata,
    build_batch_id,
)


def test_batch_id_is_deterministic():

    now = datetime(
        2026,
        1,
        1,
        12,
        30,
        tzinfo=timezone.utc,
    )

    assert build_batch_id(now) == (
        "batch_20260101T123000000000Z"
    )


def test_batch_metadata_is_added():

    generated_at = datetime(
        2026,
        1,
        1,
        tzinfo=timezone.utc,
    )

    rows = [
        {
            "order_id": 1,
        }
    ]

    result = add_batch_metadata(
        rows=rows,
        batch_id="batch_000001",
        generated_at=generated_at,
    )

    assert result[0][
        "_source_batch_id"
    ] == "batch_000001"

    assert (
        result[0][
            "_source_generated_at"
        ]
        == generated_at.isoformat()
    )


def test_batch_metadata_does_not_mutate_input():

    rows = [
        {
            "order_id": 1,
        }
    ]

    add_batch_metadata(
        rows=rows,
        batch_id="batch_000001",
        generated_at=datetime.now(
            timezone.utc
        ),
    )

    assert (
        "_source_batch_id"
        not in rows[0]
    )