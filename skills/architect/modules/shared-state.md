# Retries and shared writes

- Separate independent facts when possible. For a shared invariant, enforce it at the storage boundary. Use a conditional write, transaction, compare-and-swap or a lock shared by every writer. A per-process lock cannot coordinate separate processes.
- Give a logical operation a durable, stable key. Record its result atomically with its effects. Resolve retries before checking remaining capacity. Reject a different payload for the same key.
- After a timeout, reconcile with the provider using the original key. Never assume a lost response means the write failed.
- For files, hold the lock across read, validation and atomic replacement. Use a stable lock target. Recover stale ownership from evidence.

Exercise duplicate and distinct concurrent calls, interrupted writes and a lost response. Check persisted state as well as return values.

---
Adapted from the `make-operations-idempotent` and `separate-before-serializing-shared-state` principles (pstack, MIT). The section on provider calls is new. See `../THIRD_PARTY.md`.
