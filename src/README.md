# Source code

`lakehouse_lab/` is a normal Python package built into a wheel. `pipelines/` contains Databricks Lakeflow declarative pipeline source.

The wheel job is intentionally layered:

```text
bootstrap → bronze → silver → gold → semantic_and_validation
```

- `bootstrap.py` creates seed files using Spark and a UC managed Volume.
- `bronze.py` captures raw source shape plus ingestion metadata.
- `silver.py` cleans, casts, deduplicates and quarantines obvious bad rows.
- `gold.py` materializes a star-schema-like analytical model.
- `semantic.py` creates the Metric View and runs final business guardrails.

`business_rules.py` is deliberately Spark-free. That makes core rules cheap to unit-test. `spark_transforms.py` contains DataFrame transformations suitable for Spark integration tests.
