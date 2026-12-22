# Split or resume work

## Split

One deliverable in one pull request is the default. Split only for a reason you can name: the pieces ship or roll back apart, one must be deployed before the next starts, a mechanical change would bury the rest of the diff, or the whole does not fit one review.

- Each task cuts a narrow, complete path through every layer it needs, and can be shown on its own. It is not one layer of a larger change. A rename across the repo is the exception: its own task, with a script.
- Give each one the outcome for the user, acceptance criteria, a command with its expected result, and what blocks it. Leave out file paths and code, which go stale.
- Two tasks that run together never write the same file. The last one depends on all the others and runs the real checks.
- Map every difference between today and the goal to a task and a check. One with neither is a gap, or a non-goal the user chose.
- Add at most five inputs or failures that the requirements imply and no planned test covers.
- When a problem shows only on the full run, pilot on a small part that includes the hard cases.

## Hand off

The reader starts with nothing but this text.

- **Mode.** Investigate, discuss or keep executing. A handoff must not turn work in progress back into a proposal.
- **State.** The exact revision, uncommitted changes, what is done and what is left.
- **Evidence.** What was verified, with the command and its result, and what was not.
- **Decisions already accepted,** constraints and the condition that means done.
- **Authority.** What the user allowed and where it ends. A handoff never adds permission.
- **First action.**

Use anchors that work on another machine: repo, branch, URL, public symbol, exact error text. Leave out absolute paths, secrets and personal data. Give it in the reply unless the user wants a file.

## Resume

The snapshot is already old. Compare its revision with the live state and reread the files the plan touches. Stop and report when a step's check fails twice, when the code no longer matches the plan, or when the next step reaches outside it.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
