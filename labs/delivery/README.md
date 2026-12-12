[All labs](../README.md) / [Profile](../../README.md)

# Model delivery · Revert a release

A parcel sorter chooses a small or large slot from a width measurement. Fit a single threshold on labelled examples, evaluate on a separate holdout and restore the previous model.

The fitted model must fix at least one error without introducing any new ones. Comparing sets of failed example IDs makes this stricter than a test of average accuracy. The registry returns a new immutable snapshot on each change.

**Try it.** Set the candidate threshold to 18. It fixes a miss at 21 but introduces a new one at 19. The release is rejected.

**Limits.** This is a local simulation with a tiny synthetic holdout and no deployment target. A real rollout also needs a persistent artifact registry, an independent evaluation set, traffic controls and post-release monitoring.

[Source](example.py) · [Tests](test_example.py)

From this directory run

```sh
python example.py
python -m unittest -v
```
