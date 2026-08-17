# 18 — Spark / Databricks performance diagnostics

The purpose of this chapter is not to memorize tuning flags. It is to learn to move from a slow symptom to evidence.

## First question: where is the time?

Use the Databricks query profile or Spark UI and classify the bottleneck:

1. scan/input volume;
2. shuffle/exchange;
3. skewed partition;
4. join strategy;
5. spill / memory pressure;
6. excessive task count / tiny files;
7. Python/UDF boundary;
8. upstream data model or query design.

## Explain before tuning

```python
query = (
    spark.table("lakehouse_lab.gold.fact_sales")
         .groupBy("channel")
         .sum("net_amount")
)
query.explain("formatted")
```

Read the physical plan. Find scans, filters, exchanges, joins and aggregates. Ask whether predicates and projections are pushed as early as possible.

## Join lab

```python
from pyspark.sql import functions as F

fact = spark.table("lakehouse_lab.gold.fact_sales")
product = spark.table("lakehouse_lab.gold.dim_product")

joined = fact.join(F.broadcast(product), "product_key")
joined.explain("formatted")
```

Do not broadcast because “broadcast is faster”. Broadcast only when the dimension is genuinely small enough and the query profile supports the decision.

## Skew lab

Create a synthetic copy where one `customer_key` owns most rows. Compare task durations during a group/join. The evidence of skew is a small number of tasks doing dramatically more work than peers.

Mitigation candidates depend on the plan: AQE/skew handling, pre-aggregation, filtering earlier, changing partitioning, broadcast, or controlled salting. Salting is a targeted last-mile technique, not a default architecture.

## Tiny-file / Delta lab

Use `DESCRIBE DETAIL` and table history, then compare scan behavior before and after `OPTIMIZE` where supported. ACID correctness does not automatically imply good file layout.

## Serverless nuance

Free Edition is serverless-only, so you are not learning by manually choosing executor VM sizes. Focus instead on logical/physical plans, data layout, join strategy, shuffles, skew, SQL/query profile evidence and workload design—the parts that transfer to production architectures.

## Incident answer template

For every performance issue, practice saying:

> “The symptom was X. I checked Y in the query profile/Spark UI. The evidence showed Z. I changed A because it reduced B. I verified with the same input and captured C as a regression/performance guardrail.”
