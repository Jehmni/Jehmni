"""Train a one-split classifier and simulate promotion on a separate holdout."""
from dataclasses import dataclass, replace

# Synthetic parcel widths and whether a package needs a large slot.
TRAIN = ((10, False), (18, False), (22, True), (32, True))
HOLDOUT = ((12, False), (19, False), (21, True), (30, True))


@dataclass(frozen=True)
class Model:
    version: str
    threshold: float

    def predict(self, width):
        return width >= self.threshold


def misses(model, samples):
    return {i for i, (width, label) in enumerate(samples)
            if model.predict(width) != label}


def train(version, samples):
    samples = tuple(samples)
    widths = sorted({x for x, _ in samples})
    if len(widths) < 2 or len({y for _, y in samples}) < 2:
        raise ValueError("Need distinct widths and both labels")
    choices = [Model(version, (left + right) / 2)
               for left, right in zip(widths, widths[1:])]
    return min(choices, key=lambda model: len(misses(model, samples)))


@dataclass(frozen=True)
class Registry:
    active: Model
    history: tuple = ()

    def promote(self, model, holdout):
        holdout = tuple(holdout)
        if not holdout or model.version in {m.version for m in (*self.history, self.active)}:
            raise ValueError("Need a holdout and a fresh version")
        before, after = misses(self.active, holdout), misses(model, holdout)
        if not after < before:
            raise ValueError("Require fewer misses with no new failures")
        return replace(self, active=model, history=self.history + (self.active,))

    def rollback(self):
        if not self.history:
            raise ValueError("No earlier release")
        return Registry(self.history[-1], self.history[:-1])


if __name__ == "__main__":
    start = Registry(Model("v1", 23))
    release = start.promote(train("v2", TRAIN), HOLDOUT)
    for stage in (start, release, release.rollback()):
        print(stage.active, "holdout errors", len(misses(stage.active, HOLDOUT)))
