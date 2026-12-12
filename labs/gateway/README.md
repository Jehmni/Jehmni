[All labs](../README.md) / [Profile](../../README.md)

# Inference routing · Pay for failed attempts

A primary provider times out. The caller can afford five credits. The failed attempt may already have cost three, so the backup must fit inside the remaining two.

Each provider receives the remaining time. A timeout or connection failure permits fallback. Invalid requests and malformed responses surface immediately. The caller gets the attempted providers and credits spent even on exhaustion.

**Try it.** Lower the example budget from five to four. The second provider should never be called.

**Limit.** Costs are synthetic upper bounds. The deadline check discards late answers but cannot interrupt a blocking provider. A real transport must enforce the timeout it receives. There is no live billing, credential handling or HTTP service.

[Source](example.py) · [Tests](test_example.py)

From this directory run

```sh
python example.py
python -m unittest -v
```
