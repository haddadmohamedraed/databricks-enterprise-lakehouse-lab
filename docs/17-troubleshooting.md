# 17 — Troubleshooting labs

Treat every incident as a hypothesis loop: **symptom → evidence → narrow scope → root cause → fix → regression test**.

## Lab 1 — Schema drift

1. Land a new order batch containing a new field such as `campaign_id`.
2. Run the Auto Loader pipeline.
3. Inspect inferred/evolved schema and `_rescued_data`.
4. Decide whether the field belongs in Bronze only or should be promoted to Silver.
5. Add a regression test before promotion.

## Lab 2 — Duplicate business keys

1. Insert a duplicate `order_id` with a different timestamp/value.
2. Compare Bronze count with Silver count.
3. Inspect `dropDuplicates(["order_id"])` and discuss why "first row wins" is not a production CDC strategy.
4. Replace it conceptually with a deterministic window/MERGE rule based on event sequence or update timestamp.

## Lab 3 — Broken referential integrity

1. Add an order with a nonexistent `customer_id`.
2. Observe that an inner Gold join can silently lose the fact.
3. Add an anti-join quality check and quarantine route.
4. Discuss whether the correct business behavior is reject, unknown-dimension key, or late-arriving-dimension handling.

## Lab 4 — Bad revenue

1. Inject `discount_amount > gross_amount`.
2. Observe the semantic validation fail on negative revenue.
3. Decide whether Silver should quarantine the row earlier.
4. Add a data contract test.

## Lab 5 — Slow query / skew

Use a large synthetic copy of one customer or channel so most rows share one join/group key. Run an aggregate/join and inspect the query profile / Spark UI. Look for a dominant partition and high shuffle. Discuss AQE, skew join handling, broadcast feasibility, pre-aggregation and salting only when justified.

## Lab 6 — Streaming restart

1. Run the file-stream pipeline.
2. Land another source batch.
3. Stop/restart the pipeline and verify already-processed files are not treated as a fresh full reload.
4. Inspect the event log/progress.
5. Explain why deleting checkpoint/state casually changes recovery semantics.

## Lab 7 — Delta rollback investigation

1. Run `DESCRIBE HISTORY` on a Gold table.
2. Query an older version with time travel.
3. Compare metrics between versions.
4. Explain when `RESTORE` is appropriate versus replaying the transformation from trusted upstream data.

## Interview drill

For each lab, explain: **what users saw, what signal you checked first, which Spark/Delta/Databricks mechanism was involved, what you changed, and how you prevented recurrence.**
