[All labs](../README.md) / [Profile](../../README.md)

# Retrieval · Same question, different evidence

Two fictional depots have different opening hours. Both publish a sentence about parcel collection. Asking the same question of each depot must return the appropriate sentence and document identifier.

**Design.** Select a collection before ranking. Require two meaningful tokens, complete token coverage and a unique top result. Quote the original sentence with its source. Otherwise abstain.

**Experiment.** Add a second matching statement for the same depot. A tie now returns insufficient evidence. That is deliberately conservative. For example, “parcel pickup” also misses “parcel collection”.

**Scope.** This is an extractive baseline for the retrieval layer of a RAG system. A trusted caller supplies the tenant. Real access control must be enforced by the service and storage layer. No model, vector index or real documents are used.

[Source](example.py) · [Tests](test_example.py)

From this directory run

```sh
python example.py
python -m unittest -v
```
