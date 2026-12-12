"""Replay a parcel decision using the policy that originally produced it."""
from dataclasses import asdict, dataclass
import json
from types import MappingProxyType

LIMITS = MappingProxyType({"v1": 2000, "v2": 1500})


@dataclass(frozen=True)
class Decision:
    grams: int
    version: str
    limit: int
    route: str
    reason: str


def decide(grams, version):
    if type(grams) is not int or grams <= 0:
        raise ValueError("Weight must be a positive integer")
    if version not in LIMITS:
        raise ValueError("Unknown policy version")
    maximum = LIMITS[version]
    if grams <= maximum:
        return Decision(grams, version, maximum, "locker", "within_limit")
    return Decision(grams, version, maximum, "counter", "above_limit")


def replay(record):
    if record != decide(record.grams, record.version):
        raise ValueError("Decision differs from the recorded policy")
    return record


def present(record, explain):
    fallback = f"{record.grams} g. Locker limit {record.limit} g."
    try:
        message = explain(record)
    except (TimeoutError, ConnectionError):
        message = fallback
    return {"decision": asdict(record), "commentary": message}


if __name__ == "__main__":
    original = decide(1750, "v1")
    saved = json.dumps(asdict(original))
    print("Replayed", replay(Decision(**json.loads(saved))))
    print("Current ", decide(1750, "v2"))
