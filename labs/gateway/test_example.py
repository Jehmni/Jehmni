import unittest
from unittest.mock import Mock

if __package__:
    from .example import route, Provider, Unavailable
else:
    from example import route, Provider, Unavailable


class RouterTest(unittest.TestCase):
    def setUp(self):
        self.fallback = Provider("backup", 2, Mock(return_value="ok"))
        self.primary = Provider("primary", 3, Mock(side_effect=TimeoutError))

    def test_counts_failed_attempt(self):
        reply = route("x", [self.primary, self.fallback], 5)
        self.assertEqual(reply.attempts, ("primary", "backup"))
        self.assertEqual(reply.spent, 5)

    def test_exhausted(self):
        with self.assertRaises(Unavailable) as failure:
            route("x", [self.primary, self.fallback], 4)
        self.assertEqual(failure.exception.spent, 3)
        self.fallback.invoke.assert_not_called()

    def test_expired(self):
        with self.assertRaises(Unavailable):
            route("x", [self.fallback], 5, clock=Mock(side_effect=[0, 1, 3]))

    def test_programming_error_stops_retry(self):
        broken = Provider("a", 1, Mock(side_effect=ValueError))
        with self.assertRaises(ValueError):
            route("x", [broken, self.fallback], 8)
        self.fallback.invoke.assert_not_called()

    def test_invalid_deadline_cannot_disable_timeout(self):
        for limit in [float("nan"), float("inf"), 0, -1, True]:
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                route("x", [self.primary], 3, timeout=limit)
        self.primary.invoke.assert_not_called()

    def test_fallback_inherits_remaining_deadline(self):
        clock = Mock(side_effect=[0.0, 0.1, 1.5, 1.6])
        route("x", [self.primary, self.fallback], 5, timeout=2, clock=clock)
        self.fallback.invoke.assert_called_once_with("x", 0.5)
