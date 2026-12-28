# Platform Engineering Primer

**How large engineering organizations build CI/CD, build systems, developer environments and productivity tooling, and how to ace the interview questions about it. Free and open source.**

Platform and developer-infrastructure roles are among the least documented in tech. This primer collects the ideas, trade-offs, numbers and worked answers in one place. It is vendor-neutral and based on widely known public practice.

## Contents

| # | Chapter | Covers |
|---|---|---|
| 1 | [CI/CD at scale](chapters/01-ci-cd-at-scale.md) | Pipelines, merge queues, progressive delivery, capacity |
| 2 | [Build systems and caching](chapters/02-build-systems-and-caching.md) | Hermeticity, remote cache/execution, monorepo trade-offs |
| 3 | [Testing and flaky tests](chapters/03-testing-and-flakiness.md) | Suite shape, detection, quarantine, root causes |
| 4 | [Large codebases](chapters/04-monorepo-and-code-health.md) | Ownership, migrations, dependencies, review |
| 5 | [Developer environments](chapters/05-dev-environments.md) | Local vs cloud, prebuilds, golden paths |
| 6 | [Measuring productivity](chapters/06-delivery-metrics.md) | DORA, SPACE, quantifying friction in dollars |
| 7 | [Reliability and capacity](chapters/07-reliability-and-capacity.md) | SLOs, on-call, capacity planning, cost |
| 8 | [AI in the developer workflow](chapters/08-ai-in-dev-workflows.md) | Where AI helps, what the platform must provide, risks |

**Worked solutions:** [Design CI for 5,000 engineers](solutions/design-ci-for-5000-engineers.md), [Tame flaky tests](solutions/tame-flaky-tests.md).

**Flashcards:** import [`resources/anki_platform_engineering.csv`](resources/anki_platform_engineering.csv) into Anki.

## Tool: flaky test detector

Standard library only. Input is a CSV of `test,commit,result`.

```
$ python tools/flaky.py tools/example_history.csv
test                                        rate  flaky/rerun  action
test_checkout_timeout                       75%     9/12      QUARANTINE  (+2 always-fail)
test_cache_expiry                           25%     3/12      QUARANTINE
test_search_ranking                          8%     1/12      QUARANTINE
test_login_flow                              0%     0/12      watch
test_parse_config                            0%     0/12      watch
```

`example_history.csv` is synthetic. A test is flaky on a commit when it both passed and failed on that same commit; a test that always fails is reported as broken, not flaky.

## How to use this for interviews

1. Read chapters 1-3 and one worked solution.
2. Practice the four-step shape: clarify, estimate, design, trade-offs.
3. Always attach **numbers and metrics** to your answer (queue time, flake rate, cost per change).
4. Drill the flashcards daily.

## Contributing

Corrections, new worked solutions, diagrams and flashcards are welcome. Keep content vendor-neutral and free of proprietary or confidential details. Run `python -m unittest discover -s tests` before a PR.

## License

MIT
