import pytest
@pytest.fixture(scope='session')
def spark():
    pyspark=pytest.importorskip('pyspark')
    from pyspark.sql import SparkSession
    s=SparkSession.builder.master('local[2]').appName('lakehouse-lab-tests').getOrCreate()
    yield s
    s.stop()
