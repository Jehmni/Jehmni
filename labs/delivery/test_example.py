import unittest

if __package__:
    from .example import Registry, Model, TRAIN, HOLDOUT, train, misses
else:
    from example import Registry, Model, TRAIN, HOLDOUT, train, misses


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        self.start = Registry(Model("v1", 23))

    def test_fit_and_rollback(self):
        fitted = train("v2", TRAIN)
        self.assertEqual(fitted.threshold, 20)
        updated = self.start.promote(fitted, HOLDOUT)
        self.assertFalse(misses(updated.active, HOLDOUT))
        self.assertEqual(updated.rollback(), self.start)

    def test_new_error_blocks_promotion(self):
        with self.assertRaises(ValueError):
            self.start.promote(Model("v2", 18), HOLDOUT)

    def test_invalid_release(self):
        for name, samples in [("v1", HOLDOUT), ("v2", ())]:
            with self.assertRaises(ValueError):
                self.start.promote(Model(name, 20), samples)

    def test_no_previous(self):
        with self.assertRaises(ValueError):
            self.start.rollback()

    def test_bad_training_input(self):
        with self.assertRaises(ValueError):
            train("v2", [(1, False), (2, False)])

    def test_single_pass_samples(self):
        fitted = train("v2", iter(TRAIN))
        self.assertEqual(fitted.threshold, 20)
        self.assertEqual(self.start.promote(fitted, iter(HOLDOUT)).active, fitted)
        with self.assertRaises(ValueError):
            self.start.promote(Model("v3", 18), iter(HOLDOUT))
