# 4. Large codebases: ownership, migrations and code health

## Ownership

Every directory needs an owner (an `OWNERS`/`CODEOWNERS` file) and every change needs review from an owner. Without it: nobody fixes broken tests, nobody approves migrations, and incidents lose time finding who to page.

## Large-scale migrations

Changing an API used in thousands of places is its own discipline.

1. **Make the new way available** alongside the old.
2. **Automate the change** with codemods and AST-based tools; generate small, reviewable, independently revertible changes per owner.
3. **Track progress** on a dashboard (remaining call sites per team).
4. **Block regressions** with a lint rule that forbids new uses of the old API.
5. **Delete the old API** only after usage is zero, and verify with a build.

Anti-pattern: announce a deprecation and ask 200 teams to migrate by hand.

## Dependency management

Keep third-party dependencies in one place with a single version policy (monorepo) or automate updates (polyrepo). Scan for vulnerabilities and licenses in CI. Pin and verify checksums.

## Code health signals

Build time trend, test time trend, flake rate, dead code, dependency freshness, review latency, size of changes. Publish them; teams improve what they can see.

## Review at scale

Small changes review faster. Provide stacked or dependent changes, size nudges, and automated checks so humans review design, not formatting. Measure review latency; it is a major hidden source of delay.

Prev: [Testing](03-testing-and-flakiness.md) | Next: [Dev environments](05-dev-environments.md)
