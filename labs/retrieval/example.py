"""Retrieve a quoted sentence from an authorised collection or abstain."""
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    tenant: str
    source: str
    sentence: str


CATALOGUE = (
    Entry("north", "N-01", "Parcel collection closes at noon."),
    Entry("north", "N-02", "Returns require a printed label."),
    Entry("south", "S-01", "Parcel collection closes at midnight."),
)


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.casefold()))


def retrieve(tenant, query, catalogue=CATALOGUE):
    terms = words(query) - {"is", "the", "when", "at", "what", "time", "does", "a"}
    if not tenant or len(terms) < 2:
        return None

    # No other tenant participates in ranking, including ties.
    allowed = [entry for entry in catalogue if entry.tenant == tenant]
    scored = [(len(words(doc.sentence) & terms), doc) for doc in allowed]
    scored.sort(key=lambda item: (-item[0], item[1].source))
    if not scored or scored[0][0] != len(terms):
        return None
    if len(scored) > 1 and scored[0][0] == scored[1][0]:
        return None
    return scored[0][1]


def answer(tenant, question):
    match = retrieve(tenant, question)
    return f"{match.sentence} [{match.source}]" if match else "Insufficient evidence"


if __name__ == "__main__":
    for name in ("north", "south", "unknown"):
        print(name, answer(name, "What time is parcel collection?"))
