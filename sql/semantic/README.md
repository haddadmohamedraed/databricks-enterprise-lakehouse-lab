# Metric View

The end-to-end job creates `catalog.semantic.sales_metrics` using current Unity Catalog semantic syntax:

```sql
CREATE OR REPLACE VIEW ... WITH METRICS LANGUAGE YAML AS $$ ... $$;
```

A Metric View is **not queried with `SELECT *` for measures**. Measures must be evaluated with `MEASURE()`.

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

Use Catalog Explorer to inspect the source, joins, fields, measures, comments, permissions and lineage. The point of the lab is that the Dashboard and Genie consume the **same governed KPI definitions** rather than reimplementing revenue logic independently.
