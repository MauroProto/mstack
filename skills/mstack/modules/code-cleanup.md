# Code cleanup

For a request to clean up code or trim comments, and as a last pass over a diff when asked.

When you are given files, the scope is those files. Otherwise it is the branch's commits since the merge base (`git merge-base <base> HEAD`) plus the files this task touched, committed or not. Other uncommitted or untracked files are in scope only when the user names them.

Behavior never changes: the same tests pass before and after, and nothing public is renamed. Public means it exists on the base branch or was released.

## What goes

**A comment that says what the next line does.** Delete it. If the line is unclear without it, rename something.

```ts
// Close the popup when Escape is pressed.
if (event.key === "Escape") close()
```

**A comment on every declaration.** The name and the type say what most constants, fields, and functions are. Delete each comment that does not stop a reader from getting the code wrong.

**A comment that explains the design**: what a value holds, where it is kept, who reads it. The code says that. Keep the one fact the code cannot show, in one line, or delete the comment.

**A comment that narrates history or the task.** "Now we", "Updated to", "Fixed the bug where", "As requested". Delete it. Git holds the history.

**A section banner**, such as `// ---- Helpers ----`. Delete it. Split the file if it needs signposts.

**Documentation that repeats the name**, such as `/** The value. */ value`. Say what the reader cannot see: the default, the unit, when it is called, what happens on change.

**A defensive check that the types already rule out.** `if (!items) return` on `items: Item[]`, `?? []` on a value that is never undefined, `try` around code that cannot throw. Before you delete one, confirm which inputs reach that line at run time: data that crosses a boundary (a network response, a parsed file, a cast, a caller in another language) can break what the type promises. If such input can arrive, keep the check, or move it to the boundary and narrow there.

**A cast or a non-null assertion with no reason.** Make the type right, or say why in a comment.

**A helper with one caller, or a wrapper that only renames.** Inline it, unless its name explains something the call cannot.

**A name that says nothing**: `data`, `result`, `temp`, `flag`, `handleClick2`. Name what it is: `highlightedItem`, `isOpen`, `onTriggerPress`.

**An option nobody passes**, a parameter with one value, a config object for one setting. Delete it.

**A compatibility layer for a shape that never shipped**: an adapter, a `V2` or `Legacy` schema, a union of the old and new shapes, a fallback reader, a migration test. Name the deployed, persisted, or externally consumed shape that the layer protects, and check that shape against the base branch and its history, not against earlier commits on your own branch. A shape introduced earlier on the same unmerged branch is not legacy: keep the final shape and delete the layer. Keep the layer when the branch was deployed, when data was written in the old shape, or when an external contract names it.

**Logs, probes, and commented-out code.** Delete them.

## What stays

- A comment that says why, in three lines at most: a browser bug and the browser, a trade-off, a link to the spec or the test that pins the behavior.
- Documentation on public fields and exports. Make it say more. Do not delete it.
- What each caller relies on. When you replace local code with a shared helper, check that the helper keeps the same precedence and accepts the same categories.
- A symbol with no caller in the repo can still be in use. Before you delete it, rule out a public export of a published package, an entry point or a plugin registered in the manifest, a lookup by name (grep the name as a string too), a name a framework finds on its own (routes, fixtures, models, signal handlers), and callers in another repository.
- An error the code swallows. Changing it changes what callers receive, so a cleanup reports it and leaves it.

## Steps

1. List what you will change, by file, before you touch anything. A detector such as `knip` or `vulture` gives candidates, not verdicts: check each one as above.
2. Make the changes. For a large cleanup, name first the check that goes red if each file's behavior changes, and write one where none exists. Then make one kind of change per pass, in this order: dead code, then duplicates, then names. Run the checks after each pass, and do not start the next one on a red check.
3. Run the repo's own lint, format, type check, and the tests for what you touched. Check the exit codes.
4. Read the diff once more. Revert any change that does not make the code easier to read.
5. If one pattern showed up in three or more files, propose a lint rule for it.

---
Adapted from `ui-sdk-unslop` (vercel-labs/ui, Apache-2.0). Changes: the rules tied to that repository's lint scripts and conventions are removed, and the run-time check before deleting a guard is added. The scope, the compatibility pattern, and the check on shared helpers are adapted, with permission, from the `simplify` skill of Factory's Droid CLI. The checks before deleting a symbol with no caller and the passes for a large cleanup are adapted from `omh-ai-slop-cleaner` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
