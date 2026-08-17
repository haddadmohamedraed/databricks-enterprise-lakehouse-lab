# 08 — Data Quality

Three layers are demonstrated:

1. Python unit tests for deterministic business logic.
2. Pipeline expectations (`expect_or_drop`) for streaming datasets.
3. SQL data contracts in `sql/data_quality/contracts.sql` plus a fail-fast semantic task.

Do not confuse **data quality** with **unit testing**. Unit tests prove code behavior on controlled inputs; data-quality checks prove properties of actual datasets.

Exercises: add freshness, completeness, uniqueness, referential-integrity and accepted-value checks; quarantine rejected rows with a reason column; decide which failures should warn, drop, quarantine, or fail the pipeline.
