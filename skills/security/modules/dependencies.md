# Dependencies

For a scanner alert, an advisory, or a question about a package. Assessment is read-only: read lockfiles and manifests, and do not run the package manager or project scripts. Edit only when the user asks for the upgrade.

## An alert

1. **Trace each copy.** From the lockfiles: which parent pulls it in, the resolved version, where it comes from, and its scope (run time, build, optional, one platform). Name each lockfile you read, and each one you could not.
2. **Check the affected range** against every copy, and against the replacement. A distribution may have backported the fix: a verified backport means not affected.
3. **Say what fixes it:** a lockfile refresh, a direct upgrade, or an upgrade of the parent. Name what blocks it.
4. **Is the vulnerable code reached?** Trace it like any other finding (`verify-finding.md`). A package that is present is not a path.

Separate a fix in the checkout from a fix that is deployed. A mitigation leaves exposure: say what remains. When evidence is missing, the alert stays open, and you say what would close it. Dismissing an alert is a human's decision. A report of malware in a package is an incident, not an upgrade: see `incidents.md`.

## New packages and new versions

- A dependency, or a version, published less than seven days ago gets looked at first. It is a reason to look, not a finding. If the registry does not answer or gives no date, write that you could not check. Do not invent the date.
- Follow the repo's own cooldown and exclusion rules when it has them.
- Before adding a package, check that the name is the one intended, who publishes it, and what its install scripts do.

## Install scripts

A package can run code at install time (`preinstall`, `install`, `postinstall`). The default differs by package manager and by version, so read the documentation for the version the repo pins.

| Manager | Default for a dependency's install scripts | Where the allowlist lives |
|---|---|---|
| npm | Run | `--ignore-scripts`, or `ignore-scripts=true` in `.npmrc` |
| pnpm 10 and later | Blocked | `onlyBuiltDependencies` |
| Yarn 2 and later | Run | `enableScripts: false` in `.yarnrc.yml`, then `dependenciesMeta` per package |
| Bun | Blocked | `trustedDependencies` in `package.json` |

A change that adds a package to one of those allowlists deserves the same look as new code.

## The license of a new dependency

Read the license from the package metadata and the repository's `LICENSE`, not from a badge in the README. Judge it against how the project is distributed:

| License | What it asks | Risk for closed distribution |
|---|---|---|
| MIT, BSD, Apache-2.0, ISC | Keep the notice. Apache-2.0 adds the NOTICE file and a patent grant | Low |
| MPL-2.0 | Modified files of the library stay open | Low to moderate |
| LGPL | The user must be able to relink | Moderate |
| GPL-2.0, GPL-3.0 | The combined work is distributed under the GPL | High when distributed |
| AGPL-3.0 | Use over a network counts as distribution | High for a hosted service |
| None, custom, or "non-commercial" | No grant by default | Ask a lawyer |

The verdict is fits, conflicts, or needs a lawyer. Anything past the stated terms is a legal question.

---
Adapted from `resolve-dependency-alert` (openai/codex-security, Apache-2.0), shortened and reworded, without the importers and the hand-off to other skills. The seven-day rule is adapted, with permission, from the `security-review` skill of Factory's Droid CLI. The table of install scripts is new. The license table is adapted from `references/event-containment-order.md` of `omh-security-event-response` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
