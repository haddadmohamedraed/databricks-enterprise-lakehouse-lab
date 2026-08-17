# 09 — Dimensional Modeling

Gold uses a star-like model:

```mermaid
erDiagram
  FACT_SALES }o--|| DIM_CUSTOMER : customer_key
  FACT_SALES }o--|| DIM_PRODUCT : product_key
  FACT_SALES }o--|| DIM_DATE : date_key
  DIM_CUSTOMER { bigint customer_key int customer_id string country string segment }
  DIM_PRODUCT { bigint product_key int product_id string category decimal unit_price }
  DIM_DATE { int date_key date date int year int month }
  FACT_SALES { int order_id bigint customer_key bigint product_key int date_key decimal net_amount string channel }
```

The lab uses deterministic hash surrogate keys for compactness. Production warehouses may use generated keys and SCD2 rules.

Interview drill: state the grain before discussing columns. Then explain additive, semi-additive and non-additive measures.
