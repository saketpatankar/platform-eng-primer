# 7. Reliability, on-call and capacity for platform teams

Internal platforms are production systems: when CI is down, the whole company stops shipping.

## SLOs for internal services

Pick a few user-visible indicators, set targets, and track an **error budget**.

| Service | SLI | Example SLO |
|---|---|---|
| CI | Pre-submit queue time p90 | under 5 min, 99% of days |
| Build cache | Availability of reads | 99.9% |
| Merge queue | Time from approve to merged p90 | under 30 min |

When the budget is spent, reliability work outranks features.

## Incident basics

Detect (alerts on symptoms, not causes), mitigate first (rollback, shed load, disable a feature), communicate (one channel, one commander, regular updates), then a **blameless postmortem** with owned, dated action items.

## On-call health

Sustainable rotations (enough people, follow-the-sun if possible), alerts that are actionable (page only when a human must act now), runbooks that are tested, and measuring pages per shift. A noisy pager is a reliability bug.

## Capacity planning

- Forecast demand from the engineer count, commit rate and test growth.
- Model utilization vs queue time: queues grow sharply as utilization approaches 100%, so keep headroom (often 60-70% target for latency-sensitive pools).
- Separate pools by priority (pre-submit vs batch) so a nightly job cannot starve developers.
- Load-test before growth events (a big migration, a release freeze ending).

## Cost management

Tag every workload with team and purpose. Show each team its spend. Prefer fixes that cut waste (caching, selection, deleting dead tests) over buying more compute.

Prev: [Delivery metrics](06-delivery-metrics.md) | Next: [AI in the developer workflow](08-ai-in-dev-workflows.md)
