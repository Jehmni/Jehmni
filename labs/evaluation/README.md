[All labs](../README.md) / [Profile](../../README.md)

# Answer replay · The score stayed the same

A new model fixes the parcel count for depot A. It also breaks depot B. Both versions get two out of three questions right. Would you release it?

![A fixed, B regressed, C unchanged](comparison.svg)

Run `python example.py regression.json` to see the failing comparison. Exit status 1 is intentional. Run the default example to see a corrected candidate pass.

**Contract.** Match responses by ID, require the same set of cases, and compare integer answers exactly. Record a SHA-256 digest of the questions and reference answers. This tiny set treats every question as mandatory. A newly correct answer cannot cancel a regression.

**Limit.** The recordings are handwritten model-output fixtures. This checks structured counts, not prose quality, provider drift or factual accuracy beyond the references.

[Failing fixture](regression.json) · [Passing fixture](fixed.json)

## Generate a review report

Run `python report.py regression.json report.svg` to turn any matching input file into a diagram. The renderer only writes the report. Use the scorer exit code for the release check. The tests regenerate the example in memory to catch stale diagrams.

[Report generator](report.py) · [Report tests](test_report.py)

[Source](example.py) · [Tests](test_example.py)

From this directory run

```sh
python example.py
python -m unittest -v
```
