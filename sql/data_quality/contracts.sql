-- Every query should return zero bad rows / a TRUE condition.
SELECT COUNT(*) AS duplicate_order_ids
FROM (
  SELECT order_id FROM lakehouse_lab.gold.fact_sales GROUP BY order_id HAVING COUNT(*) > 1
);

SELECT COUNT(*) AS negative_revenue_rows
FROM lakehouse_lab.gold.fact_sales
WHERE net_amount < 0;

SELECT COUNT(*) AS orphan_customer_keys
FROM lakehouse_lab.gold.fact_sales f
LEFT ANTI JOIN lakehouse_lab.gold.dim_customer d USING(customer_key);

SELECT COUNT(*) AS orphan_product_keys
FROM lakehouse_lab.gold.fact_sales f
LEFT ANTI JOIN lakehouse_lab.gold.dim_product d USING(product_key);
