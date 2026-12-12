[Profile](../README.md) · [Previous note](README.md)

# Two workers, one approved job

A human approves an action. The first worker restarts, then a second worker picks up the same job. I want both callers to receive the same result, and I want to know how many times the tool ran.

The [worker example](../labs/workflow/example.py) stores the approval and the result in SQLite. The first worker takes a write transaction before reading the job. A second writer waits. If the first commits, the second can read the saved result.

## What would convince me?

A sequential retry test alone is weak evidence. The [concurrency test](../labs/workflow/test_example.py) opens two connections, synchronises the workers at a barrier and sends both to the same job. It checks both return values and counts calls to the local tool.

There is still a failure window. Imagine the first worker calls a shipping service, buys a label and crashes before recording the result. The database rolls back. The shipping service has already acted. A retry can buy a second label.

For a real integration, I would give each operation a stable identifier, persist the request before dispatch and require the receiving service to recognise retries. If the receiver cannot do that, recovery needs a way to reconcile an uncertain result before trying again.

## What the example proves

For short, pure functions a local transaction can coordinate concurrent workers. Holding the write lock while doing slow network I/O would also delay unrelated jobs. That cost is a reason to change the design when the tool moves outside the database boundary.

[Run the example](../labs/workflow/README.md) · [Read about historical decisions](../tools/decision-ledger/design.md)
