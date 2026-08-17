-- Standalone version of the semantic definition used by the job.
CREATE OR REPLACE VIEW lakehouse_lab.semantic.sales_metrics WITH METRICS LANGUAGE YAML AS
$$
version: 1.1
comment: "Governed sales KPIs"
source: lakehouse_lab.gold.fact_sales
joins:
  - name: customer
    source: lakehouse_lab.gold.dim_customer
    'on': source.customer_key = customer.customer_key
    rely:
      at_most_one_match: true
  - name: product
    source: lakehouse_lab.gold.dim_product
    'on': source.product_key = product.product_key
    rely:
      at_most_one_match: true
  - name: date_dim
    source: lakehouse_lab.gold.dim_date
    'on': source.date_key = date_dim.date_key
    rely:
      at_most_one_match: true
fields:
  - name: Country
    expr: customer.country
  - name: Channel
    expr: source.channel
  - name: Product Category
    expr: product.category
  - name: Order Date
    expr: date_dim.date
measures:
  - name: Revenue
    expr: SUM(source.net_amount) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
  - name: Order Count
    expr: COUNT(DISTINCT source.order_id) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
  - name: Average Order Value
    expr: (SUM(source.net_amount) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))) / NULLIF((COUNT(DISTINCT source.order_id) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))), 0)
$$;
