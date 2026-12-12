"""Exercise the isolated demos and run their tests. Invoke from any directory."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LABS = ("evaluation", "decisions", "workflow", "gateway", "retrieval", "delivery")


def run(name, *args, expected=0):
    result = subprocess.run([sys.executable, "-B", *args], cwd=ROOT / name)
    if result.returncode != expected:
        raise SystemExit(f"{name}: {args} returned {result.returncode}, expected {expected}")


if __name__ == "__main__":
    for lab in LABS:
        print(f"\n--- {lab} ---", flush=True)
        run(lab, "example.py")
        run(lab, "-m", "unittest", "-v")
    run("evaluation", "example.py", "regression.json", expected=1)
    print("All labs passed, including the expected gate failure.")
