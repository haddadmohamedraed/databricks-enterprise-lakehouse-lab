from lakehouse_lab.jobs._common import parser, spark_session
from lakehouse_lab.config import LabConfig
from lakehouse_lab.spark_transforms import clean_customers, clean_orders
from pyspark.sql import functions as F

def main(**kwargs):
    catalog=kwargs.get('catalog') if kwargs else parser().parse_args().catalog
    spark=spark_session(); c=LabConfig(catalog)
    customers=clean_customers(spark.table(c.table('bronze','customers_raw')))
    orders=clean_orders(spark.table(c.table('bronze','orders_raw')))
    products=(spark.table(c.table('bronze','products_raw')).dropDuplicates(['product_id']))
    events=(spark.table(c.table('bronze','events_raw'))
            .filter(F.col('event_id').isNotNull())
            .withColumn('event_ts',F.to_timestamp('event_ts'))
            .dropDuplicates(['event_id']))
    for name,df in [('customers',customers),('orders',orders),('products',products),('events',events)]:
        df.write.format('delta').mode('overwrite').option('overwriteSchema','true').saveAsTable(c.table('silver',name))
    # quarantine invalid business rows instead of silently losing them
    invalid=(spark.table(c.table('bronze','orders_raw'))
             .filter(F.col('order_id').isNull() | (F.col('gross_amount') < 0)))
    invalid.write.format('delta').mode('overwrite').saveAsTable(c.table('ops','orders_quarantine'))

if __name__=='__main__': main()
