"""Simulated inference routing with a per-request attempt budget."""
from collections.abc import Callable
from dataclasses import dataclass
from math import isfinite
from time import monotonic


@dataclass(frozen=True)
class Provider:
    name: str
    cost: int
    invoke: Callable[[str, float], str]


@dataclass(frozen=True)
class Reply:
    text: str
    provider: str
    spent: int
    attempts: tuple[str, ...]


class Unavailable(Exception):
    def __init__(self, attempts, spent):
        super().__init__("No response within budget")
        self.attempts = tuple(attempts)
        self.spent = spent


def route(prompt, providers, budget, timeout=2.0, clock=monotonic):
    if type(budget) is not int or budget < 0:
        raise ValueError("Invalid budget")
    if type(timeout) not in (float, int) or not isfinite(timeout) or timeout <= 0:
        raise ValueError("Expected a positive finite timeout")
    deadline = clock() + timeout
    spent, attempts = 0, []
    for provider in providers:
        if type(provider.cost) is not int or provider.cost <= 0:
            raise ValueError("Invalid cost")
        remaining = deadline - clock()
        if remaining <= 0:
            break
        if spent + provider.cost > budget:
            continue
        spent += provider.cost
        attempts.append(provider.name)
        try:
            text = provider.invoke(prompt, remaining)
        except (TimeoutError, ConnectionError):
            continue
        if clock() >= deadline:
            break
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Malformed provider output")
        return Reply(text, provider.name, spent, tuple(attempts))
    raise Unavailable(attempts, spent)


if __name__ == "__main__":
    def offline(prompt, timeout):
        raise ConnectionError("synthetic outage")

    pool = [Provider("primary", 2, offline),
            Provider("backup", 3, lambda prompt, timeout: "example reply")]
    print(route("Summarise this parcel", pool, 5))
