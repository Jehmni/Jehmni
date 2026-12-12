# Answer Replay

Compare two saved sets of structured model answers against the same reference. A candidate may fix an error for one group while introducing a new error for another. This tool reports both changes and returns a CI exit code. It needs Python 3.11+ and no network access.

## Reproduce a blocked release

From this directory run

```sh
python answer_replay.py sample.json --format markdown
python -m unittest discover -v
```

The first command intentionally returns 1. Both versions score three out of four. The candidate fixes L1 but misses C1. [Read the generated report](example-report.md).

## Input and policy

The [example recording](sample.json) supplies case IDs, groups, expected integer values and two answer sets. IDs and groups use letters, digits, underscores, full stops and hyphens. Duplicate IDs, missing cases and invalid reference values are input errors. A malformed prediction counts as wrong. For example, a boolean cannot stand in for an integer.

By default, the gate blocks newly incorrect answers. Add `--strict` to require all answers to pass. The default format is JSON. Exit codes are 0 for pass, 1 for a blocked release and 2 for invalid input.

The report records the scoring policy and a digest of the reference cases. It omits answer content. The digest identifies the reference data only. It cannot authenticate the origin of a run.

## Limits

Designed for exact integer outputs. It cannot score free text, causal reasoning or semantic similarity. It does not contact a model or determine whether a reference answer is true.

[Implementation](answer_replay.py) · [Test suite](test_answer_replay.py)
