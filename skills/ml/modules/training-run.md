# While a model trains

For launching, watching or stopping a training run. `experiment-rigor.md` decides whether the result is credible; this file keeps a broken run from using the whole budget.

## Before the full run

1. Agree on the metric and its direction, the maximum steps, trials or cost, and what stops the run early. A yes to a smoke test is not a yes to the full run.
2. Score the untrained model or the baseline with the same evaluator.
3. Run one step, then about ten, with the real code, data and hardware. Save a checkpoint, load it in a new process and evaluate it.
4. Decode one batch and read it. For a language model, print the tokens that enter the loss.
5. Test a custom scorer or reward on a correct, a wrong, a malformed and an empty answer.

## Checks inside the loop

Print one line that starts with `ALERT` when a check fails, so that a log search finds it. Do not wait for the end of the run.

```python
import math
from statistics import median

def check(losses, window=50, rise=1.5, gain=0.001):
    """Positive losses so far, newest last. Returns (level, reason) or None."""
    if not math.isfinite(losses[-1]):
        return "ERROR", f"loss is {losses[-1]}"
    if len(losses) < 2 * window:
        return None
    before = median(losses[-2 * window : -window])
    now = median(losses[-window:])
    if now > rise * before:
        return "ERROR", f"loss rose from {before:.4g} to {now:.4g}"
    if now > (1 - gain) * before:
        return "WARN", f"no progress: {before:.4g} to {now:.4g}"
    return None
```

Check that the loss is finite at every step, and the rest once per window. The numbers are starting points: set them from the smoke test. A fixed limit such as `loss > 5` does not carry over to another model or loss.

| Signal | Do |
|---|---|
| The loss or gradient is NaN or infinite | Stop. Read the batch and the learning rate of that step |
| The loss rises across windows | Stop, and compare with the last good checkpoint |
| No progress | Look at validation and the schedule before stopping. A plateau can be expected |
| Training improves and validation gets worse | Keep the best checkpoint and look for overfitting or a changed data mix |
| No new step in several times the usual step time | Read the log and the process. Do not keep waiting |
| A metric is missing | It is unknown, not zero. A failed query is not a result |

One noisy point stops nothing except a non-finite value. Change one setting per relaunch, use a new run name, and keep the evidence of the old run.

## Where the metrics go

Write them to a local file or a local tracker, and name the tracker in the configuration. Some trainers turn on every tracker they find installed.

- Trackio stores runs in local SQLite, and `trackio list alerts --project <name> --json --since <time>` reads its alerts. With `space_id` it uploads, and a Space it creates is public unless `private=True`.
- Ultralytics uploads metrics and weights when `project=` is set and an API key is present. Leave `project` out to stay local.

Report the last step, the best checkpoint and its step, the baseline, the alerts, and why the run ended.

---
Adapted from Apache-2.0 sources and modified. See `../THIRD_PARTY.md`.
