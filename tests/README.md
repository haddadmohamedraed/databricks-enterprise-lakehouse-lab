# Testing strategy

The project uses a test pyramid rather than calling every validation a “unit test”.

## Layer 1 — pure Python unit tests

```bash
pytest -q tests/unit
```

Fast and Spark-free. Use this for deterministic business functions.

## Layer 2 — local Spark integration tests

Install the optional local Spark dependency:

```bash
pip install -e '.[databricks-local,dev]'
pytest -q tests/integration
```

These tests verify DataFrame behavior, schemas and deduplication. They do **not** prove Databricks-specific behavior.

## Layer 3 — Databricks integration tests

Deploy/run in Free Edition and verify actual UC tables, Delta transaction history, Metric View DDL, Lakeflow expectations and event log.

## Layer 4 — data quality / regression contracts

Run SQL checks such as uniqueness, non-negative measures and referential integrity. A production project should persist results and alert on breaches rather than only printing booleans.

The distinction matters in interviews: a passing local Spark test does not validate Unity Catalog permissions, serverless runtime behavior or a Lakeflow pipeline deployment.
