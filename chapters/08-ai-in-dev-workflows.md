# 8. AI in the developer workflow

AI coding tools change where the bottlenecks are. Writing code gets faster; **review, testing, and integration** become the constraint.

## Where AI helps platform teams

- **Code generation and assistance** inside the IDE and review tools.
- **Migrations:** generate codemods or apply them per owner, with tests as the safety net.
- **Failure triage:** summarize CI failures, cluster similar failures, suggest likely culprit changes.
- **Review assistance:** pre-review for style, bugs and missing tests so humans focus on design.
- **Agents that open PRs** for well-scoped tasks (dependency bumps, flaky test fixes, small bugs).

## What the platform must provide

| Need | Why |
|---|---|
| Fast, trustworthy tests | AI output must be verified automatically; tests are the feedback loop |
| Sandboxes with least privilege | Agents run code; isolate it and withhold credentials |
| A model gateway | Routing, quotas, logging, cost attribution (see the AI System Design Primer) |
| Cost visibility | Token spend per team and per workflow; budgets on agent runs |
| Provenance | Mark AI-authored changes and keep traces for reviewers |
| Policy | What code and data may be sent to which models |

## Risks

- **Review overload:** more, larger PRs from tools can swamp reviewers. Set size limits and require tests.
- **Plausible but wrong code:** rely on tests, types and linters, not trust.
- **Security:** prompt injection through issues, docs and dependencies; secret leakage into prompts.
- **Skill atrophy and over-reliance:** keep humans accountable for what ships.
- **Misleading metrics:** lines or PR counts inflate; track outcomes (merge rate, defects, lead time).

## Measure the impact honestly

Compare matched cohorts or phased rollouts; track lead time, change failure rate, review latency and developer satisfaction, and **cost per merged change** including tokens. Report negative results too.

Prev: [Reliability and capacity](07-reliability-and-capacity.md) | Worked solutions: [Design CI for 5,000 engineers](../solutions/design-ci-for-5000-engineers.md), [Tame flaky tests](../solutions/tame-flaky-tests.md)
