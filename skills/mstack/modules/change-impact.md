# What could break?

Listing callers is the easy part. The job is the breakage that a search does not show.

## Prove the one fact

Find the fact that makes the change safe, such as "this call only drops entries that are already dead". Take it as far down this ladder as is cheap, and say where it stopped:

1. You said so. Worth nothing alone.
2. You pointed at the line, in this repo or in the library's own source.
3. You walked the failure step by step and it does not reach.
4. You ran a script or a test that calls the real code and fails loudly if you are wrong. Usually one small file.
5. You reproduced it in the running app.

## Where a search stops

- The library you call, at its pinned version and with local patches.
- When things run: microtasks, unmount, teardown.
- Names built at run time, reflection, a selector or a query that reaches in from elsewhere.
- Who still reads the old shape: deployed clients, queued jobs, cached values, stored rows, and the old version that keeps running during a rollout.

For each risk give the input, the wrong result, the `file:line`, the likelihood and the cost. Strong tests lower the likelihood, never the cost. List what you cleared apart. Never invent a caller.

## Cleanup

Preserve public names, stored formats, defaults, error types, ordering and side effects. Keep runtime checks until real callers prove them redundant. One kind of change per pass, with the check between passes. Keep unrelated edits, license notices, directives and comments that explain a reason.

## Stored data

A revert does not bring data back. Put a deploy between steps:

1. **Expand.** Add the new column or table, nullable.
2. **Write both** shapes.
3. **Backfill** in batches that can restart, so that no statement locks the table.
4. **Switch reads** while both are written.
5. **Contract.** Stop writing the old shape. Drop it in a later deploy of its own.

Run the down migration on a copy. A down that recreates a dropped column does not restore its values. Build a large index without blocking writes, as with `CREATE INDEX CONCURRENTLY` in Postgres.

## Dependency upgrades

- Read the release notes for the whole range. For each breaking change, list the call sites or the search that found none.
- Look for what the notes leave out: a different default, a changed error type or ordering. Those pass the type checker.
- One dependency per change, or one group that must move together. Run the suite before and after.
- Regenerate the lockfile with the project's own package manager and version. Read its diff, including indirect packages.
- Read the license file at the new version: package metadata lags. A move to copyleft or source-available is the user's decision.

---
Adapted from Apache-2.0 sources and modified. See `../THIRD_PARTY.md`.
