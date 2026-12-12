import unittest

if __package__:
    from .example import HERE, compare, replay
else:
    from example import HERE, compare, replay


class ReplayTest(unittest.TestCase):
    def test_equal_totals_hide_regression(self):
        result = replay(HERE / "regression.json")
        self.assertEqual(result["baseline"], result["candidate"])
        self.assertEqual([r["id"] for r in result["cases"] if r["regression"]], ["B"])
        self.assertFalse(result["passed"])

    def test_fixed(self):
        self.assertTrue(replay(HERE / "fixed.json")["passed"])

    def test_incomplete_or_duplicate(self):
        ref = [{"id": "A", "expected": 1}]
        old = [{"id": "A", "answer": 1}]
        for new in ([], old * 2, [{"id": "B", "answer": 1}]):
            with self.assertRaises(ValueError):
                compare(ref, old, new)

    def test_boolean_is_not_a_count(self):
        ref = [{"id": "A", "expected": 1}]
        old = [{"id": "A", "answer": 1}]
        self.assertFalse(compare(ref, old, [{"id": "A", "answer": True}])["passed"])

    def test_malformed_rows(self):
        for wrong in [None, [None], [dict()], [dict(id=" ")], [dict(id="a")]]:
            with self.assertRaises(ValueError):
                compare(wrong, [dict(id="a")], [dict(id="a")])

    def test_case_order_does_not_change_report(self):
        import json
        data = json.loads((HERE / "fixed.json").read_text(encoding="utf-8"))
        before = compare(**data)
        data["cases"].reverse()
        data["candidate"].reverse()
        self.assertEqual(before, compare(**data))
