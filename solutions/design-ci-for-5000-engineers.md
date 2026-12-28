# Worked solution: design CI for 5,000 engineers

**Prompt:** "Design the CI system for a company with 5,000 engineers working in one large codebase. Developers complain it is slow and unreliable."

## 1. Clarify

- What does "slow" mean: queue, build, or test time? Ask for data, and propose measuring them separately.
- Repo shape: monorepo? Languages? Build tool?
- Targets: pre-submit p90 under 15 minutes; main green over 99% of the time; cost per change tracked.
- Constraints: security (untrusted code from forks/contractors?), compliance, budget.

## 2. Estimate

| Item | Assumption | Result |
|---|---|---|
| Changes | 5,000 engineers x 1.5 changes/day | about 7,500 merged changes/day |
| CI runs | 3 pre-submit runs per change on average | about 22,500 runs/day |
| Run cost | 40 CPU-minutes average with test selection | about 900,000 CPU-minutes/day |
| Concurrency | Peak is about 3x average over a 10-hour workday | thousands of cores at peak (autoscale) |

Show the arithmetic; the interviewer cares more about the method than the exact figure.

## 3. Design

```
PR -> trigger -> affected-target analysis -> scheduler -> remote build/test workers (autoscaled)
                                              |               |-> shared content-addressed cache
                                              |               '-> flaky-test service (retry, quarantine)
                                  merge queue (rebase, re-verify, land)
                                              -> post-submit (full suite, security, integration)
                                              -> artifact registry -> staged rollout
         results API -> PR status, dashboards, bisect/auto-revert, cost attribution
```

## 4. Deep dives

**Speed.** Test selection via dependency graph; remote cache hit rate target above 90% for pre-submit; remote execution for parallelism; split slow suites and shard by historical duration; run the quickest, most-likely-to-fail tests first for early signal.

**Reliability.** Flake service re-runs failures on the same commit; mixed outcomes mark a test flaky and open a ticket with the owner; quarantine above a threshold ([`tools/flaky.py`](../tools/flaky.py) shows the detection logic). Hermetic builds in pinned images.

**Merge queue.** Batch compatible changes to test them together, and bisect a failing batch automatically. Trade-off: bigger batches cut cost but raise the cost of a failure.

**Capacity.** Priority pools (pre-submit above batch). Autoscale on queue depth; use spot capacity for retry-safe jobs; keep headroom so queue time stays low.

**Security.** Untrusted code runs in sandboxes without secrets; only trusted branches write to the cache (prevents cache poisoning); signed artifacts with provenance.

## 5. Failure modes

| Failure | Mitigation |
|---|---|
| Scheduler outage | Stateless replicas, durable queue, degrade to a slower fallback path |
| Cache outage | Builds still work (slower); alert on hit-rate drop |
| Flaky test storm | Auto-quarantine, circuit-break retries to cap load |
| Bad commit lands | Post-submit detection, auto-bisect, auto-revert |

## 6. Metrics and rollout

Track queue time, pre-submit p50/p90, cache hit rate, flake rate, main-green %, cost per change, developer satisfaction. Roll out team by team, compare against a control group, and publish results.

## 7. Trade-offs to state

Speed vs cost (more parallelism), strictness vs velocity (full pre-submit vs selective), central platform vs team autonomy.

Back to [README](../README.md)
