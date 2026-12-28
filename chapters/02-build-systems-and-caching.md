# 2. Build systems and caching

At scale, a build system is a **graph engine**: targets, dependencies, and cached results.

## Core ideas

- **Dependency graph.** Each target declares its inputs. This enables incremental builds and "affected targets" test selection.
- **Hermeticity.** Declared inputs fully determine outputs (no hidden network, clock, or machine state). It is the precondition for correct caching.
- **Content-addressed cache.** Key = hash(inputs + command + toolchain). Same key, reuse the output. Share it across developers and CI.
- **Remote execution.** Run actions on a farm in parallel; the laptop becomes a client. Gains grow with graph width.

## Affected-target selection

Given a diff, find changed files, map to owning targets, walk reverse dependencies, and test exactly those. Risks: missing edges (undeclared dependencies) cause missed tests. Mitigation: periodically run everything on a schedule and alert on failures the selection would have missed.

## Monorepo vs polyrepo

| | Monorepo | Polyrepo |
|---|---|---|
| Atomic cross-project change | Yes | Hard (coordinated PRs) |
| Dependency versions | One, at head | Many, drift |
| Tooling investment | High (build, VCS, code search) | Lower per repo, duplicated |
| Blast radius of a bad commit | Larger | Smaller |
| Ownership clarity | Needs enforced owners files | Natural |

Neither is "right". A monorepo needs a serious build/test selection system; polyrepos need strong dependency management and automation for cross-repo changes.

## Cache pitfalls

- **Non-determinism** (timestamps, absolute paths, random ordering) fragments the cache. Normalize.
- **Cache poisoning:** treat writes from untrusted builds as untrusted. Only CI on trusted branches writes; others read.
- **Huge artifacts:** evict by cost-to-rebuild, not just recency.
- **Measure:** hit rate, bytes transferred, time saved. A cache nobody measures silently rots.

## Developer experience link

Slow local builds are the largest daily tax. Provide: shared cache by default, prebuilt dev environments ([ch. 5](05-dev-environments.md)), and a single command to build/test what changed.

Prev: [CI/CD](01-ci-cd-at-scale.md) | Next: [Testing and flakiness](03-testing-and-flakiness.md)
