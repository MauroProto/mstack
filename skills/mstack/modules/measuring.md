# Compare outcomes

Before you run anything, write the difference that would change the decision ("I switch only if p50 improves by more than 10%") and the sentence you expect to publish. Read the harness: what it times, what it counts, what it ignores. Check the load of the machine.

## Performance

1. **Name the limiter.** Profile in a run you do not report (`node --cpu-prof`, `py-spy`, `perf`, `pidstat`). Watch the load generator too: if it saturates first, you measured the load generator.
2. **Tune every side** as production runs it: release build, flags, batching, pools, caches as warm as production sees them. If one side runs on defaults, you compared configurations.
3. **Do the arithmetic.** Removing a piece that takes 10% of the run makes it at most 11% faster. A result past a limit measured a cache, a no-op or a bug.
4. **Count errors.** Rejections are often fast. Check that outputs are correct, not only present.
5. **Repeat.** At least 5 runs per side, alternating A, B, A, B. Report the median of the paired differences with its range. If the range includes zero, there is no measurable difference.
6. **Measure the path a user waits for,** with real data sizes and concurrency.
7. **Confirm that the work ran:** a generator nobody iterates, a promise nobody awaits, a result the JIT discards.

For a ballpark the user asked for, one run is enough. Check 4 and 7, and say it is one run.

## Scores, models and skills

- Read a sample of the runs. One that errored, refused or was cut short is neither right nor wrong. Count it apart.
- A gap smaller than the spread between seeds is no gap.
- Before you compare with a published score, match the variant of the metric (`acc` against `acc_norm`), the model revision, the shots and the sample count. If one is unknown, the comparison stays open.
- **Does a skill or a prompt help?** Fix the cases first: 5 to 20 it is meant for, each with a scripted check, and 2 to 5 it should not change. Run each one with and without it, in fresh sessions and on a reset copy, with the same prompt and model. One case of difference in a small set is noise. A control that now fails is a regression. Record which files were read, apart from the outcome. Loading a skill proves nothing, and a smaller file is not a faster run.

Ask before paid runs.

## Report

The verdict first: faster, slower, no measurable difference, or inconclusive. For example: "p50 41 ms → 33 ms, median of 7 runs per side, range 32 to 35 ms after, bound by JSON parsing on one core." Call it inconclusive when you cannot name the limiter, when one side ran untuned, or when you could not check 4 and 7.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
