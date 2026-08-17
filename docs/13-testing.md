# 13 — Testing

Local fast loop:

```bash
pytest -q
python scripts/validate_repo.py
```

Databricks integration loop:

1. deploy to `dev`;
2. run e2e job;
3. execute `sql/data_quality/contracts.sql`;
4. inspect lineage and row counts;
5. run pipeline unit tests in the Lakeflow editor as an advanced exercise.

Testing pyramid: many pure Python tests, fewer Spark tests, fewer workspace integration tests, small number of full e2e tests.
