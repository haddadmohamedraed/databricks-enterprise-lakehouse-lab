# 12 — Genie

Configure Genie against the governed metric view, not a random pile of Bronze tables.

## Trusted assets

- `lakehouse_lab.semantic.sales_metrics`
- optionally the Gold dimensions for explanatory detail

## Agent instructions

Use `genie/instructions.md`. Add verified sample questions/answers after validating SQL.

## Questions to test

- What was revenue by country last month?
- Which product category has the highest average order value?
- Compare web and mobile revenue by month.
- Which customer segment drove the most revenue?
- Show order count and revenue for France, split by channel.

Inspect the SQL Genie generates. Semantic quality is part of data engineering quality.
