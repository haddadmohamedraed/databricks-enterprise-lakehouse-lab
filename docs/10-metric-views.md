# 10 — Unity Catalog Metric Views and business semantics

The Gold layer answers **how analytical entities relate**. The Metric View answers **what the business means by a KPI**.

The core job creates `semantic.sales_metrics` using `CREATE OR REPLACE VIEW ... WITH METRICS LANGUAGE YAML` with YAML specification 1.1.

## Business contract in this lab

| Measure | Business meaning | Why it belongs here |
|---|---|---|
| Revenue | net amount according to the agreed order-status rule | every dashboard/Genie question must use the same definition |
| Gross Revenue | amount before discount | reusable comparison base |
| Discount Amount | total commercial discount | reusable KPI, not a chart formula |
| Order Count | distinct order business keys | avoids row-count ambiguity after joins |
| Units Sold | quantity sum | additive business measure |
| Average Order Value | revenue divided by orders | composed KPI derived from governed measures |

The repository keeps the Gold fact at transaction grain instead of materializing every aggregation. That lets the semantic layer slice the same governed measures by country, channel, category, segment and date.

## Anatomy

```text
Metric View
├── source      → gold.fact_sales
├── joins       → dim_customer / dim_product / dim_date
├── fields      → Country / Channel / Product Category / ...
├── measures    → Revenue / Orders / AOV / ...
└── metadata    → comments, formatting, agent-facing semantics
```

Open **Catalog → semantic → sales_metrics** and inspect both the visual editor and YAML representation. Compare what the UI shows with `sql/semantic/sales_metric_view.sql` and the DDL embedded in `src/lakehouse_lab/jobs/semantic.py`.

## Querying

Measures use `MEASURE()`:

```sql
SELECT
  `Country`,
  `Channel`,
  MEASURE(`Revenue`) AS revenue,
  MEASURE(`Order Count`) AS orders,
  MEASURE(`Average Order Value`) AS aov
FROM lakehouse_lab.semantic.sales_metrics
GROUP BY ALL
ORDER BY revenue DESC;
```

Do not use `SELECT *` and expect measures to aggregate themselves.

## Advanced lab: time-series semantics

`sql/semantic/sales_trends_metric_view.experimental.sql` demonstrates experimental window measures for current-period revenue, prior-year revenue and YoY growth. Read the comments before running it: runtime/YAML feature requirements for experimental Metric View functionality can change.

The important architectural idea is **composability**: define atomic measures once, then derive ratios/growth metrics from them instead of duplicating aggregation SQL in every dashboard.

## Boundary rule

Do **not** move entity cleansing into Metric Views. Email normalization, data typing, duplicate handling and reference-data conformance belong upstream. Metric Views own business-facing aggregation semantics and semantic metadata.
