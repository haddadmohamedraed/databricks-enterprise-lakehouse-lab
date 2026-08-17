# Enterprise Azure Extension — Reference Only

🟡 **Not required for Free Edition.** This folder maps the lab to a typical Azure enterprise architecture.

```mermaid
flowchart LR
  SRC[Sources] --> EH[Event Hubs / Kafka]
  SRC --> ADLS[ADLS Gen2]
  ADLS --> EL[UC External Location]
  MI[Managed Identity / Access Connector] --> SC[Storage Credential]
  SC --> EL
  EL --> DBX[Azure Databricks]
  EH --> DBX
  DBX --> UC[Unity Catalog]
  UC --> B[Bronze] --> S[Silver] --> G[Gold] --> MV[Metric Views]
```

Study: Access Connector / managed identity, storage credential, external location, ADLS containers, Key Vault/secretless auth, VNet injection/private endpoints, service-principal CI/CD, dev/test/prod workspaces and catalog binding.

Do not copy cloud IDs from tutorials into production. Treat Terraform/IaC and identity boundaries as organization-specific.
