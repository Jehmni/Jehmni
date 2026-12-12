[Ofonime Akpaiso Eset](../README.md) / Engineering labs

# Six ways a system can fail

These are independent, small reference implementations. A fictional parcel network keeps the examples reproducible without customer data, credentials or model downloads. Each directory includes an executable example, tests and a design note.

| Start with | Failure to provoke |
| --- | --- |
| [01 · Answer replay](evaluation/README.md) | A flat score hides a new error |
| [02 · Versioned rules](decisions/README.md) | A current rule changes a past decision |
| [03 · Tool workflow](workflow/README.md) | A worker crashes after approval |
| [04 · Inference routing](gateway/README.md) | A retry exceeds the caller's budget |
| [05 · Retrieval](retrieval/README.md) | Two documents disagree |
| [06 · Model release](delivery/README.md) | A candidate fixes one example and breaks another |

## Run everything

Use Python 3.11 or later. From the repository root run

```sh
python labs/check.py
```

For tests across the labs and both standalone tools, run `python -m unittest discover -v` from the repository root.

The full runner executes each lab in a fresh interpreter. No extra packages, secrets or network calls are required. The workflow creates a temporary SQLite database and removes it when the demo exits.

[Read the runner](check.py) · [Technical specifications](spec.md)
