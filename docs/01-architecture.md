# 01 — Architecture

## Business story

We model an omnichannel luxury/e-commerce business: customers place orders for products through web, mobile, or store channels. Clickstream-like events arrive independently. The business needs trusted revenue, order, customer and product metrics.

## Why each layer exists

```mermaid
flowchart TB
  A[Source files] -->|immutable capture| B[Bronze]
  B -->|clean + dedupe + type + quarantine| S[Silver]
  S -->|facts + dimensions| G[Gold]
  G -->|business definitions| M[Metric View]
  M --> D[AI/BI Dashboard]
  M --> X[Genie]
```

**Bronze** preserves source fidelity and ingestion metadata. **Silver** establishes technical truth. **Gold** models analytical grain and relationships. **Metric Views** establish business truth.

## Key grains

- `silver.orders`: one row per `order_id`.
- `gold.fact_sales`: one row per order in this simplified lab. In a real order-line model, the grain would normally be one row per order line.
- `dim_customer`: one row per current customer. Extend to SCD2 as an exercise.
- `dim_product`: one row per product.
- `dim_date`: one row per observed calendar date.

## Operational plane

Bundles deploy resources. Lakeflow Jobs orchestrate. UC governs. System tables/event logs observe. GitHub Actions enforces CI/CD.
