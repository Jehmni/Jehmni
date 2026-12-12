"""Offline regression check for two recorded sets of integer predictions."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys

TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}")


def index(rows, keys):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty list")
    result = {}
    for number, row in enumerate(rows, 1):
        if not isinstance(row, dict) or set(row) != keys:
            raise ValueError(f"Unexpected fields at row {number}")
        for field in keys & {"id", "group"}:
            if not isinstance(row[field], str) or not TOKEN.fullmatch(row[field]):
                raise ValueError(f"Invalid {field} at row {number}")
        if row["id"] in result:
            raise ValueError(f"Duplicate ID at row {number}")
        result[row["id"]] = row
    return result


def describe(changes):
    return {
        "total": len(changes),
        "baseline_correct": sum(r["before"] for r in changes),
        "candidate_correct": sum(r["after"] for r in changes),
        "regressions": [r["id"] for r in changes if r["before"] and not r["after"]],
        "fixes": [r["id"] for r in changes if r["after"] and not r["before"]],
        "still_wrong": [r["id"] for r in changes if not (r["before"] or r["after"])],
    }


def compare(data, *, strict=False):
    if not isinstance(data, dict) or set(data) != {"cases", "baseline", "candidate"}:
        raise ValueError("Expected cases, baseline and candidate")
    cases = index(data["cases"], {"id", "group", "expected"})
    runs = [index(data[k], {"id", "answer"}) for k in ("baseline", "candidate")]
    if any(run.keys() != cases.keys() for run in runs):
        raise ValueError("Each run must cover exactly the reference IDs")
    changes = []
    groups = defaultdict(list)
    for key in sorted(cases):
        case = cases[key]
        target = case["expected"]
        if type(target) is not int:
            raise ValueError("Reference values must be integers")
        a, b = (run[key]["answer"] for run in runs)
        row = {
            "id": key,
            "before": type(a) is int and a == target,
            "after": type(b) is int and b == target,
        }
        groups[case["group"]].append(row)
        changes.append(row)
    summary = describe(changes)
    failed = bool(summary["regressions"] or (strict and summary["still_wrong"]))
    reference = json.dumps(cases, sort_keys=True, separators=(",", ":")).encode()
    return {
        "reference_sha256": hashlib.sha256(reference).hexdigest(),
        "scorer": "integer-v1",
        "policy": "all-correct" if strict else "no-regressions",
        "passed": not failed,
        "summary": summary,
        "groups": {k: describe(groups[k]) for k in sorted(groups)},
    }


def markdown(report):
    status = "Pass" if report["passed"] else "Blocked"
    lines = [
        f"# Answer Replay · {status}", "",
        f"Policy \x60{report['policy']}\x60 · Scorer \x60{report['scorer']}\x60", "",
        "| Group | Before | After | Case changes |",
        "| --- | ---: | ---: | --- |",
    ]
    for name, stats in [*report["groups"].items(), ("**Total**", report["summary"])]:
        n = stats["total"]
        cells = [name, f"{stats['baseline_correct']}/{n}", f"{stats['candidate_correct']}/{n}"]
        changes = []
        for key, label in (("regressions", "Lost"), ("fixes", "Fixed"), ("still_wrong", "Still wrong")):
            if stats[key]:
                changes.append(label + " " + ", ".join(stats[key]))
        cells.append(" · ".join(changes) or "—")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines + ["", "Reference SHA-256", "", "\x60" + report["reference_sha256"] + "\x60", ""])


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("Duplicate JSON key")
        obj[key] = value
    return obj


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--strict", action="store_true", help="Require every answer to be correct")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    args = parser.parse_args(argv)
    try:
        payload = json.loads(args.input.read_text(encoding="utf8"), object_pairs_hook=unique_object)
        result = compare(payload, strict=args.strict)
    except (OSError, ValueError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2
    output = markdown(result) if args.format == "markdown" else json.dumps(result, indent=2) + "\n"
    sys.stdout.buffer.write(output.encode("utf8"))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
