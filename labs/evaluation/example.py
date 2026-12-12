"""Compare two recorded output sets against one frozen reference."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).parent


def by_id(rows):
    if not isinstance(rows, list):
        raise ValueError("Expected an array of rows")
    result = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Expected an object")
        key = row.get("id")
        if not isinstance(key, str) or not key.strip() or not key.isprintable() or key in result:
            raise ValueError(f"Missing or duplicate identifier: {key!r}")
        result[key] = row
    if not result:
        raise ValueError("An empty run cannot pass")
    return result


def compare(cases, baseline, candidate):
    reference, old, new = map(by_id, (cases, baseline, candidate))
    if old.keys() != reference.keys() or new.keys() != reference.keys():
        raise ValueError("Runs must cover exactly the same questions")

    def correct(row, expected):
        return type(row.get("answer")) is int and row["answer"] == expected

    rows = []
    for key, case in sorted(reference.items()):
        if type(case.get("expected")) is not int:
            raise ValueError("Expected an integer count")
        before, after = [correct(run[key], case["expected"]) for run in (old, new)]
        rows.append(dict(id=key, before=before, after=after,
                         regression=before and not after))

    fingerprint = json.dumps(reference, sort_keys=True, separators=(",", ":")).encode()
    return dict(scorer="exact-int-v1", dataset=hashlib.sha256(fingerprint).hexdigest(),
                total=len(rows), baseline=sum(r["before"] for r in rows),
                candidate=sum(r["after"] for r in rows), cases=rows,
                passed=all(r["after"] for r in rows))


def replay(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) != {"cases", "baseline", "candidate"}:
        raise ValueError("Expected cases, baseline and candidate")
    return compare(**data)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("recording", type=Path, nargs="?", default=HERE / "fixed.json")
    try:
        report = replay(cli.parse_args().recording)
    except (ValueError, OSError) as error:
        cli.error(str(error))
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
