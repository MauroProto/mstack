# What could break?

Start with the changed behavior, its callers and the assumption that makes it safe. For a risk, give a concrete input, the affected user, the failure and the check that would catch it. Use just the relevant section.

## Cleanup and contracts

- Preserve public names, stored formats, defaults, error behavior, ordering and side effects. Check exports, dynamic use and older clients before removing apparently unused code. Retain compatibility with formats still in circulation.
- Preserve unrelated edits. Scope cleanup to the named files or requested diff. Remove duplication, forwarding and obvious narration where it helps. Preserve rationale, units, required directives, license notices and partner constraints.
- Parse external data into validated domain values at the input boundary. A static type cannot exclude invalid network, JSON or legacy inputs. Preserve runtime checks until actual callers prove them redundant. Derive internal types from schemas and group dependent fields in variants that prevent invalid states.
- Move internal callers together when they ship together. Compare behavior before and after, including empty, invalid and legacy inputs.

## Schema and upgrades

For mixed versions, add compatible storage, coordinate writes, backfill in restartable batches, compare results, switch readers, then retire the old format after all consumers migrate. Check locks and recovery on a copy. Recreating a column cannot restore its data.

Check versioned release notes against real call sites and implicit defaults. Regenerate the lockfile with the project's package manager. Inspect indirect changes and license terms. Isolate unrelated upgrades.

Report severity separately from likelihood. Name the callers tested, significant gaps, confidence and recovery limits. A passing test reduces uncertainty about the case it covers.

---
Adapted from pstack (MIT), Vercel UI and OpenAI Codex Security (Apache-2.0), addyosmani/agent-skills and oh-my-hermes (MIT), and Factory's simplify with permission. Shortened for mstack 0.5.0. See `../THIRD_PARTY.md`.
