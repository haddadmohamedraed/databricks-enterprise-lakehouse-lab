# Bundle resources

This directory answers **what Databricks should exist after deployment**.

| File | Responsibility | Core or optional |
|---|---|---|
| `01_unity_catalog.yml` | UC schemas and raw landing Volume | Core |
| `02_jobs.yml` | serverless orchestration | Core |
| `03_pipeline.yml` | Auto Loader + expectations pipeline | Core lab |
| `90_analytics_optional.yml.example` | Dashboard + Genie generated assets | Optional after UI authoring |
| `91_alert_optional.yml.example` | SQL Alert v2 | Optional after warehouse-specific setup |

Do not put transformation logic here. YAML should describe resources and wiring; PySpark/SQL should describe data behavior.
