-- Databricks/Spark performance inspection snippets.

-- Keep the data volume in mind before drawing conclusions from timings.
EXPLAIN FORMATTED
SELECT channel, SUM(net_amount) AS net_amount
FROM lakehouse_lab.gold.fact_sales
GROUP BY channel;

-- Table metadata/file-level summary (fields vary with runtime/table features).
DESCRIBE DETAIL lakehouse_lab.gold.fact_sales;

-- Delta operations and operation metrics.
DESCRIBE HISTORY lakehouse_lab.gold.fact_sales;

-- Recent SQL/query execution history if visible to your user.
SELECT statement_id, start_time, total_duration_ms, execution_status, statement_text
FROM system.query.history
WHERE start_time >= current_timestamp() - INTERVAL 1 DAY
ORDER BY total_duration_ms DESC
LIMIT 50;
