import argparse
from lakehouse_lab.config import LabConfig

def parser(*extra):
    p=argparse.ArgumentParser()
    p.add_argument('--catalog', required=True)
    p.add_argument('--raw_volume', default='raw_landing')
    p.add_argument('--schema_version', default='v1')
    for name in extra:
        p.add_argument(f'--{name}')
    return p

def spark_session():
    from pyspark.sql import SparkSession
    return SparkSession.getActiveSession() or SparkSession.builder.getOrCreate()
