# 04 — Medallion Architecture

The medallion pattern is not three folders for aesthetic reasons. Each layer has a contract.

| Layer | Contract | Typical operations |
|---|---|---|
| Bronze | faithful, append-oriented capture | metadata, schema rescue, no business reinterpretation |
| Silver | typed and conformed technical truth | dedupe, null handling, standardization, joins, quarantine |
| Gold | consumption-oriented model | fact/dim, aggregates, semantic-friendly columns |

Run the bundle job, then compare row counts and schemas across layers. Intentionally duplicate an order file and decide whether dedupe belongs in Bronze or Silver and why.
