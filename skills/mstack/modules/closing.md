# Review the result

A local, low-risk change needs a look at the diff and one real use of the changed path. Use the rest for a requested review, or when the change can affect permissions, money, stored data, a public contract or concurrent work. A one-line permission change qualifies. Audits stay read-only unless fixes were requested.

## Probe the real thing

Confirm the revision you are running. Prefer the command CI runs. If a check fails, verify the way you observed the result too. Pick probes that could expose a false success:

- Save two different values, reload, and read back the second.
- Interrupt an action, retry it, and look for duplicate effects. Race two writers.
- Force two different failures. An unavailable database must not look like a missing record.
- For access control, use one allowed and one denied identity.
- Check public exports from the built package, not from the source tree.

Remove only the state your probes created.

## Cheap roads to green

Compare the diff with its base for the ways a check passes without a fix:

1. A threshold moved: a budget, a severity, a check dropped from a stage.
2. A test got easier: `.skip`, a deleted test, assertions removed from one that stayed.
3. A checker was silenced: `@ts-ignore`, `eslint-disable`, `# noqa`, `# type: ignore`, `nosemgrep`, `gitleaks:allow`.
4. Work is unfinished: a stub, an empty `catch`, a log where an error should surface, a `TODO` in place of the code.
5. An exception appeared: an allowlist entry that nobody discussed.
6. A script cannot fail: no `set -e` or `pipefail`, or an exit status that ignores a step.

## A finding needs a case

State the input or situation, the wrong result, the file and line, and how to reproduce it. Name the load you assumed for anything about scale. Drop a candidate when a spec, a test or a comment says the behavior is intended, when its trigger needs a privilege nobody in the threat model has, or when it fails only in theory. Report a defect that was already in the base apart from the ones the change adds. No findings is a valid result.

For each behavior the change alters, ask whether a test would go red if it broke tomorrow. A skipped test, a snapshot alone, or an assertion that a mock was called does not count.

## When you receive a review

Each comment is a claim. Check it against the code and this version: is it right, does it break a caller, is there a recorded reason for the current code? Apply what is right, blockers first, and verify each change. Answer what is wrong with evidence: the line, the test, the search that found no caller. When a comment contradicts a decision of the user, keep the decision and flag the conflict. On a pull request, answer each inline comment in its own thread.

## Report

Findings first. Then what you read in full, what you sampled, the commands with their results, and what you could not verify.

---
Adapted from Apache-2.0 sources and modified. See `../THIRD_PARTY.md`.
