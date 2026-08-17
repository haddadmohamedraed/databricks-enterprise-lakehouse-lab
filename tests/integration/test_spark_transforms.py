"""Run on Databricks or locally with the optional PySpark dependency."""
from lakehouse_lab.spark_transforms import clean_orders

def test_clean_orders(spark):
    rows=[(1,10,'2026-01-01T10:00:00',100.0,5.0),(1,10,'2026-01-01T10:00:00',100.0,5.0),(None,10,'2026-01-01T10:00:00',1.0,0.0)]
    df=spark.createDataFrame(rows,['order_id','customer_id','order_ts','gross_amount','discount_amount'])
    out=clean_orders(df)
    assert out.count()==1
    assert str(out.first()['net_amount'])=='95.00'
