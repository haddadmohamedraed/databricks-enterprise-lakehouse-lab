# 11 — AI/BI Dashboard

Build the first dashboard in the UI, then export/generate it into the bundle. This avoids hand-authoring unstable dashboard JSON.

## Dataset

Use the metric view `lakehouse_lab.semantic.sales_metrics`.

## Page 1 — Executive

- KPI: Revenue
- KPI: Order Count
- KPI: Average Order Value
- Line: Revenue by Order Date
- Bar: Revenue by Product Category
- Bar: Revenue by Country
- Filter: Country
- Filter: Channel

## Page 2 — Customer / Channel

- Revenue and orders by Customer Segment
- Revenue by Channel over time
- Discount amount by Product Category

## Put it under source control

After authoring:

```bash
databricks bundle generate dashboard --existing-id <id>
```

Use the generated `.lvdash.json` and resource YAML rather than guessing the schema. See `resources/90_analytics_optional.yml.example`.

The reference card `docs/ui/dashboard-editor.svg` shows the UI areas to capture in your own screenshots.
