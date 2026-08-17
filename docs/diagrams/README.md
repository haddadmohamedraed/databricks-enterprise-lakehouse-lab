# Architecture diagrams

The `.mmd` files are Mermaid sources for Markdown renderers. The `.dot` files are Graphviz sources, and `rendered/` contains pre-rendered SVG/PNG versions so the diagrams remain visible even outside GitHub Mermaid rendering.

- `platform` — complete project/control/data/analytics planes.
- `medallion` — responsibility boundaries from source to business semantics.
- `dimensional-model` — Gold fact/dimension relationships.
- `cicd` — PR to Databricks deployment flow.
- `observability` — evidence sources during troubleshooting.
