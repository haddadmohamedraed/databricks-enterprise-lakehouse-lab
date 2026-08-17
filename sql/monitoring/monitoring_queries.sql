-- 1) Delta transaction history
DESCRIBE HISTORY lakehouse_lab.gold.fact_sales;

-- 2) Query history. Access can be restricted in Free Edition / by privileges.
SELECT statement_id, start_time, total_duration_ms, execution_status, statement_text
FROM system.query.history
WHERE start_time >= current_timestamp() - INTERVAL 1 DAY
ORDER BY start_time DESC
LIMIT 100;

-- 3) Lakeflow Jobs system tables, if accessible.
SELECT * FROM system.lakeflow.job_run_timeline
WHERE period_start_time >= current_timestamp() - INTERVAL 7 DAYS
ORDER BY period_start_time DESC
LIMIT 100;

-- 4) Unity Catalog lineage, if system tables are enabled and visible.
SELECT event_time, source_table_full_name, target_table_full_name, entity_type
FROM system.access.table_lineage
WHERE event_time >= current_timestamp() - INTERVAL 7 DAYS
  AND (source_table_full_name LIKE '%lakehouse_lab%' OR target_table_full_name LIKE '%lakehouse_lab%')
ORDER BY event_time DESC;

-- 5) Pipeline event log. Replace the ID when querying an unpublished event log.
-- SELECT * FROM event_log('<pipeline-id>') ORDER BY timestamp DESC;

-- This bundle publishes the pipeline event log as lakehouse_lab.ops.pipeline_event_log when supported.
SELECT timestamp, event_type, level, message, details
FROM lakehouse_lab.ops.pipeline_event_log
ORDER BY timestamp DESC
LIMIT 200;
