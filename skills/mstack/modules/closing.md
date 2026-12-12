# Closing and code review

**Quick check.** For a local, low-risk change, rule 6 is enough. Compare the diff with the request, exercise the changed behavior and say what passed or remains unverified. For a label change, inspect the actual label in context. Stop there unless the check reveals wider effects.

**Full review.** Use the checks below for a requested code review or when a change could affect authentication, permissions, money, stored data, a published contract or concurrent work. A one-line permission change qualifies. If the impact is uncertain or recovery is difficult, use this path too. For feedback on your work, start at “When you receive a review” and check the affected behavior.

Match the checks to the risk. In a review or audit, report findings without editing unless the user also requested fixes.

## Check the real thing

Run the feature on the revision under review. For a deployment, confirm its commit. Check the actual output or saved value. A build, a running server, cached output or an earlier report alone cannot establish behavior. If a check fails, verify the way you observed the result too.

Find the checks in CI, then the task runner, package manifest and README. Prefer the command CI runs. Keep the check reproducible. If you cannot run it against this change, explain what blocked it.

For a user flow, decide what success looks like before opening the app. Use isolated test data. Note what the probes will create and how to restore it. Choose probes that could expose a false success.

- Save two different values, reload and read back the second one.
- Retry an interrupted action and check for duplicate effects.
- Try empty and invalid inputs. Confirm the stored state as well as the message.

Clean up only the test state you created. Record the cleanup command and any leftovers.

## Compare against the request

Reread the request. Identify missing, partial, incorrect and unrequested changes. Point to the requirement and the relevant diff. For a long spec, map each requirement ID to the work and the check that would catch a regression. Flag gaps.

Pair each claim with direct evidence. For a fix or a visible change, run the same check before and after and keep both results. Separate verified, partial and unverified outcomes. For a sample, state how you selected it and what it leaves out.

## What the diff adds

For new helpers, types, fields, flags and caches, search for callers, existing equivalents and duplicates. Check where the code belongs and who owns each fact. Record the search and cite both locations for competing sources of truth. Check external callers before judging an exported API unused.

- **Errors.** Force distinct failures. An unavailable database must stay distinguishable from a missing record.
- **Fallbacks.** Check rejected promises, log-only errors, defaults and catches. Distinguish safe recovery, visible degradation, hidden failure and data loss. Reproduce the underlying error in isolation.
- **Generated files.** Confirm ownership in the contribution guide, build configuration, lockfile or CI. Change the source and regenerate when authorized. A filename alone is weak evidence.
- **CI and scripts.** Exercise a failure. Check which steps stop under `set -e` or `pipefail`, whether an optional step blocks required work and whether the exit status matches the result.

## Cheap roads to green

Compare the diff with its base for five ways a check can pass without a fix. Explain any relaxation. Correct unjustified shortcuts only in your own authorized work.

1. **A threshold moved.** A budget lowered, a severity dropped, a check removed from a stage.
2. **A test got easier.** `.skip` added, a test deleted, assertions removed from a test that stayed.
3. **A checker was silenced.** A new `@ts-ignore`, `eslint-disable`, `# noqa`, `# type: ignore`, `istanbul ignore`, `Stryker disable`, `nosemgrep`, or `gitleaks:allow`.
4. **Work is unfinished.** A stub that throws, an empty `catch`, a `TODO` where the implementation should be.
5. **An exception appeared.** A new allowlist entry or exemption that nobody discussed.

## A finding needs a case

When the review turns up a problem, state the concrete case: this input or this situation leads to this wrong result. No case, no finding. For anything about scale, name the load you assumed, one person running a script or many users at once, and judge against that load.

Drop a candidate when the behavior is intended (a spec, a doc, a test, or a comment says so), when its trigger needs a privilege or a precondition nobody in the threat model has, or when it can only go wrong in theory.

Ask one more question of each behavior the change alters: if it broke tomorrow, would a test go red? Name the smallest regression a caller would see, such as an inverted branch, a dropped default, or a missing field, and read the test that should catch it. A test counts only when it runs in the normal check and an assertion reads the changed value. A skipped test, a snapshot alone, or an assertion that a mock was called does not count.

## Reviewing someone else's change

- Confirm the revision and any uncommitted changes in scope. If unrelated edits affect a check, isolate the check or report the limitation. Preserve the working tree.
- Compare with the base. Report a defect that was already there separately from a regression that the change introduces.
- In someone else's change, report any shortcuts and leave the code alone.
- No findings is a valid result. Say what you checked.

## When you receive a review

Treat reviewer comments as claims to check. Follow the user’s instructions on scope and whether to edit.

1. Read the whole review. Resolve ambiguity from the project first. Continue independent work while waiting on a real decision.
2. Check each item against the code. Is it correct for this codebase and this version? Does the change break a caller? Is there a recorded reason for the current code?
3. If the item is right, apply the requested fix or report it in a read-only review.
4. If it is wrong, or it asks for something that no code uses, say so with the evidence: the line, the test, the search that found no caller. If you cannot check it, say what you would need.
5. For requested fixes, handle blockers first and verify each change.
6. When a comment contradicts the user's decision, keep that decision and flag the conflict. Ask if the choice remains open.

If new evidence changes your judgment, explain why. When asked to reply on a pull request, answer each inline comment in its own thread.

## Reporting a full review

Lead with findings and their consequences, or state that none were found in the scope reviewed. Close with a short account of the evidence.

- Distinguish what you read fully, sampled or left out.
- Give the commands you ran and the results.
- Identify what you could not verify and why.

---
Adapted from the `prove-it-works` principle (pstack, MIT), `constraint-driven-development` (addyosmani/agent-skills, MIT), `ponytail-audit` (DietrichGebert/ponytail, MIT), `code-review` (mattpocock/skills, MIT), and `find-bugs` (getsentry/skills, Apache-2.0; the audit list is reworded here). The steps for answering a review are adapted from `receiving-code-review` (obra/superpowers, MIT), and the checks for someone else's change from `code-review-and-quality` (addyosmani/agent-skills, MIT). The checks on what a diff adds, on testing the branch's code, and on review scope and samples are adapted, with permission, from the `review`, `install-qa`, and `migrate` skills of Factory's Droid CLI. The probes for fake success are adapted from `behavior-validator` (openclaw/agent-skills, MIT). The kinds of fallback, the generated files, the requirement map, the drop rule, the question of whether a test would go red, the order of the commands to trust, and the cleanup after probes are adapted from `omh-failure-signal-audit`, `omh-verification-gate`, `omh-code-review`, `omh-codebase-onboarding`, and `ulw-qa` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
