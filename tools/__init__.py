"""Include the standalone projects in repository-wide unittest discovery."""
from pathlib import Path
import unittest


def load_tests(loader, tests, pattern):
    # Each project also runs on its own with its directory as discovery root.
    root = Path(__file__).resolve().parent
    for project in ("answer-replay", "decision-ledger"):
        tests.addTests(unittest.TestLoader().discover(
            str(root / project), pattern=pattern or "test*.py"))
    return tests
