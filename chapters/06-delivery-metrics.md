# 6. Measuring developer productivity and delivery

Measure to find friction, not to rank people. Metrics used as targets get gamed (Goodhart's law).

## Delivery metrics (the DORA four)

| Metric | Question |
|---|---|
| Deployment frequency | How often do we ship? |
| Lead time for changes | Commit to production? |
| Change failure rate | What share of changes cause incidents or rollbacks? |
| Time to restore service | How fast do we recover? |

Speed and stability move together in strong teams; if you improve one by sacrificing the other, that is not progress.

## Developer-experience signals

Pair quantitative system data with surveys:

- **Build/test/CI wait time**, queue time, flake rate
- **Review latency** (time to first review, time to merge)
- **Time to first commit** for new hires
- **Interruptions and context switches**, on-call load
- **Satisfaction and perceived friction** by workflow (ask regularly, track trends)

The SPACE framing is useful: Satisfaction, Performance, Activity, Communication, Efficiency; use several dimensions, never one.

## Quantify the value

Convert friction into dollars to prioritize: `engineers x wait minutes per day x working days x loaded cost per minute`. Example: 2,000 engineers losing 10 minutes a day to CI waits is about 20,000 minutes a day, roughly 333 engineer-hours daily. A tool that removes half of it pays for a large team. Present assumptions openly and use ranges.

## Pitfalls

- Counting lines of code, commits or PRs as productivity.
- Averages that hide the tail: report p50 and p90.
- Measuring without acting. Publish, assign owners, review monthly.
- Ignoring survey fatigue: keep surveys short and act visibly on the results.

Prev: [Dev environments](05-dev-environments.md) | Next: [Reliability and capacity](07-reliability-and-capacity.md)
