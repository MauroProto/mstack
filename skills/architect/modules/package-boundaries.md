# Boundaries between packages

For a TypeScript repo with several packages, on request. It makes every package usable only through its entry points, and has a tool enforce it.

## The shape

```
src/packages/
  <name>/
    index.ts     an entry point: import this from outside
    client.ts    another entry point; a package may have several
    lib/         implementation, private
    tests/       tests and fixtures, private
```

The public surface is the files at the package root. Anything in any subfolder is private. Prefer a few small entry points to one barrel file that re-exports a whole subtree. Packages are flat: one package does not contain another.

`../scripts/dependency-cruiser.config.cjs` has five rules, all errors:

1. Code outside the packages imports only entry points.
2. A package imports another package only through its entry points. Its own files import each other freely.
3. Tests import entry points and their own `tests/` fixtures, never a subfolder's internals, not even their own package's.
4. Nothing but tests imports from a `tests/` folder.
5. No dependency cycles.

Which packages may depend on which is a separate question. The config leaves a commented place for those rules.

## Steps

1. **Detect.** The package manager, from the lockfile. The packages root: `src/packages` if `src/` exists, else `packages`; confirm it if the repo has another convention. An existing `.dependency-cruiser.*`: merge the rules into it and say what you added. Do not overwrite it.
2. **Ask before installing** `dependency-cruiser` as a dev dependency.
3. **Copy the config** to `.dependency-cruiser.cjs` at the repo root and set `PACKAGES_ROOT`. Nothing else needs editing. Keep the `$1` back-references: they are what lets a package reach its own internals. Use `.cjs` so it works in a `"type": "module"` repo.
4. **Wire it in.** Add a script that runs `depcruise <packages root>` and put it in the command that already runs the type check. Do not touch `tsconfig` or add path aliases.
5. **Prove the rules bite.** Run the check: it passes. Add a deep import to one test, such as `import { thing } from "../lib/impl"`, and run it again: it must fail with `tests-through-entrypoints`. Revert and run a third time: it passes. If the second run does not fail, the rules are not wired, and the work is not done.

Existing violations are reported, not fixed in the same pass, unless the user asked for that.

---
Adapted from `setup-ts-deep-modules` (mattpocock/skills, MIT); `scripts/dependency-cruiser.config.cjs` is its config, unchanged. The example package it commits and the edit to the agent instructions are removed, and the install waits for permission. See `../THIRD_PARTY.md`.
