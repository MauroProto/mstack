# Bulk changes

For a sweep, a migration, or many similar edits. Skip it when one edit and one check are enough.

## Build the tool

When the same edit happens more than a few times, write the codemod or script that does it. Look for an existing formatter or migration tool first.

1. Do the first unit by hand, including one exception.
2. Run the tool on that unit. It must reproduce what you did by hand.
3. Run it twice. The second run changes nothing.
4. If it deletes or rewrites, make it print what it would touch, and read that list.
5. Run the rest in batches a person could review, with the check after each one.

Tell the user where the script is. Keep it in the repo only if the work will repeat.

## Order

- Run the check on the untouched code first. A baseline that already fails proves nothing later.
- Do not advance on red. Fix the unit or revert it.
- Removals first, then the reshape. A rename or a move goes apart from a change in behavior.
- Take a unit apart, with its own evidence, when it depends on order or precedence, when its name is built at run time, or when tests, scripts or config refer to it by name. Search the whole repo before you delete a name, including docs and config.
- Count skipped and unexpected files at the end, and compare with the inventory.

## A rewrite in phases

A shim, a flag or a double path that exists only to keep every step working tends to stay for years. Write one only when something real depends on it between phases, and put the step that removes it in the plan. Breakage between phases is acceptable when it is declared, scoped and reversible. For a live data path or a published API, use the stored-data steps in `change-impact.md`.

## Hours of work

Keep a log that only grows, one row per decision: time, phase, decision, reason, a pointer to the evidence, result. A wrong call gets a new row. Keep it out of git unless the user wants it. At the end, point to the rows with weak evidence and to the checks you skipped.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
