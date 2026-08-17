# 06 — Streaming and Auto Loader

The `quality_pipeline_lab` demonstrates Auto Loader through the `cloudFiles` Structured Streaming source in a Lakeflow pipeline. The main e2e job stays batch-friendly so the Free Edition lab is cheap and deterministic.

Deploy, then run:

```bash
export DATABRICKS_CONFIG_PROFILE=databricks-free
databricks bundle run quality_pipeline_lab -t dev --var catalog=lakehouse_lab
```

The pipeline uses a managed volume as a landing directory and applies expectations.

## What to learn

- checkpoint = progress/state, not business output;
- Auto Loader file discovery and schema tracking;
- schema evolution + rescued data;
- watermark vs lateness;
- dedupe state;
- triggered vs continuous processing;
- restart semantics.

Add another file with `scripts/add_stream_batch.py`, rerun the triggered pipeline, and inspect the event log.
