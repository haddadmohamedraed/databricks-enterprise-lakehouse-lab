# 05 — Batch

`bootstrap_and_seed` writes small JSON source files to a UC managed volume. `bronze_ingestion` reads them as batch and writes Delta tables.

Inspect:

```sql
SELECT _source_file, COUNT(*) FROM lakehouse_lab.bronze.orders_raw GROUP BY _source_file;
DESCRIBE HISTORY lakehouse_lab.bronze.orders_raw;
```

Exercises: switch overwrite to append; make the job idempotent; add an ingestion batch ID; implement MERGE for mutable source records; add a control table in `ops`.
