# Measuring

For any performance number you produce or report: a before and after, a regression claim, a benchmark harness, or a choice between libraries or configs. Answer each question with evidence from a run, not with a guess about the code.

For a quick ballpark that the user asked for, one run is enough. Still check questions 4 and 7, and say that it is one run. A choice between options is never a ballpark.

## Before you run anything

- Decide which difference would change your decision, and write it down: "I switch only if p50 improves by more than 10%." A result inside that margin means keep what you have.
- Write the claim you expect to make, in the words you would ship: "export is 30% faster at p50 on the 60k-row dataset". The questions test that sentence.
- Read the measurement script. Note what it times, what it counts, and what it ignores.
- Check the load average with `uptime` and the core count with `nproc`, or `sysctl -n hw.ncpu` on macOS. If the machine is busy, find out what is running. If you cannot stop it, interleave the sides so both see the same noise, and say so in the report.

## The questions

1. **Why not double?** Name the limiter. Profile in a run you do not report, because profilers slow the work down. Use CPU per process (`top`, `pidstat`), a runtime profiler (`node --cpu-prof`, `py-spy`, `perf`), I/O wait, and syscall counts, then map the hot spot to source. Watch the load generator too: if it saturates first, you measured the load generator. If a change did not move the number, the limiter explains why.
2. **Was it tuned?** Run every side the way production runs it: release builds, production flags and environment, batching and transaction settings, connection pools, caches as warm or cold as production sees them, and the same versions and data. If one side runs on defaults, you compared configurations, not implementations. A limiter that is a setting, such as a commit per row, a debug build, or a missing index, means that side is untuned. Tune it and measure again before you pick a winner.
3. **Did it break limits?** Do the arithmetic. Compare bytes per second with disk and network bandwidth, and operations per second times the cost per operation with your cores. Compare the time saved with the time the changed piece took: removing a piece that takes 10% of the run makes the run at most about 11% faster. A result past a limit measured something other than the work: a cache, a no-op, or a bug.
4. **Did it error?** Count failures and non-success responses, and check that outputs are correct, not only present. Rejections are often fast. Timeouts and retries are slow. If the script does not count errors, add the count.
5. **Does it reproduce?** Run each side at least 5 times, alternating A, B, A, B, so warmup, lazy initialization, caches, and drift favor neither side. Pair each A run with the B run next to it, and report the median of the paired differences with its range or confidence interval. If that interval includes zero, there is no measurable difference.
6. **Does it matter?** Next to any micro result, measure the end-to-end path that a user waits on, with realistic data sizes and concurrency, and report the micro result as a share of the whole. A helper that takes 1% of a request makes the request at most 1% faster.
7. **Did it even happen?** Confirm that the work ran inside the timed region: the request reached the server, the rows were written, the bytes were read, and the code used the result. Generators that nobody iterates, promises that nobody awaits, results the JIT can discard, and timeouts all produce numbers for work that never happened.

## A number that is not a speed

For an eval score, a pass rate, or an accuracy figure, three more checks:

- **Did every run do the task?** Read a sample of the runs. A run that errored, refused, or was cut short is not a wrong answer and not a right one. Count those apart.
- **Does the gap hold?** Repeat with other seeds, and with other models when the claim is about more than one. A gap smaller than the spread between repeats is no gap.
- **Does the scenario matter?** Say which real decision the scenario stands for. A gain on a case nobody meets changes nothing.
- **Is it the same measurement as the number you compare with?** Before you compare with a published score, match the variant of the metric (for example `acc` against `acc_norm`), the model revision, the number of shots, and the number of samples, and cite the field the number came from. If any of these is unknown, the comparison stays open.

### Does a skill or a prompt help?

That a tool loads a skill says nothing about whether the answers get better. To measure it:

1. Fix the tasks before any run: 5 to 20 that the skill is meant for, each with a scripted check (a test, an exact value, a file that must exist, a grep that must match), and 2 to 5 that it should not change.
2. Run each task twice in fresh sessions, with the same prompt and model: once told to load the skill, once told not to. Reset the working copy between runs, and repeat each side when the check is noisy.
3. Report a table of passes over runs for each side, with the model, the date, and the version of the skill. A difference of one task on a small set is noise. A task the skill should not change that now fails is a regression: report it beside the gain.

Ask before you spend paid runs on this.

## Report

- Lead with the verdict: faster, slower, no measurable difference, or inconclusive.
- Give the number with its unit, the run count, the range, and the limiter. For example: "p50 41 ms → 33 ms, median of 7 runs per side, range 32 to 35 ms after, bound by JSON parsing on one core."
- Call the verdict inconclusive when you claim a difference and cannot name the limiter, when one side ran untuned, or when you could not check questions 4 and 7. Name the gap.
- Say whether the result clears the margin you wrote down before running.

---
Adapted from `benchmark-checklist` and `principle-explain-the-number` (pstack, MIT). The comparison with a published number and the measurement of a skill with and without it are adapted from `omh-repro-audit` and `omh-skill-eval` (rlaope/oh-my-hermes, MIT). See `../THIRD_PARTY.md`.
