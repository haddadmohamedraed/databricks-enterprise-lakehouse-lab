from lakehouse_lab.jobs._common import parser, spark_session
from lakehouse_lab.config import LabConfig
from pyspark.sql import functions as F

def main(**kwargs):
    if kwargs:
        catalog=kwargs['catalog']; raw_volume=kwargs.get('raw_volume','raw_landing')
    else:
        a=parser().parse_args(); catalog=a.catalog; raw_volume=a.raw_volume
    spark=spark_session(); c=LabConfig(catalog,raw_volume); base=c.volume_root
    sources={
        'customers_raw': f'{base}/customers',
        'orders_raw': f'{base}/orders',
        'products_raw': f'{base}/products',
        'events_raw': f'{base}/events',
    }
    for table,path in sources.items():
        df=(spark.read.option("recursiveFileLookup","true").json(path)
            .withColumn('_ingested_at',F.current_timestamp())
            .withColumn('_source_file',F.col("_metadata.file_path")))
        (df.write.format('delta').mode('overwrite').option('overwriteSchema','true').saveAsTable(c.table('bronze',table)))
        print(table, df.count())

if __name__=='__main__': main()
