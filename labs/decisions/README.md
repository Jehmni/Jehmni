[All labs](../README.md) / [Profile](../../README.md)

# Versioned rules · One parcel, two valid routes

A locker used to accept 2 kg parcels. A new contract reduces the limit to 1.5 kg. A 1.75 kg parcel was correctly sent to a locker last week and should go to a counter today.

The decision records the input, version, applicable threshold, route and reason. Replay uses the recorded version. A separate function adds optional commentary and handles an unavailable service. Its result cannot replace the route field.

**Try it.** Change the historical threshold to 1600 and run the tests again. The policy drift test should fail. Restore the original and add a third policy instead.

**Limit.** Replay checks consistency with known policies. It cannot prove the provenance of a record. A real audit log also needs durable storage and access controls.

[Source](example.py) · [Tests](test_example.py)

From this directory run

```sh
python example.py
python -m unittest -v
```
