# Validation status

This artifact has two validation levels. The repository does not claim that workspace-dependent resources have run when no workspace credentials were available during generation.

## Executed locally during generation

Final validation on 2026-08-17:

- Python source compilation (`python -m compileall`) — **passed**.
- Pure-Python unit tests (`pytest -q`) — **3 passed**.
- Repository static manifest validation (`python scripts/validate_repo.py`) — **passed**.
- Active YAML parsing, including GitHub Actions — **passed**.
- Internal Markdown file-link validation — **passed**.
- Python wheel build without downloading dependencies — **passed**.
- Wheel entry-point inspection — **passed** for `bootstrap`, `bronze`, `silver`, `gold`, and `semantic`.
- SVG/XML validation for diagrams and UI reference cards — **passed**.
- Bundle command scan for conflicting `--profile` + `--target` usage — **passed**.

## Requires your Databricks Free Edition workspace

- `databricks bundle validate`, because full bundle validation resolves workspace identity and resource capabilities.
- Bundle deployment.
- Serverless Python-wheel job execution.
- Lakeflow pipeline execution and Auto Loader behavior.
- Unity Catalog permissions and system-table visibility.
- Metric View creation/runtime compatibility in your specific workspace.
- AI/BI Dashboard authoring/export.
- Genie Agent setup/export.
- SQL Alert availability and warehouse-specific configuration.

The UI-specific assets are intentionally guides rather than fabricated screenshots. After your first successful run, capture evidence from your own workspace and add it under `docs/ui/screenshots/`.
