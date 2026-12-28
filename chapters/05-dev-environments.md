# 5. Developer environments

The goal: a new engineer commits a meaningful change on day one, and nobody debugs "works on my machine".

## Options

| Approach | Pros | Cons |
|---|---|---|
| Local with setup script | Fast, familiar | Drift, OS differences, long onboarding |
| Containerized local (dev containers) | Reproducible, same image as CI | Resource heavy on laptops; file-sync slowness |
| Cloud dev environments | Instant, powerful, consistent, data stays off laptops | Cost, latency, offline pain, needs platform investment |

## Principles

- **Same toolchain locally and in CI.** Pin versions; make the environment declarative.
- **Prebuild.** Create environment images and warm caches nightly so startup is seconds, not an hour.
- **One command** to build, test and run. Document it where engineers look first.
- **Secrets** via short-lived credentials from a broker, never in repos or images.
- **Measure onboarding:** time to first merged change; time from checkout to green local test run.

## Internal developer platform

Offer golden paths: templates for new services with CI, observability, alerts and deploys pre-wired. Make the paved road the easiest road, and keep an escape hatch. Treat the platform as a product: user research, docs, support, roadmap, and adoption metrics.

## Pitfalls

Mandating a platform nobody asked for; ignoring slow edges (VPN, auth prompts); no owner for the environment image; costs growing unobserved (idle cloud environments - auto-suspend them).

Prev: [Monorepo and code health](04-monorepo-and-code-health.md) | Next: [Delivery metrics](06-delivery-metrics.md)
