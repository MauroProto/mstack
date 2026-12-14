# Compare outcomes

Decide what would change the decision before measuring. Record the baseline, workload, versions, environment, unit, metric and meaningful difference. Inspect the harness for skipped work, warmed caches, different settings or fast failures. Verify correctness first.

**Performance.** Measure the path the user waits for. Match concurrency and data volume. Warm both sides equally, interleave repeated runs and report paired differences, spread, bottleneck and failure counts. A faster helper can only save the time it previously consumed. Treat a gap inside normal variation as inconclusive.

**Models and skills.** Freeze representative cases, negative controls, independent scoring and model settings. Use fresh copies and sessions. Compare no skill, the existing version and the candidate. Record actual reads separately from outcomes. To attribute an effect, vary only that module. Repeat noisy cases and report regressions, failures, exclusions and score denominators. Check grading against human examples. Keep input, cached input, output, time and quality separate. Never call a smaller file a runtime speedup. Obtain approval before paid runs.

---
Adapted from `benchmark-checklist` and `principle-explain-the-number` (pstack, MIT). The comparison with a published number and the measurement of a skill with and without it are adapted from `omh-repro-audit` and `omh-skill-eval` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
