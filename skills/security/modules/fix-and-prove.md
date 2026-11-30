# Fixing a vulnerability and proving the fix

When the user asked for the fix. If the code is already safe, prove that and change nothing.

## Before editing

Read the affected code, its direct callers, the helpers nearby, and the existing tests. Establish:

- the input the attacker controls and the path to the sink, or the control that fails;
- the invariant, and the narrowest shared place to enforce it;
- the legitimate behavior, the errors, and the compatibility that must stay;
- how the repo already validates and handles errors in similar code.

The finding is a problem of data flow and boundary, not of the one input in the report. Check equivalent encodings, parser forms, aliases, other callers, other sinks, and every copy of the sensitive state.

## The test comes first

Write one test that sends the attack through the affected boundary.

1. It **fails on the base** because the security property does not hold. A failure from an import error, a missing fixture, or a typo proves nothing: print a marker just before the assertion, and confirm that the failing run reached it.
2. It **passes with the patch**.
3. One legitimate request through the same path passes before and after.

When the base cannot be run, say that the proof is static and name what was not run.

## The patch

Make the smallest change at the shared boundary, using the repo's own helpers. Do not widen it into cleanup, redesign, or sibling findings.

Then attack your patch. Read every direct caller of each helper you changed and both outcomes of each condition you changed. Look for one sibling path, encoding, or copy that still reaches the sink, and for one ordinary input that the patch now rejects. Try one other class of malicious input.

Never weaken authentication, authorization, tenant isolation, input validation, sandboxing, or logging to make a test pass.

## Verifying someone else's fix

- Follow the code if it moved. A missing file, a deleted line, or a renamed function is not proof.
- A closed ticket, unrelated green tests, and a scanner that no longer reports it are not proof.
- Verdicts: fixed, still vulnerable, or inconclusive, naming what was missing.

Report each command you ran and its result. If a required check could not run, the result is blocked, with the step that failed.

---
Adapted from `fix-finding`, `verify-fix`, and their verification standard (openai/codex-security, Apache-2.0). Shortened and reworded; the workbench stages, the AWS blocks, and the delegated reviewers are removed. The marker before the assertion and the static-scope statement are new. See `../THIRD_PARTY.md`.
