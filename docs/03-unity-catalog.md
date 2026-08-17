# 03 — Unity Catalog: governance plane

Unity Catalog is not “where the Parquet files live”. It is the **governance/control plane around data and AI assets**: namespace, permissions, ownership, discovery, lineage and governed access to storage objects.

## Object hierarchy used by the lab

```text
Metastore
└── Catalog: lakehouse_lab (or your chosen catalog)
    ├── bronze
    │   ├── raw_landing     ← managed Volume for non-tabular source files
    │   └── *_raw           ← managed Delta tables
    ├── silver              ← conformed Delta tables
    ├── gold                ← fact + dimensions
    ├── semantic            ← Metric Views
    ├── ops                 ← quarantine / event logs / operational assets
    └── pipeline_lab        ← Lakeflow pipeline outputs
```

The parent catalog is intentionally not created by the active Bundle because Free Edition users can have different catalog permissions. You choose an existing catalog or create one manually, then the Bundle creates project schemas and the Volume.

## Core securable concepts

Practice the difference between:

- **Ownership** — the principal that controls the object and can delegate.
- **USE CATALOG / USE SCHEMA** — traversal privileges in the namespace.
- **SELECT / MODIFY** — table/view read and data mutation.
- **READ VOLUME / WRITE VOLUME** — non-tabular file access through Volumes.
- **Managed object** — Databricks/UC manages data lifecycle at its managed location.
- **External object** — UC governs an object whose storage lifecycle/location is externally managed.

Free Edition uses managed storage for this lab. The Azure extension explains storage credentials and external locations without requiring you to pay for ADLS.

## Inspection lab

```sql
SHOW CATALOGS;
SHOW SCHEMAS IN lakehouse_lab;
SHOW VOLUMES IN lakehouse_lab.bronze;
SHOW TABLES IN lakehouse_lab.gold;
DESCRIBE TABLE EXTENDED lakehouse_lab.gold.fact_sales;
SHOW GRANTS ON SCHEMA lakehouse_lab.gold;
```

Add comments and inspect them in Catalog Explorer:

```sql
COMMENT ON TABLE lakehouse_lab.gold.fact_sales IS
  'Transaction-grain fact table feeding governed sales semantics';
```

Run the queries in `sql/governance/unity_catalog_lab.sql` one block at a time.

## Lineage

After the job runs, open **Catalog → gold → fact_sales → Lineage**. Trace the upstream relationships. Then compare UI lineage with `system.access.table_lineage` if that system table is visible to you.

Lineage is valuable for impact analysis: “If I change `silver.orders.net_amount`, what semantic objects and dashboards depend on it?”

## Metadata and governance topics to extend

The repository points you toward the concepts a Lead/Senior engineer should recognize even when the Free lab does not need every one of them:

- tags and governed metadata;
- row filters and column masks;
- attribute-based access control (ABAC) where applicable;
- system tables / audit and lineage;
- storage credentials and external locations;
- workspace/catalog binding and environment isolation;
- service principals / workload identity;
- least privilege and group-based ownership.

For Azure storage governance, continue to `enterprise/azure/README.md`.
