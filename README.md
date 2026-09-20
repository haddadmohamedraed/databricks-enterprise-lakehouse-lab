# Databricks Enterprise Lakehouse Lab

A GitHub-ready, hands-on Databricks project for learning and demonstrating modern data engineering + analytics engineering end to end.

> **Target runtime:** Databricks Free Edition first.  
> **Languages:** PySpark, Python, SQL, YAML, Bash.  
> **Verified against Databricks documentation:** 2026-08-17.  
> **Important:** Free Edition is serverless-only and does not support Scala. Enterprise/Azure-only patterns live under `enterprise/azure/` and are clearly marked.

## What this repository demonstrates

- Delta Lake: ACID writes, MERGE, history, time travel, schema evolution, optimization concepts.
- Medallion architecture: raw files -> Bronze -> Silver -> Gold -> semantic layer.
- Batch ingestion and file-based streaming with Structured Streaming / Auto Loader patterns.
- Unity Catalog: catalog, schemas, managed tables, managed volumes, privileges, lineage, metadata.
- Lakeflow Jobs and a Lakeflow Spark Declarative Pipelines lab.
- Declarative Automation Bundles (formerly Databricks Asset Bundles / DABs).
- GitHub Actions CI and a deploy workflow template.
- Unit tests, integration tests, data contracts, data quality checks, and pipeline expectations.
- Dimensional modeling: facts, dimensions, surrogate keys, conformed date dimension.
- Unity Catalog Metric Views as the governed semantic layer.
- AI/BI Dashboard design and a Genie Agent setup playbook (the Bundle resource key remains `genie_spaces`).
- Monitoring: job runs, query history, lineage, Delta history, pipeline event log.
- Troubleshooting labs: schema drift, duplicates, skew, bad joins, late events, checkpoint recovery.

![Databricks Enterprise Lakehouse Lab Architecture](docs/diagrams/architecture.png)

## Architecture

```mermaid
flowchart LR
    SRC[Generated source files\nCSV + JSON] --> VOL[Unity Catalog Managed Volume]
    VOL --> B[Bronze Delta tables]
    B --> S[Silver clean/conformed tables]
    S --> G[Gold dimensional model]
    G --> MV[Unity Catalog Metric View]
    MV --> DB[AI/BI Dashboard]
    MV --> GE[Genie]
    B -. Auto Loader / Structured Streaming .-> S
    UC[Unity Catalog governance] --- VOL
    UC --- B
    UC --- S
    UC --- G
    UC --- MV
    DAB[Declarative Automation Bundles] --> JOB[Lakeflow Job]
    JOB --> B
    JOB --> S
    JOB --> G
    CI[GitHub Actions] --> DAB
```

See [docs/01-architecture.md](docs/01-architecture.md) for the full design.

## Fastest path: run it in your Free Edition workspace

### 1. Prerequisites

On Ubuntu:

```bash
git --version
python3 --version
pip --version
```

Install the current Databricks CLI and authenticate with your Free Edition workspace using OAuth U2M:

```bash
databricks auth login --host https://<your-workspace-host> --profile databricks-free
databricks current-user me -p databricks-free
export DATABRICKS_CONFIG_PROFILE=databricks-free
```

### 2. Pick or create a Unity Catalog catalog

In Databricks SQL Editor, first inspect your current catalog:

```sql
SELECT current_catalog();
```

If your user can create catalogs:

```sql
CREATE CATALOG IF NOT EXISTS lakehouse_lab
COMMENT 'Hands-on Databricks enterprise lakehouse learning project';

NOW we can use the Bootstarp script:
databricks bundle run -t dev bootstrap_catalog
```

If you cannot create a catalog, use a catalog where you have `CREATE SCHEMA` and pass it to the bundle with `--var catalog=<catalog>`.

### 3. Local validation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest -q
python scripts/validate_repo.py
```

### 4. Validate and deploy the bundle

```bash
databricks bundle validate -t dev --var catalog=lakehouse_lab

After bundle validation we should always inspect what is the deployment plan:
databricks bundle plan -t dev

databricks bundle deploy   -t dev --var catalog=lakehouse_lab

After environment separation, no need to name the catalog
```

### 5. Run the end-to-end job

```bash
databricks bundle run e2e_lakehouse -t dev --var catalog=lakehouse_lab
```

The job creates sample data, Bronze/Silver/Gold Delta tables, the semantic Metric View, and validation output. The Lakeflow declarative pipeline is a separate lab resource; run it after the seed step when you want to focus on Auto Loader and pipeline expectations.

### 6. Query the Gold layer

```sql
SELECT * FROM lakehouse_lab.gold.fact_sales LIMIT 20;
SELECT `Country`, `Channel`,
       MEASURE(`Revenue`) AS revenue,
       MEASURE(`Order Count`) AS orders
