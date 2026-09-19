# 15 — CI/CD

`build.yml` is immediately useful: unit tests + static repo validation + wheel build.

`deploy.yml` is deliberately gated by `ENABLE_DATABRICKS_DEPLOY`. Free Edition learning is simplest with local OAuth U2M. Enterprise automation should use non-human workload identity / OAuth M2M according to your organization's policy.

Pipeline:

```text
PR -> unit tests -> static validation -> build artifact
main -> authenticate -> bundle validate -> bundle deploy -> integration/e2e
```

Never commit PATs, client secrets or cloud keys.
