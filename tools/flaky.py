"""Find flaky tests from CI history. Standard library only.

Input CSV columns: test,commit,result   (result: pass|fail, case-insensitive)

A test is *flaky on a commit* if it both passed and failed on that same commit
(same code, different outcome). Flake rate = flaky commits / commits observed
more than once. A test that always fails on a commit is broken, not flaky.
"""

import argparse
import csv
import sys
from collections import defaultdict


def analyze(rows, min_commits=3):
    """rows: iterable of (test, commit, passed_bool). Returns list of dict, worst first."""
    by_test = defaultdict(lambda: defaultdict(lambda: [0, 0]))  # test -> commit -> [pass, fail]
    for test, commit, passed in rows:
        by_test[test][commit][0 if passed else 1] += 1
    out = []
    for test, commits in by_test.items():
        multi = [c for c in commits.values() if sum(c) >= 2]
        if len(multi) < min_commits:
            continue
        flaky = sum(1 for p, f in multi if p and f)
        always_fail = sum(1 for p, f in multi if f and not p)
        out.append({
            "test": test,
            "commits_rerun": len(multi),
            "flaky_commits": flaky,
            "flake_rate": flaky / len(multi),
            "always_failing_commits": always_fail,
        })
    return sorted(out, key=lambda r: (-r["flake_rate"], -r["flaky_commits"], r["test"]))


def read_csv(fh):
    reader = csv.DictReader(fh)
    need = {"test", "commit", "result"}
    if not need <= set(reader.fieldnames or []):
        raise ValueError(f"CSV needs columns {sorted(need)}, got {reader.fieldnames}")
    for n, row in enumerate(reader, 2):
        res = row["result"].strip().lower()
        if res not in ("pass", "fail"):
            raise ValueError(f"line {n}: result must be pass or fail, got {row['result']!r}")
        yield row["test"], row["commit"], res == "pass"


def main(argv=None):
    p = argparse.ArgumentParser(prog="flaky", description=__doc__.split("\n")[0])
    p.add_argument("csv", help="history CSV, or - for stdin")
    p.add_argument("--min-commits", type=int, default=3, help="min re-run commits to judge a test (default 3)")
    p.add_argument("--quarantine-above", type=float, default=0.05,
                   help="flag tests above this flake rate (default 0.05)")
    a = p.parse_args(argv)
    fh = sys.stdin if a.csv == "-" else open(a.csv, newline="", encoding="utf-8")
    try:
        results = analyze(read_csv(fh), a.min_commits)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    finally:
        if fh is not sys.stdin:
            fh.close()
    print(f"{'test':<40} {'rate':>7} {'flaky/rerun':>12}  action")
    for r in results:
        action = "QUARANTINE" if r["flake_rate"] > a.quarantine_above else "watch"
        note = f"  (+{r['always_failing_commits']} always-fail)" if r["always_failing_commits"] else ""
        print(f"{r['test']:<40} {r['flake_rate']:>6.0%} {r['flaky_commits']:>5}/{r['commits_rerun']:<6}  {action}{note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
