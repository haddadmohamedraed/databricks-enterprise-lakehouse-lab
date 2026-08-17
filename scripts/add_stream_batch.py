"""Append another JSON source micro-batch to the orders landing directory from Databricks."""
from lakehouse_lab.data_generator import generate_orders


def land(spark, catalog="lakehouse_lab", volume="raw_landing", batch_id=2, n=100):
    rows = generate_orders(n=n, seed=43 + batch_id)
    path = f"/Volumes/{catalog}/bronze/{volume}/orders"
    spark.createDataFrame(rows).coalesce(1).write.mode("append").json(path)
    print(f"Landed batch {batch_id} ({len(rows)} generated rows) at {path}")
    return path
