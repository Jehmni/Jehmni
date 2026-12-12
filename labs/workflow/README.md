[All labs](../README.md) / [Profile](../../README.md)

# Durable tool workflow · Recover an approved job

An agent proposes an action. A human approves it. The worker restarts. Where does the permission live?

This exercise starts at the tool boundary. SQLite stores the proposed tool, argument and approval state. A worker can pick up the same identifier after restarting. Word counting and sorting are the only supported tools. An unapproved job cannot execute.

**Failure model.** An exception rolls back the write transaction, leaving the job ready for retry. A repeat request after commit returns the recorded output. One test closes and reopens the database after a simulated failure. Another starts two workers on separate connections and checks that both receive the same result while the tool runs once.

**Trade-off.** A write transaction serialises the workers. That is useful for this small example with pure functions. External side effects need a separate delivery protocol, downstream idempotency and authenticated approvals. No external requests are made.

[Source](example.py) · [Tests](test_example.py)

From this directory run

```sh
python example.py
python -m unittest -v
```
