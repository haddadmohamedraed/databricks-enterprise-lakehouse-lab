SELECT
  d.year,
  d.month,
  c.country,
  f.channel,
  SUM(f.net_amount) AS revenue,
  COUNT(DISTINCT f.order_id) AS orders,
  SUM(f.net_amount) / COUNT(DISTINCT f.order_id) AS aov
FROM lakehouse_lab.gold.fact_sales f
JOIN lakehouse_lab.gold.dim_customer c USING (customer_key)
JOIN lakehouse_lab.gold.dim_date d USING (date_key)
GROUP BY ALL
ORDER BY year DESC, month DESC, revenue DESC;

-- Window analytics over a pre-aggregated result
WITH monthly AS (
  SELECT d.year, d.month, SUM(f.net_amount) revenue
  FROM lakehouse_lab.gold.fact_sales f
  JOIN lakehouse_lab.gold.dim_date d USING(date_key)
  GROUP BY d.year,d.month
)
SELECT *,
       LAG(revenue) OVER (ORDER BY year,month) previous_month_revenue,
       revenue - LAG(revenue) OVER (ORDER BY year,month) delta
FROM monthly;
