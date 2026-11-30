# Retries and shared state

For an operation that changes state and can be retried, interrupted, or run twice, and for several actors that write the same file, branch, key, or record.

## Make the operation converge

Design it to reach the correct state however many times it runs and wherever the last run stopped.

- Derive each step from the state that exists, not from what the previous run meant to do. Read the current state, compare it with the goal, and apply the difference.
- Whatever a run leaves behind (a lock, a temporary file, a half-written record, a claimed job) must be recognizable as stale by the next run, from evidence that holds wherever the previous run stopped. A lock carries its owner and a time. Write to a temporary path and rename it into place.

The test: what happens if this runs twice? What if the previous run crashed at each possible point? If the answer depends on what was left behind, add a reconciliation step.

## Calls to a provider

- Send a stable idempotency key with every call that creates or charges. Derive it from the business fact (the order id and the attempt's purpose), not from a new random value on each retry.
- When the result is unknown, such as a timeout or a dropped connection, do not repeat the call blind. Look the operation up by its key, or reconcile against the provider's record, and then decide.

## Before you add a lock

When concurrent actors might write the same thing, ask first whether they need one shared object or are publishing independent facts. The default is to give each actor its own file, key, branch, or directory, and to merge only where the state is read. Two workers that append to one file need a lock. Two workers that each write their own file need nothing.

Serialize access only when one shared target is a real invariant, and do it in the structure: a lockfile, a single writer, sequential phases, compare-and-swap. An instruction such as "do not run these at the same time" is not concurrency control.

---
Adapted from the `make-operations-idempotent` and `separate-before-serializing-shared-state` principles (pstack, MIT). The section on provider calls is new. See `../THIRD_PARTY.md`.
