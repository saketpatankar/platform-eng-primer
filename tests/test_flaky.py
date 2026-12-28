import csv
import io
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import flaky  # noqa: E402


def rows(spec):
    """spec: {test: {commit: 'pf'}} where p=pass f=fail, one char per run."""
    for test, commits in spec.items():
        for commit, runs in commits.items():
            for ch in runs:
                yield test, commit, ch == "p"


class FlakyTests(unittest.TestCase):
    def test_mixed_outcomes_on_same_commit_is_flaky(self):
        spec = {"t": {"c1": "pf", "c2": "pp", "c3": "fp", "c4": "pp"}}
        r = flaky.analyze(rows(spec))[0]
        self.assertEqual((r["flaky_commits"], r["commits_rerun"]), (2, 4))
        self.assertAlmostEqual(r["flake_rate"], 0.5)

    def test_always_failing_is_broken_not_flaky(self):
        spec = {"t": {"c1": "ff", "c2": "ff", "c3": "ff"}}
        r = flaky.analyze(rows(spec))[0]
        self.assertEqual(r["flaky_commits"], 0)
        self.assertEqual(r["always_failing_commits"], 3)

    def test_single_runs_are_ignored(self):
        spec = {"t": {"c1": "p", "c2": "f", "c3": "p", "c4": "f"}}
        self.assertEqual(flaky.analyze(rows(spec)), [])

    def test_min_commits_threshold(self):
        spec = {"t": {"c1": "pf", "c2": "pf"}}
        self.assertEqual(flaky.analyze(rows(spec), min_commits=3), [])
        self.assertEqual(len(flaky.analyze(rows(spec), min_commits=2)), 1)

    def test_sorted_worst_first(self):
        spec = {"mild": {"a": "pf", "b": "pp", "c": "pp", "d": "pp"},
                "bad": {"a": "pf", "b": "pf", "c": "pf", "d": "pp"}}
        self.assertEqual([r["test"] for r in flaky.analyze(rows(spec))], ["bad", "mild"])

    def test_read_csv_validates(self):
        good = io.StringIO("test,commit,result\nt,c1,PASS\nt,c1,Fail\n")
        self.assertEqual(list(flaky.read_csv(good)), [("t", "c1", True), ("t", "c1", False)])
        with self.assertRaises(ValueError):
            list(flaky.read_csv(io.StringIO("a,b\n1,2\n")))
        with self.assertRaises(ValueError):
            list(flaky.read_csv(io.StringIO("test,commit,result\nt,c1,maybe\n")))

    def test_example_file(self):
        with (ROOT / "tools" / "example_history.csv").open(encoding="utf-8") as fh:
            res = flaky.analyze(flaky.read_csv(fh))
        self.assertEqual(res[0]["test"], "test_checkout_timeout")
        self.assertGreater(res[0]["flake_rate"], 0.3)


class RepoContentTests(unittest.TestCase):
    def test_anki_csv_wellformed(self):
        with (ROOT / "resources" / "anki_platform_engineering.csv").open(encoding="utf-8") as fh:
            rows_ = list(csv.reader(fh))
        self.assertGreaterEqual(len(rows_), 25)
        self.assertTrue(all(len(r) == 2 and r[0].strip() and r[1].strip() for r in rows_))
        self.assertEqual(len({r[0] for r in rows_}), len(rows_))

    def test_links_resolve(self):
        for md in [ROOT / "README.md", *ROOT.glob("chapters/*.md"), *ROOT.glob("solutions/*.md")]:
            for target in re.findall(r"\]\(((?!http|#)[^)]+)\)", md.read_text(encoding="utf-8")):
                self.assertTrue((md.parent / target.split("#")[0]).resolve().exists(), f"{md.name} -> {target}")


if __name__ == "__main__":
    unittest.main()
