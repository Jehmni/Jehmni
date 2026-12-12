import json
from pathlib import Path
import subprocess
import sys
import unittest

import answer_replay as ar

ROOT = Path(__file__).resolve().parent


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "sample.json").read_text(encoding="utf8"))

    def test_equal_aggregate(self):
        report = ar.compare(self.data)
        self.assertFalse(report["passed"])
        self.assertEqual(report["groups"]["lockers"]["fixes"], ["L1"])
        self.assertEqual(report["groups"]["counters"]["regressions"], ["C1"])
        summary = report["summary"]
        self.assertEqual(summary["baseline_correct"], summary["candidate_correct"])

    def test_policy_distinguishes_preexisting_errors(self):
        self.data["candidate"] = self.data["baseline"]
        self.assertTrue(ar.compare(self.data)["passed"])
        self.assertFalse(ar.compare(self.data, strict=True)["passed"])

    def test_alignment_is_order_independent(self):
        report = ar.compare(self.data)
        for rows in self.data.values():
            rows.reverse()
        self.assertEqual(report, ar.compare(self.data))

    def test_boolean_does_not_match_zero(self):
        self.data["candidate"][-1]["answer"] = False
        self.assertIn("C2", ar.compare(self.data)["summary"]["regressions"])

    def test_schema(self):
        for invalid in ([], [None], [{"id": "C|1", "answer": 7}],
                        self.data["baseline"][:-1], self.data["baseline"] * 2):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                ar.compare(dict(self.data, candidate=invalid))

    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            ar.unique_object([("id", 1), ("id", 2)])

    def test_cli_and_committed_report(self):
        result = subprocess.run([sys.executable, "-B", "answer_replay.py", "sample.json",
                                 "--format", "markdown"], cwd=ROOT, capture_output=True)
        self.assertEqual(result.returncode, 1)
        saved = (ROOT / "example-report.md").read_text(encoding="utf8")
        self.assertEqual(result.stdout.decode(), saved)

    def test_invalid_file_is_not_a_regression(self):
        result = subprocess.run([sys.executable, "-B", "answer_replay.py", "missing.json"],
                                cwd=ROOT, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertFalse(result.stdout)
