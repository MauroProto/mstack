# Investigating a complex failure

Use only the sections that address the uncertainty. For a diagnosis, keep the project read-only. Work on copies or isolated test data when an experiment needs writes.

## Make the symptom observable

Choose a failing test, a CLI fixture, a local request, a browser interaction or an isolated replay. Assert the exact symptom, including saved state when relevant. Reduce the input and setup until you know which condition is necessary. Pin clocks, seeds and external responses where useful.

- For production-only evidence, correlate an authorized, redacted trace by request ID and time. Bound the search by the last correct and first incorrect event. Reproduce locally when possible.
- For a CI failure, identify the revision the runner actually tested. Compare the same check on the base and change in isolation, preserving local work. A merge build can differ from the branch head.
- For a regression in a measurable quantity, establish a baseline with `../modules/measuring.md` before narrowing the change range.
- When only a person can observe the issue, use `../scripts/hitl-loop.template.sh` as a last resort. If reproduction remains blocked, state the exact missing observation and what you tried.

## Choose a test that separates explanations

Compare with a working path. Pick a prediction that would change your diagnosis and vary one input at a time.

| Suspected cause | Distinguishing observation |
|---|---|
| Wrong build or stale process | Record the loaded path, revision and process that handled the request. |
| Wrong input or stale cache | Inspect the value at the boundary and compare it to the source. |
| Order dependence | Run alone, reverse the order or bisect the list of preceding tests. |
| Shared state | Give each actor an isolated file, record or port. Trace each read and write. |
| Timing | Vary scheduling in a controlled test. Compare rates over equivalent trials. |
| Dependency change | Reproduce with the installed and previously working versions in isolation. |

When a failure crosses components, trace the same operation at the entry and exit of each boundary. Follow the earliest discrepancy. Prefer existing traces, assertions or a debugger. Tag temporary probes for cleanup. A probe that changes the failure rate can itself perturb timing.

## Verify the repair

Test the real error condition before and after. Rerun the original flow after removing temporary instrumentation. A retry, a delay or a swallowed exception can hide the symptom. Check that the invalid transition is prevented or handled as the contract requires.

For flaky cases, count failures and trials on each revision under comparable conditions. If independent runs have a stable baseline failure probability p, an unchanged fault can pass N times with probability (1 − p)^N. Roughly 3 / p clean runs make that outcome unlikely. For 4 failures in 20 trials, that is about 15 runs. Correlated runs, a noisy baseline or too few observations limit the conclusion.

---
Adapted from the debugging sources listed for `modules/debugging.md` in `../THIRD_PARTY.md`. The deeper checks are separated for targeted use.
