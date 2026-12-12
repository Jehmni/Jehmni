import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import Mock

if __package__:
    from .example import approve, open_store, propose, resume
else:
    from example import approve, open_store, propose, resume


class WorkerTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "jobs.db"
        self.db = open_store(self.path)
        self.addCleanup(lambda: self.db.close())
        propose(self.db, "a", "count", "a b c")

    def test_pending(self):
        with self.assertRaises(PermissionError):
            resume(self.db, "a")

    def test_recover_and_deduplicate(self):
        approve(self.db, "a")
        with self.assertRaises(RuntimeError):
            resume(self.db, "a", Mock(side_effect=RuntimeError))
        self.db.close()
        self.db = open_store(self.path)
        self.assertEqual(resume(self.db, "a"), 3)
        never = Mock(side_effect=AssertionError)
        self.assertEqual(resume(self.db, "a", never), 3)
        never.assert_not_called()

    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            propose(self.db, "b", "delete", "a")

    def test_duplicate_approval(self):
        approve(self.db, "a")
        with self.assertRaises(ValueError):
            approve(self.db, "a")

    def test_two_workers_share_a_single_committed_result(self):
        from concurrent.futures import ThreadPoolExecutor
        from threading import Barrier

        approve(self.db, "a")
        barrier = Barrier(2, timeout=5)
        worker = Mock(return_value=3)

        def run():
            other = open_store(self.path)
            try:
                barrier.wait()
                return resume(other, "a", worker)
            finally:
                other.close()

        with ThreadPoolExecutor(max_workers=2) as executor:
            jobs = [executor.submit(run) for _ in range(2)]
            self.assertEqual([job.result(timeout=10) for job in jobs], [3, 3])
        worker.assert_called_once_with("count", "a b c")
