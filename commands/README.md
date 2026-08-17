# Command cheat sheet

## Authentication

```bash
databricks auth login --host https://<workspace-host> --profile databricks-free
databricks current-user me -p databricks-free
export DATABRICKS_CONFIG_PROFILE=databricks-free
```

## Local engineering

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest -q
python scripts/validate_repo.py
python -m pip wheel --no-deps --no-build-isolation . -w dist
```

## Bundle lifecycle

```bash
databricks bundle validate -t dev --var catalog=lakehouse_lab
databricks bundle summary  -t dev --var catalog=lakehouse_lab
databricks bundle deploy   -t dev --var catalog=lakehouse_lab
databricks bundle run e2e_lakehouse -t dev --var catalog=lakehouse_lab
databricks bundle run quality_pipeline_lab -t dev --var catalog=lakehouse_lab
```

## Git workflow

```bash
git switch -c feature/<topic>
git add .
git commit -m "feat: <change>"
git push -u origin feature/<topic>
```

## Useful SQL

```sql
SHOW CATALOGS;
SHOW SCHEMAS IN lakehouse_lab;
SHOW TABLES IN lakehouse_lab.gold;
DESCRIBE EXTENDED lakehouse_lab.gold.fact_sales;
DESCRIBE HISTORY lakehouse_lab.gold.fact_sales;
```

## Cleanup

Use Bundle destroy for Bundle-managed resources only after reviewing what it will remove:

```bash
databricks bundle destroy -t dev --var catalog=lakehouse_lab
```

Do not casually drop the parent catalog if it is shared with anything else.
