# Work of many steps

For a sweep, a migration, a rewrite in phases, or any run of similar edits across many files. Skip it for a change that fits in one edit and one check.

## One unit, one check

- Split the work into units that each end in a state you can check: a test passes, the build is green, a count matches.
- Before the first unit, run the check on the untouched code. A baseline that already fails proves nothing later.
- Each unit is a bracket: known-good state, one change, run the check, go on.
- Do not advance on red. Fix the unit or revert it before you start the next one. Three units of mixed errors cost more than three stops.
- Run the check for every unit even when a tool makes the edits.

## An order that proves the work

Deliver in the order that lets a reviewer check each step alone.

- The failing test first, then the fix.
- The removal first, then the reshape. Dead code, redundant checks, and unused options go before you build on the code that held them.
- The baseline first, then the treatment.
- A mechanical change (a rename, a move) apart from a change in behavior.

When the user asked for commits, each one builds and passes on its own.

## Build the tool

When the same edit will happen more than a few times, or one claim has to be checked in many places, write the tool that does it: a codemod, a script, a generator, or a check that can be run again. Two or three obvious edits need no tool.

1. Do the first unit by hand to learn its shape.
2. Write the tool and run it on that unit. It must produce what you did by hand.
3. Make it safe to run twice: a second run changes nothing.
4. When the tool deletes or rewrites, make it print the list of what it would touch first, and read that list.
5. Run it over the rest in batches, with the unit check after each batch.

Write the smallest script that does the job, never a framework. Say where the script is: a reviewer can rerun it, which a hand edit does not allow. Keep it in the repo only when the work will be repeated after this session.

## Before you take a unit

Look for the signs that a unit is not as mechanical as it seems, and take the plain ones first:

- nobody clearly owns it;
- other code depends on it from a distance: a global name, a string built at run time, a selector or a query that reaches in from elsewhere;
- its behavior depends on order or on precedence;
- tests, scripts, or automation outside the diff refer to it by name.

Before you delete a name, search the whole repo for it, including tests, scripts, config, and docs. A unit that shows these signs gets its own step and its own evidence.

Take the smallest unit that can fail on its own, and let it fail early. A check that fails on one small unit costs minutes. The same defect found after the whole migration has landed costs the migration.

## Keep a decision log

For a run of hours, or work the user will review after stepping away, keep one log that only grows: a TSV file with one row per decision.

| Column | Holds |
|---|---|
| `ts` | Timestamp, ISO 8601 |
| `phase` | The phase or workstream |
| `decision` | What was chosen or done, in one line |
| `why` | The reason, in plain words |
| `evidence` | A pointer, never a paragraph: a commit, a `file:line`, a path to an artifact or a screenshot |
| `result` | The outcome: `tests green`, `reverted`, `inconclusive`, `open` |

- Log decision points, not every action: a fork chosen, a unit finished with its check, a pivot or a revert with its trigger, a blocker.
- Never edit or delete a row. A wrong call gets a new row that replaces it.
- Keep the file outside git, at `decisions.tsv` in the work directory, unless the user wants the trail in the repo.
- Before you hand back, walk the rows against what happened. Every row maps to a real action, every pointer resolves, and a pivot that shaped the work and is missing gets added.

In the report, point to the rows the user should look at first: decisions with weak evidence, checks you skipped, and choices that look risky now.

## A rewrite in phases

- Aim at the end state. Shims, double paths, and flags that exist only to keep every intermediate step working tend to stay for years. Write one only when something real depends on it between phases, such as a deployed service or another team's caller, and put the step that removes it in the plan.
- Planned breakage is acceptable when it is declared, scoped, and reversible. Before you start, say which parts will be broken between which phases, and how to get back.
- While migrating, run the checks for the area you are touching. At each phase boundary and at the end, run everything: the type check, the whole suite, and the real artifact.

This does not apply to a live data path or a published API, where callers cannot break for an hour. Use the expand, migrate, contract sequence in `change-impact.md` there.

---
Adapted from `principle-sequence-verifiable-units`, `principle-build-the-lever`, `principle-outcome-oriented-execution`, and `principle-subtract-before-you-add`, and the decision log from `show-me-your-work` (pstack, MIT). See `../THIRD_PARTY.md`.
