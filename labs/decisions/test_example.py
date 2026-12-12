import unittest
from dataclasses import replace
from unittest.mock import Mock

if __package__:
    from .example import decide, replay, present
else:
    from example import decide, replay, present


class PolicyTest(unittest.TestCase):
    def test_policy_drift(self):
        old = decide(1750, "v1")
        self.assertEqual(replay(old).route, "locker")
        self.assertEqual(decide(1750, "v2").route, "counter")

    def test_boundary(self):
        self.assertEqual(decide(1500, "v2").route, "locker")
        self.assertEqual(decide(1501, "v2").route, "counter")

    def test_mismatch(self):
        with self.assertRaises(ValueError):
            replay(replace(decide(1750, "v1"), route="counter"))

    def test_invalid(self):
        for args in [(True, "v1"), (0, "v1"), (4, "v3"), (1.2, "v2")]:
            with self.assertRaises(ValueError):
                decide(*args)

    def test_commentary_is_optional(self):
        decision = decide(1750, "v1")
        result = present(decision, Mock(side_effect=TimeoutError))
        self.assertEqual(result["decision"]["route"], "locker")
        self.assertIn("2000 g", result["commentary"])
