# 14 — Declarative Automation Bundles (DABs)

The current product name is **Declarative Automation Bundles**; the previous name was **Databricks Asset Bundles**, which is why many engineers still say “DABs”.

## Mental model

A Bundle is the deployable contract for the project:

```text
source code + SQL + wheel artifact + resource YAML + target variables
                              ↓
                 databricks bundle validate
                              ↓
                  databricks bundle deploy
                              ↓
       Jobs / Pipelines / UC resources / analytics assets
```

The active resources in this lab are split by responsibility:

- `resources/01_unity_catalog.yml` — schemas + managed Volume.
- `resources/02_jobs.yml` — five-task serverless workflow.
- `resources/03_pipeline.yml` — Lakeflow declarative pipeline lab.
- `resources/90_analytics_optional.yml.example` — Dashboard + Genie source-control pattern after UI authoring/export.
- `resources/91_alert_optional.yml.example` — SQL Alert v2 pattern after workspace-specific authoring.

## Commands

After OAuth login:

```bash
export DATABRICKS_CONFIG_PROFILE=databricks-free

databricks bundle validate -t dev --var catalog=lakehouse_lab
databricks bundle deploy   -t dev --var catalog=lakehouse_lab
databricks bundle summary  -t dev --var catalog=lakehouse_lab
databricks bundle run e2e_lakehouse -t dev --var catalog=lakehouse_lab
databricks bundle run quality_pipeline_lab -t dev --var catalog=lakehouse_lab
```

## Variables and substitutions

Study these expressions:

```yaml
${var.catalog}
${var.raw_volume}
${resources.schemas.bronze.name}
${bundle.target}
```

A variable is deployment input. A resource substitution refers to an object defined elsewhere in the Bundle. Keep resource names stable in this single-user lab because Python and SQL intentionally refer to canonical schemas such as `bronze` and `gold`.

## Why a wheel?

The transformation code is packaged rather than copied into five notebooks. That gives you normal Python modules, unit tests, versioned artifacts, reusable functions and a cleaner separation between orchestration and business logic.

## Direct deployment engine

The project uses the current direct deployment engine and pins a sufficiently new CLI because current Bundle support for newer resources—including Genie source-controlled resources when you enable the optional file—depends on recent CLI versions.

## Exercise

Add a `qa` target. Do not copy the whole project. Override only what changes: catalog, workspace, permissions or resource presets. Explain why environment differences should live in configuration rather than branches full of duplicated code.