FROM lakehouse_lab.semantic.sales_metrics
GROUP BY ALL;
```

Metric views are queried with Databricks metric-view syntax; see [`sql/semantic/README.md`](sql/semantic/README.md).

## Repository map

```text
.
├── databricks.yml                  # Bundle root
├── resources/                      # Bundle resources (UC, jobs, pipeline)
├── src/lakehouse_lab/              # Reusable Python/PySpark package
├── src/pipelines/                  # Lakeflow declarative pipeline lab
├── sql/                            # Delta, UC, analytics, semantic, monitoring
├── tests/                          # Unit + integration + data-quality tests
├── docs/                           # Step-by-step course/readmes
│   ├── diagrams/                   # Mermaid source diagrams
│   └── ui/                         # Illustrative UI reference cards
├── dashboards/                     # Dashboard build/export workflow
├── genie/                          # Genie setup, instructions, questions
├── commands/                       # CLI/Git/SQL cheat sheet
├── scripts/                        # Local helpers and static validation
├── data/                           # Tiny source fixtures for tests
└── enterprise/azure/               # Paid enterprise/Azure extension
```

## Two operating modes

| Mode | Status | Purpose |
|---|---:|---|
| Free Edition | ✅ runnable | Learn and execute core Databricks platform capabilities at €0 infrastructure cost. |
| Enterprise Azure | 🟡 reference | Learn ADLS Gen2, managed identity, storage credentials, external locations, private networking, service-principal CI/CD. |

## Read this before running

- [`VALIDATION.md`](VALIDATION.md) — what was actually tested locally versus what must be verified in your workspace.
- [`commands/README.md`](commands/README.md) — copy/paste CLI and Git commands.
- [`resources/README.md`](resources/README.md), [`src/README.md`](src/README.md), [`tests/README.md`](tests/README.md), [`sql/README.md`](sql/README.md) — component-specific explanations.

## Learning route

1. [Architecture](docs/01-architecture.md)
2. [Setup & authentication](docs/02-setup.md)
3. [Unity Catalog](docs/03-unity-catalog.md)
4. [Medallion architecture](docs/04-medallion.md)
5. [Batch ingestion](docs/05-batch.md)
6. [Streaming & Auto Loader](docs/06-streaming.md)
7. [Delta Lake lab](docs/07-delta-lake.md)
8. [Data quality](docs/08-data-quality.md)
9. [Dimensional modeling](docs/09-dimensional-modeling.md)
10. [Metric Views](docs/10-metric-views.md)
11. [AI/BI Dashboards](docs/11-ai-bi-dashboard.md)
12. [Genie](docs/12-genie.md)
13. [Testing](docs/13-testing.md)
14. [Bundles / DABs](docs/14-bundles.md)
15. [CI/CD](docs/15-cicd.md)
16. [Monitoring & alerting](docs/16-monitoring.md)
17. [Troubleshooting labs](docs/17-troubleshooting.md)
18. [Spark / Databricks performance diagnostics](docs/18-spark-performance.md)

## UI images

The SVGs under `docs/ui/` are **illustrative annotated reference cards**, not fake claims of screenshots from your workspace. They show where to click and what to inspect. Once you run the project, replace them with your own screenshots if you want the repo to become a portfolio artifact.

## Official documentation used as source of truth

- Free Edition limitations: https://docs.databricks.com/aws/en/getting-started/free-edition-limitations
- Declarative Automation Bundles: https://docs.databricks.com/aws/en/dev-tools/bundles/
- Bundle resources: https://docs.databricks.com/aws/en/dev-tools/bundles/resources
- Unity Catalog: https://docs.databricks.com/aws/en/data-governance/unity-catalog/
- Lakeflow pipelines: https://docs.databricks.com/aws/en/ldp/
- Auto Loader: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/
- Metric Views: https://docs.databricks.com/aws/en/uc-semantics/metric-views/
- Dashboards: https://docs.databricks.com/aws/en/dashboards/
- Genie: https://docs.databricks.com/aws/en/genie/
- Jobs system tables: https://docs.databricks.com/aws/en/admin/system-tables/jobs
- Query history: https://docs.databricks.com/aws/en/admin/system-tables/query-history
- Pipeline event log: https://docs.databricks.com/aws/en/ldp/monitor-event-logs

## Design principle

This repository intentionally makes you answer **why** each component exists. Don't just run it. Break it, inspect the plan, observe the failure, fix it, and explain the trade-off.
