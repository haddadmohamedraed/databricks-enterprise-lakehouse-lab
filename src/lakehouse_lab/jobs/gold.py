from lakehouse_lab.jobs._common import parser, spark_session
from lakehouse_lab.config import LabConfig
from pyspark.sql import functions as F

def main(**kwargs):
    catalog=kwargs.get('catalog') if kwargs else parser().parse_args().catalog
    spark=spark_session(); c=LabConfig(catalog)
    customers=spark.table(c.table('silver','customers'))
    products=spark.table(c.table('silver','products'))
    orders=spark.table(c.table('silver','orders'))

    dim_customer=(customers
        .withColumn('customer_key',F.xxhash64('customer_id'))
        .select('customer_key','customer_id','email','country','segment'))
    dim_product=(products
        .withColumn('product_key',F.xxhash64('product_id'))
        .select('product_key','product_id','product_name','category','unit_price'))
    dim_date=(orders.select(F.to_date('order_ts').alias('date')).distinct()
        .withColumn('date_key',F.date_format('date','yyyyMMdd').cast('int'))
        .withColumn('year',F.year('date')).withColumn('quarter',F.quarter('date'))
        .withColumn('month',F.month('date')).withColumn('month_name',F.date_format('date','MMM')))

    fact=(orders.alias('o')
        .join(dim_customer.alias('c'),'customer_id')
        .join(dim_product.alias('p'),'product_id')
        .withColumn('date',F.to_date('order_ts'))
        .join(dim_date.alias('d'),'date')
        .select('order_id','customer_key','product_key','date_key','order_ts','status','channel','quantity','gross_amount','discount_amount','net_amount'))

    for name,df in [('dim_customer',dim_customer),('dim_product',dim_product),('dim_date',dim_date),('fact_sales',fact)]:
        df.write.format('delta').mode('overwrite').option('overwriteSchema','true').saveAsTable(c.table('gold',name))

if __name__=='__main__': main()
