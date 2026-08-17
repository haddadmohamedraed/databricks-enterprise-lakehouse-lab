# Genie Agent source-control workflow

The UI product is now presented as a **Genie Agent** in current Databricks terminology, while the Bundle resource key remains `genie_spaces` for compatibility with the resource API/schema.

## Build it

1. Create a Genie Agent in the Databricks UI.
2. Add `lakehouse_lab.semantic.sales_metrics` as the primary governed asset.
3. Paste/adapt `genie/instructions.md`.
4. Run every acceptance question in `genie/test_questions.md`.
5. Inspect the generated SQL. Correct semantics before saving trusted/verified examples.

## Put it under source control

```bash
databricks bundle generate genie-space --existing-id <GENIE_AGENT_ID>
```

This generates Bundle YAML and a serialized `*.geniespace.json` asset. Commit those generated files rather than inventing the JSON schema by hand. Current Bundle configuration still uses the `genie_spaces` resource key.

The optional resource pattern in `resources/90_analytics_optional.yml.example` shows where the generated asset belongs.
