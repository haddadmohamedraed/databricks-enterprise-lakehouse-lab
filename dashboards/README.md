# Dashboard source-control workflow

1. Run the project and create the dashboard from the Metric View in the Databricks UI.
2. Validate the datasets and visuals.
3. Use `databricks bundle generate` against the existing dashboard.
4. Commit the generated `.lvdash.json` and generated resource config.
5. Enable the dashboard block in `resources/90_analytics_optional.yml.example`.

This repo intentionally does not fabricate an opaque dashboard JSON schema.
