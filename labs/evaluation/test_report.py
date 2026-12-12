import unittest
import xml.etree.ElementTree as ET

if __package__:
    from .example import HERE, replay
    from .report import render
else:
    from example import HERE, replay
    from report import render


class ReportTest(unittest.TestCase):
    def test_checked_in_report_matches_results(self):
        expected = render(replay(HERE / "regression.json"))
        self.assertEqual((HERE / "comparison.svg").read_text(encoding="utf-8").strip(), expected)
        self.assertIn("Regression", expected)
        self.assertIn("BLOCKED", expected)

    def test_ids_are_inert_text(self):
        report = replay(HERE / "fixed.json")
        report["cases"][0]["id"] = "<script>&"
        svg = render(report)
        ET.fromstring(svg)
        self.assertNotIn("<script>", svg)
        self.assertIn("PASS", svg)
