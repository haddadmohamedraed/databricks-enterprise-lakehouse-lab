# Sales Genie instructions

- Treat **Revenue** as net sales after discounts, using the governed `Revenue` measure.
- Use `Order Count` for number of distinct orders.
- Prefer governed fields/measures from `sales_metrics` over reimplementing KPI SQL.
- When comparing periods, state the exact dates used.
- If a question is ambiguous about gross vs net revenue, default to net Revenue and say so.
- Never infer customer PII beyond the governed fields exposed to the user.
- If no data supports a claim, say that the data is insufficient rather than inventing an explanation.
