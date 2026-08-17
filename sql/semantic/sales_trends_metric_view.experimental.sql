-- ADVANCED / EXPERIMENTAL LAB (Databricks Metric View window measures).
-- Window measures are experimental as of the repository verification date.
-- Change the catalog name if you are not using `lakehouse_lab`.

CREATE OR REPLACE VIEW lakehouse_lab.semantic.sales_trends WITH METRICS LANGUAGE YAML AS
$$
version: 1.1
comment: "Advanced time-series sales semantics: current-period and prior-year revenue"
source: lakehouse_lab.gold.fact_sales
joins:
  - name: date_dim
    source: lakehouse_lab.gold.dim_date
    'on': source.date_key = date_dim.date_key
    rely:
      at_most_one_match: true
fields:
  - name: order_date
    expr: date_dim.date
  - name: month
    expr: DATE_TRUNC('MONTH', order_date)
  - name: channel
    expr: source.channel
measures:
  - name: current_revenue
    expr: SUM(source.net_amount) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
    window:
      - order: order_date
        range: current
        semiadditive: last
  - name: prior_year_revenue
    expr: SUM(source.net_amount) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
    window:
      - order: order_date
        range: current
        semiadditive: last
        offset: -12 month
  - name: yoy_growth_pct
    expr: (MEASURE(current_revenue) - MEASURE(prior_year_revenue))
      / NULLIF(MEASURE(prior_year_revenue), 0)
    format:
      type: percentage
$$;

-- Query at the month grain. The month field is defined from order_date by name,
-- preserving the hierarchy relationship required by window-measure semantics.
SELECT
  month,
  channel,
  MEASURE(current_revenue) AS current_revenue,
  MEASURE(prior_year_revenue) AS prior_year_revenue,
  MEASURE(yoy_growth_pct) AS yoy_growth_pct
FROM lakehouse_lab.semantic.sales_trends
GROUP BY ALL
ORDER BY month, channel;
