[Profile](../README.md) · [Next note](workers.md)

# When a flat score hides a regression

Imagine two versions of a parcel assistant. Each version gets two of three questions right. A release check that only compares average accuracy would let the new version through.

![Synthetic example comparing the answers in two runs](../labs/evaluation/comparison.svg)

The interesting part is the row that changed from correct to incorrect. Depot B asked about three crates with two parcels each. The previous answer was six. The candidate said five. Depot A's improvement has hidden B's new error in the total.

## Choose the rule before looking at the candidate

For an invariant such as counting parcels, I would treat every known correct answer as a regression test. For a more exploratory task, I might accept a different balance. Either way, the release owner should decide which errors matter before a score arrives.

| Check | What it can tell us |
| --- | --- |
| Compare aggregate accuracy | Whether the total changed |
| Compare individual IDs | Which previously correct examples broke |
| Group by task or cohort | Where the losses are concentrated |
| Run fresh cases | Whether the improvement extends to unfamiliar inputs |

The first three checks can use saved output. The last one needs new observations. Replaying old answers can test new scoring code, but it cannot tell us how a provider behaves today.

## Try it

Run the [small lab](../labs/evaluation/README.md) to reproduce the three rows, then use [Answer Replay](../tools/answer-replay/README.md) to compare grouped results and inspect the release decision.
