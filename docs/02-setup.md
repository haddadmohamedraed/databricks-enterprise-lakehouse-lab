# 02 — Setup and first deployment

## 1. Local tools

You need Git, Python 3.10+, the current Databricks CLI and a GitHub account if you want the full CI exercise.

```bash
git --version
python3 --version
databricks version
```

Create a local environment and run the non-Spark tests:

```bash
./scripts/setup_local.sh
```

## 2. Authenticate to Free Edition

Use interactive OAuth U2M:

```bash
databricks auth login --host https://<workspace-host> --profile databricks-free
databricks current-user me -p databricks-free
export DATABRICKS_CONFIG_PROFILE=databricks-free
```

The environment variable lets you keep using the `dev` bundle target without mixing `--profile` and `--target` flags on every Bundle command.

## 3. Pick the catalog

In SQL Editor:

```sql
SELECT current_catalog();
SHOW CATALOGS;
```

If allowed:

```sql
CREATE CATALOG IF NOT EXISTS lakehouse_lab
COMMENT 'Hands-on Databricks enterprise lakehouse lab';
```

Otherwise choose an existing catalog where you can create schemas. Every command below accepts `--var catalog=<name>`.

## 4. Validate configuration against the workspace

```bash
databricks bundle validate -t dev --var catalog=lakehouse_lab
```

Read the resolved output. You should see schemas, the managed Volume, one end-to-end Job and one Lakeflow pipeline lab.

## 5. Deploy

```bash
databricks bundle deploy -t dev --var catalog=lakehouse_lab
```

Then inspect:

- **Catalog** → your catalog → `bronze`, `silver`, `gold`, `semantic`, `ops`, `pipeline_lab`.
- **Jobs & Pipelines** → the deployed end-to-end job and quality pipeline.

## 6. Run the end-to-end job

```bash
databricks bundle run e2e_lakehouse -t dev --var catalog=lakehouse_lab
```

The workflow seeds source JSON in a UC managed Volume, writes Bronze Delta, cleans Silver, builds Gold facts/dimensions, creates a Metric View and runs business guardrails.

## 7. Run the pipeline lab

After the seed task has produced files:

```bash
databricks bundle run quality_pipeline_lab -t dev --var catalog=lakehouse_lab
```

If your CLI asks for a full refresh or pipeline update mode, use the normal triggered update. Keep Free Edition workloads on demand rather than continuous.

## 8. First verification queries

```sql
SELECT COUNT(*) FROM lakehouse_lab.bronze.orders_raw;
SELECT COUNT(*) FROM lakehouse_lab.silver.orders;
SELECT COUNT(*) FROM lakehouse_lab.gold.fact_sales;
DESCRIBE HISTORY lakehouse_lab.gold.fact_sales;
```

Metric query:

```sql
SELECT `Country`, `Channel`,
       MEASURE(`Revenue`) AS revenue,
       MEASURE(`Order Count`) AS orders
FROM lakehouse_lab.semantic.sales_metrics
GROUP BY ALL
ORDER BY revenue DESC;
```

## Free Edition note

The repo assumes serverless compute and deliberately avoids classic cluster configuration. Enterprise-only infrastructure lives under `enterprise/azure/`.
