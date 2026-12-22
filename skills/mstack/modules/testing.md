# Test the behavior

Judge a test by two imagined edits. **Break the behavior:** if it still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, or an assertion on data the test built itself. **Change only the internals:** if it fails, it is pinned to the implementation.

Take the expected value from the requirement, a worked example or a known literal. Assert the error type that callers branch on, not its message.

## Fixing a bug

1. Write the smallest test that would have caught it, with the kind of check that code path already uses.
2. Run it before the fix. It must fail for the intended reason. If it passes, or fails for another one, correct the test first.
3. Make the smallest fix and run it again, with the nearest case that should still pass.

Report both runs. If you could not show the failure first, say why and what you ran instead.

## What earns a place

- Each contract has one test that owns it, at the strongest boundary where the behavior shows. A second layer needs a risk the first cannot see. Do not replay a regression at every layer it crossed.
- Slow or static is not a reason to delete a test. Keep one that guards a public API, a config format, a migration, stored data, a security rule or a default.
- A test that already fails on the base may have found a bug. Find out before you delete it.
- Keep existing assertions as strong as they are unless the expected behavior changed.
- When a test would need brittle mocks or production-only state, use a script or a reproduction command. No test is better than one that exercises its own mocks.

## Mocks and waiting

- Find out which side effects the test depends on. Mock below them: the slow or external call, not the method the test is about.
- A mocked response carries every field the real one has. A partial mock passes until the code reads a field you left out.
- No method, export or flag in production code that only tests use.
- Wait for the condition, with a timeout whose message names it. A fixed wait is right only when timing is the contract.

For new code, write one test for one behavior, then the code that passes it, then the next. Tests written all at once check the shape you imagined.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
