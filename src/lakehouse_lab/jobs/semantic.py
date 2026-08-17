from lakehouse_lab.jobs._common import parser, spark_session

def main(**kwargs):
    catalog=kwargs.get('catalog') if kwargs else parser().parse_args().catalog
    spark=spark_session()
    metric_sql=f"""CREATE OR REPLACE VIEW {catalog}.semantic.sales_metrics WITH METRICS LANGUAGE YAML AS
$$
version: 1.1
comment: "Governed sales KPIs for executive and channel analytics"
source: {catalog}.gold.fact_sales
joins:
  - name: customer
    source: {catalog}.gold.dim_customer
    'on': source.customer_key = customer.customer_key
    rely:
      at_most_one_match: true
  - name: product
    source: {catalog}.gold.dim_product
    'on': source.product_key = product.product_key
    rely:
      at_most_one_match: true
  - name: date_dim
    source: {catalog}.gold.dim_date
    'on': source.date_key = date_dim.date_key
    rely:
      at_most_one_match: true
fields:
  - name: Order Date
    expr: date_dim.date
    comment: "Calendar date of the order"
  - name: Country
    expr: customer.country
    comment: "Customer country code"
  - name: Customer Segment
    expr: customer.segment
  - name: Product Category
    expr: product.category
  - name: Channel
    expr: source.channel
  - name: Status
    expr: source.status
measures:
  - name: Revenue
    expr: SUM(source.net_amount) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
    comment: "Recognized lab revenue: net sales for paid or shipped orders"
  - name: Gross Revenue
    expr: SUM(source.gross_amount) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
  - name: Discount Amount
    expr: SUM(source.discount_amount) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
  - name: Order Count
    expr: COUNT(DISTINCT source.order_id) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
  - name: Units Sold
    expr: SUM(source.quantity) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))
  - name: Average Order Value
    expr: (SUM(source.net_amount) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))) / NULLIF((COUNT(DISTINCT source.order_id) FILTER (WHERE source.status IN ('PAID', 'SHIPPED'))), 0)
$$"""
    spark.sql(metric_sql)
    checks={
      'fact_sales_non_empty': spark.table(f'{catalog}.gold.fact_sales').limit(1).count()==1,
      'order_id_unique': spark.sql(f'SELECT COUNT(*)=COUNT(DISTINCT order_id) ok FROM {catalog}.gold.fact_sales').first()['ok'],
      'revenue_non_negative': spark.sql(f'SELECT MIN(net_amount)>=0 ok FROM {catalog}.gold.fact_sales').first()['ok'],
    }
    print(checks)
    failed=[k for k,v in checks.items() if not v]
    if failed: raise RuntimeError(f'Data contract failed: {failed}')

if __name__=='__main__': main()
