# Tests

For writing or changing a test, and for fixing a bug that has a cheap, clear test path.

## What a test has to do

A test is a claim about what a user of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems. Judge each test against two imagined edits:

- **Break the behavior**: a wrong value, a skipped effect, a doubled effect. If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest. Take the expected value from the requirement, a worked example, or a known-good literal. Assert the error type that callers branch on, not the message.

Before you add or change a test, answer three questions:

1. Which concrete mistake fails this test, and what would that mistake cost a user or a maintainer?
2. Would an equivalent refactor, or a better valid result, also fail it?
3. Which existing test, type check, or other check already catches this mistake? Is the extra protection worth its run time and its maintenance?

A copy change, a mechanical edit, or a change that is already covered may need no new test.

## One owner per contract

- Each contract has one test that owns it, at the strongest boundary where the behavior can be observed. A test at another layer earns its place only with a risk the owner cannot see, such as transport or lifecycle.
- Cover a regression once, in the test that owns the contract. Do not replay it at every layer the bug crossed.
- Slow or static is not a reason to delete. Keep a test that guards an independent contract: a public API, a config format, a migration, stored data, a security rule, a default. A check that reads source has to survive a rename of identifiers.
- A test that already fails on the base branch may have found a bug. Find out before you delete it.

## Bug fix: red before the fix

1. State the intended behavior, the current behavior, and the smallest reproduction.
2. Pick the narrowest kind of check already used for that code path.
3. Write the smallest test that would have caught the bug.
4. Run it before the fix and confirm that it fails for the intended reason. If it passes, or fails for another reason, correct the test first.
5. Make the smallest production change that satisfies the intended behavior.
6. Run the test again and confirm that it passes.

When a test would need broad harness setup, brittle mocks, slow end-to-end infrastructure, or production-only state, skip it and use the closest executable check: a targeted script, a reproduction command, a browser run, a log assertion. No new test is better than a test that exercises mocks, mirrors the implementation, or depends on timing.

Keep existing assertions as strong as they are, unless the expected behavior changed and you can say why.

## Mocks, test-only code, and waiting

- Before you mock a method, find out which of its side effects the test depends on. Mock below them: the slow or external call, not the method the test is about. If you are not sure, run the test against the real implementation first.
- A mocked response carries every field the real response has. A partial mock passes until the code reads a field you left out.
- Do not add a method, an export, or a flag to production code that only tests use. Put the helper in the test utilities.
- Do not wait a fixed time for something asynchronous. Wait for the condition itself: poll it, with a timeout that fails with a message naming the condition. A fixed wait is right only when the test is about timing, such as a debounce or a tick interval. Then say in a comment where the number comes from.

## New code: one public behavior per cycle

Work in vertical slices. Write one test for one behavior through the public interface, then only the code that passes it, then the next test. Each cycle uses what the last one taught you. Tests written all at once, before any implementation, check the shape you imagined and not the behavior.

Refactor after the slice is green, not inside the cycle.

## Report

Name the test or check that failed before the fix and the failure it produced. Name the run that passed after the fix and anything nearby that you validated. If you could not show a failing run first, say why and name the check you used instead.

---
Adapted from `tdd` and the `test-behavior-not-implementation` principle (pstack, MIT), `tdd` (mattpocock/skills, MIT), and `test-value` (tt-a1i/archify, MIT). The section on mocks, test-only code, and waiting is adapted from `test-driven-development` and `systematic-debugging` (obra/superpowers, MIT). The section on one owner per contract is adapted from `test-audit` (openclaw/openclaw, MIT). See `../THIRD_PARTY.md`.
