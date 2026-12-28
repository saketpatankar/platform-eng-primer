# 1. CI/CD at scale

A CI system's job: give every engineer fast, trustworthy feedback on every change, and ship safely. At scale the enemy is **queue time and flakiness**, not compute.

## Pipeline stages

```
commit -> pre-submit (fast checks: lint, build, affected unit tests)
       -> merge queue (serialize, rebase, re-verify)
       -> post-submit (broad tests, integration, security scans)
       -> artifact build + sign -> staged rollout -> verify -> promote / roll back
```

## Design principles

1. **Fast path first.** Pre-submit should answer "did I break something obvious?" in minutes. Push slow checks to post-submit with automatic bisect and revert.
2. **Test only what changed.** Use the dependency graph to select affected targets (see [build systems](02-build-systems-and-caching.md)).
3. **Hermetic, reproducible builds.** Same inputs give same outputs; otherwise caching and bisecting break.
4. **Merge queue.** Without one, two green PRs can break main together. The queue tests the PR on top of the latest main (and ahead-of-queue changes).
5. **Progressive delivery.** Canary, percentage rollout, automated health checks, one-click rollback. Deploy is not release: use feature flags to decouple them.

## Capacity and cost

Queue time = demand vs capacity. Use Little's law: jobs in flight = arrival rate x job duration. Autoscale workers on queue depth; use spot/preemptible capacity for retry-safe jobs; right-size by job class; cache aggressively. Track **cost per merged change**.

## Failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| "CI is slow" | Queue, not tests | Measure queue vs run time separately |
| Red main | No merge queue, or flaky tests | Merge queue; [quarantine flakes](03-testing-and-flakiness.md) |
| Cannot reproduce failure locally | Non-hermetic env | Containerize/pin toolchains; same image locally and in CI |
| Rollouts feel scary | No fast rollback | Automate rollback; practice it |

## Metrics

Pre-submit p50/p90 duration, queue time, main-branch green rate, flake rate, change failure rate, time to rollback. See [delivery metrics](06-delivery-metrics.md).

Next: [Build systems and caching](02-build-systems-and-caching.md)
