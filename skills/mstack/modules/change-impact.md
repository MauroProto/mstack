# Change impact

For "what could this break", a diff you do not trust yet, any change to a contract that other code reads, a schema migration, or a dependency upgrade.

Listing the callers is not the job: grep does that in a second. The job is the breakage that grep does not show.

## Prove the fact

An impact writeup that sounds right reads the same whether or not it is true. Find the one or two facts that the safety of the change depends on. Take each fact as far down this ladder as is cheap, and say where it stopped.

1. You said so. Worth nothing alone.
2. You pointed at the line: a real `file:line`, or the library's own source.
3. You walked the failure step by step and it does not reach.
4. You ran it: a script or a test that calls the real code and fails loudly if you are wrong.
5. You reproduced it in the running app.

Step 4 is usually one small script that imports the library the app ships and calls the exact function in question.

## Steps

1. Read the change: the diff, the symbols it adds, changes, and deletes, and what the code now does differently, including what the diff does not spell out.
2. Find the one fact the change is safe because of, such as "this call only drops cache entries that are already dead". Spend your time here, not on a long list of maybes.
3. Look where grep stops. Read the source of the library you call, at its pinned version and with any local patch. Work out when things run: microtasks, unmount, teardown. Follow what a symbol search misses: the JSON an API returns, a database column, a wire format, another language that reads the same bytes, a feature flag, code three hops downstream.
4. If a contract changed, find who still reads the old one: deployed clients, queued jobs, cached values, stored rows, other services, and older versions that keep running during a rollout.
5. Give each risk a real likelihood and a real cost. Keep the risks you confirmed and list the ones you cleared separately. Cite a real `file:line`. A search that finds nothing is an answer. Never invent a caller or an API.
6. Prove the one fact. Write the script or the test, run it, and paste the output.

## A schema or stored-data change

Data is the one thing a revert does not bring back. Do not ship the schema change and the code change in one release. Use expand, migrate, contract, with a deploy between steps:

1. **Expand.** Add the new column or table next to the old one, nullable.
2. **Write both.** The application writes the old shape and the new one.
3. **Backfill** the existing rows in batches, so that no single statement locks the table.
4. **Switch reads** to the new shape while both are still written.
5. **Contract.** Stop writing the old shape. Drop or rename it in a later deploy of its own, after no code reads it.

Additions go first. A drop or a rename goes last and alone. Run the down migration before merging. A down that recreates a dropped column does not bring its values back, so say when that is the case. Build a large index without blocking writes when the database can, for example `CREATE INDEX CONCURRENTLY` in Postgres.

## A dependency upgrade

1. Read the changelog for the whole range between the two versions, not only the version number. For a major version, read the migration notes.
2. Upgrade one dependency per change, or one group that has to move together. When a bulk upgrade breaks the build, you cannot tell which package did it.
3. Run the suite before and after. If the tests barely cover what the dependency does, that gap is the finding: add a test first.
4. Read the lockfile diff, including the indirect packages it pulls in. Never edit the lockfile by hand. The lockfile changes in the same commit as the manifest, regenerated with the project's own package manager and version.
5. Read the license file at the new version, not the package metadata, which lags. A move from a permissive license to copyleft, to source-available, or to a new attribution duty is the user's decision. New indirect packages show only in the lockfile: check theirs too.
6. For each breaking change in the range, list the call sites in this repo with `path:line`, or the search you ran and its empty result. Also look for what the migration notes do not say: a different default, a changed error type, a changed ordering. Those pass the type checker and fail in production.

## Rate the change

Rate each dimension from evidence, not from the size of the diff or the number of tests.

| Dimension | Levels |
|---|---|
| Impact if wrong | **low**: local behavior, no effect on a contract, state, or privilege. **moderate**: one component or consumer, with a clear containment boundary. **high**: shared runtime, public contract, persistent state, privileged boundary, or hard recovery. **critical**: cross-tenant, irreversible state, or fleet-wide. |
| Regression likelihood | **low**: narrow semantics, counterexamples rejected, relevant protection passes. **moderate**: some coupling or partial protection. **high**: complex or weakly protected behavior, important paths untested. **critical**: evidence already shows a regression or a bypass. |
| Regression protection | **strong**: assertions observe the changed property through the affected callers, and they ran on this exact change. **partial**: tests miss a caller, a failure mode, or a platform. **none**: nothing relevant ran. **unknown**: you cannot tell what ran. |
| Recoverability | **easy**: an isolated revert, no migration, no persisted incompatible state. **managed**: recovery needs coordination, replay, or cleanup. **hard**: rollback is unsafe, irreversible, or cross-version. |
| Confidence | **high**: the change, its callers, its boundaries, and the validation are all evidenced. **moderate**: the main path is traced and a gap remains that does not decide the outcome. **low**: reachability, the contract, or a behavior that decides the outcome is uncertain. |

Strong tests lower the likelihood and raise the confidence. They never lower the impact.

## Hand back

- **What it does.** What changed, including the part that is not obvious.
- **The one fact it is safe because of.** State it, say which step of the ladder it reached, and show the proof. If you could not prove it, write "unproven".
- **Risks.** For each one: how it breaks, the `file:line`, how likely, how bad, and how to check.
- **Rating.** The five dimensions.
- **Cleared.** What you checked and why it is fine.
- **Before merging.** The cheapest test or repro that catches the real bug, including the script you wrote.

---
Adapted from `blast-radius` (pstack, MIT). The rating table is adapted from `assess-patch-risk` (openai/codex-security, Apache-2.0); it is shortened and reworded here. The schema sequence and the upgrade steps are adapted from `deprecation-and-migration` and `code-review-and-quality` (addyosmani/agent-skills, MIT). The license check, the lockfile rules, and the table of breaking changes are adapted from `omh-refactor-plan` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
