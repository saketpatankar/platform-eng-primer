# Worked solution: tame flaky tests across the company

**Prompt:** "Engineers say CI is red for no reason. Main is broken about a third of the working day. What do you do?"

## 1. Diagnose before prescribing

Gather a few weeks of CI history: test, commit, result, and any retries. Confirm it is flakiness (same commit, mixed results) and not genuinely broken tests, infra failures, or a missing merge queue.

Try it: `python tools/flaky.py tools/example_history.csv` (synthetic data) ranks tests by flake rate and separates "flaky" from "always failing".

Key insight to state: flakiness compounds. With 1,000 tests at a 0.1% flake rate each, about 63% of full runs go red by chance.

## 2. Quantify the cost

`engineers blocked x minutes lost x frequency x loaded cost`. Example: 500 engineers each lose 20 minutes a week to re-runs and investigation is about 10,000 minutes a week, roughly 167 engineer-hours. That justifies a small dedicated team.

## 3. Plan

| Horizon | Action |
|---|---|
| **Week 1** | Merge queue and auto-retry-once (recorded) to stop the bleeding. Dashboard of top flaky tests. |
| **Weeks 2-4** | Quarantine tests above a threshold (non-blocking, with owner and deadline). Notify owners with the flake history and last failing logs. |
| **Months 1-3** | Fix root causes: timing, shared state, order dependence, external services. Randomize test order in CI to expose dependence. |
| **Ongoing** | Flake budget per team; new tests must pass N repeated runs before landing; track flake rate and quarantine age. |

## 4. Make it stick

- Owners: every test maps to a team. Unowned flaky tests get deleted after a notice period.
- Incentives: show each team its flake rate and trend in the same dashboard as velocity metrics.
- Culture: red means stop. Auto-retry must not hide the problem, so retries are counted and reported.

## 5. Risks and trade-offs

Quarantine can hide real bugs (mitigate: still run and alert on pass-rate shifts). Over-aggressive thresholds waste coverage; too lax keeps CI noisy. Retries add compute cost and can mask race conditions in production code.

## 6. Success criteria

Main-branch green rate above 99%, flake-caused red runs down sharply, quarantine size shrinking, and a survey question on CI trust trending up.

Back to [README](../README.md)
