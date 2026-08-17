# 16 — Monitoring, observability and alerting

Observability is deliberately split into four layers instead of one giant dashboard.

## A. Data / Delta observability

Run `DESCRIBE HISTORY <table>` and inspect operation, timestamp, user, operation metrics and table version. Use this to answer: *what changed the table?* and *which version should I compare or restore from?*

## B. Query observability

Run `sql/monitoring/monitoring_queries.sql` against `system.query.history` when visible in your workspace. Sort by duration and inspect slow/failing statements. In the UI, open the query profile and look for scan size, shuffle, skew, join strategy, spill and expensive operators.

## C. Workflow / pipeline observability

For Jobs, inspect the run DAG and `system.lakeflow.job_run_timeline` when accessible. For Lakeflow pipelines, inspect the published event log (`<catalog>.ops.pipeline_event_log`) or `event_log('<pipeline-id>')`. Pipeline events include progress, expectation metrics and errors.

## D. Alerting lab

Create one SQL Alert v2 in the UI against a guardrail query such as:

```sql
SELECT COUNT(*) AS bad_rows
FROM lakehouse_lab.gold.fact_sales
WHERE net_amount < 0;
```

Set the condition to fire when `bad_rows > 0`. Use your Free Edition SQL warehouse if the feature is enabled for your workspace. The bundle template in `resources/91_alert_optional.yml.example` documents how to promote the alert to source-controlled infrastructure after you have a workspace-specific warehouse ID and current exported resource shape.

## Operational questions to practice

- Did the job fail, or did a task merely retry?
- Did data arrive but fail a quality rule?
- Did a schema change land in `_rescued_data`?
- Did runtime grow because of input growth, a changed join, skew, shuffle or spill?
- Is the table wrong because of the current transformation or because an earlier Delta version was already wrong?
- Which downstream objects are affected? Use Unity Catalog lineage.

Then move directly to `17-troubleshooting.md` and intentionally create failures.
