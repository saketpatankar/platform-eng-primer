# 3. Testing strategy and flaky tests

## The shape of a healthy suite

Many fast, isolated unit tests; fewer integration tests; a thin layer of end-to-end tests on critical journeys. Inverting this (mostly slow e2e) gives slow, flaky CI.

## Why flakiness is a platform problem

A flaky test is a test that passes and fails on the **same code**. At scale it compounds: if each of 1,000 tests had just a 0.1% flake rate and all run on every change, the chance a run is falsely red is about 63% (1 - 0.999^1000). Engineers learn to ignore red, then real failures slip through.

## Detect

- **Re-run on the same commit.** Mixed outcomes on identical code are the definitive signal. See [`tools/flaky.py`](../tools/flaky.py) for a working detector over CI history.
- Distinguish **flaky** (mixed) from **broken** (always fails).
- Track by test and by owner; flake rate per team goes on a dashboard.

## Respond

1. **Auto-retry once in CI** to unblock engineers, but record the retry; hiding retries hides the problem.
2. **Quarantine** tests above a threshold: still run, but non-blocking, with an owner and a deadline.
3. **Fix root causes.** The usual suspects:
   - timing (sleeps, races, timeouts) - wait on conditions, not time
   - shared state between tests - isolate and reset
   - order dependence - randomize order in CI to expose it
   - external services - fake them or use contract tests
   - time, randomness, locale - inject clocks and seeds
4. **Delete** tests that nobody owns and nobody can fix.

## Test selection and impact

Run only tests affected by the change on pre-submit; run everything post-submit. Keep a history of which tests catch real bugs; tests that never fail in years are candidates for demotion to a slower cadence.

## Metrics

Flake rate (per test, per team), quarantine size and age, retry rate, time-to-fix flakes, "red main" minutes.

Prev: [Build systems](02-build-systems-and-caching.md) | Next: [Monorepo and code health](04-monorepo-and-code-health.md)
