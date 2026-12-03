# Before you fine-tune

For a request to fine-tune a model on the user's data, or to decide whether to. First ask what the untuned model and the best prompt score on held-out examples. Without that number there is no gap to close.

## Climb in order

Measure each step on a development split and stop at the first one that closes the gap:

| Step | Try | Stop when the failure was |
|---|---|---|
| 1 | A clearer instruction and an output schema | A requirement nobody stated |
| 2 | Examples in the prompt | Format or style that examples show |
| 3 | Retrieval over the source documents | Missing or stale knowledge |
| 4 | A larger or newer base model | Reasoning the current model lacks |
| 5 | Fine-tuning | None of the above, on a task stable enough to be worth a trained model |

Steps 1 to 4 end with "do not fine-tune" and the score that closed the gap. Knowledge that changes every week belongs in retrieval, not in weights. Tune prompts and retrieval on the development split; the held-out set only reports.

## Choose the method from the data you have

| Method | Data | Use when | Watch for |
|---|---|---|---|
| SFT | An input and the output you want | The target behavior can be written down | It copies the errors in the examples and narrows general ability; it breaks when the chat template or the stop tokens differ from serving |
| DPO | A chosen and a rejected output for the same input | Ranking good and bad is easier than writing good | It drifts from the reference model when the pairs are noisy or one-sided |
| RLVR | Inputs whose answer a program can check: tests, exact answers, a validator | Correctness can be checked and examples are scarce | Reward hacking: it passes the checker without solving the task |

When both kinds of data exist, SFT first and DPO after is the usual order. Training on a larger model's outputs is SFT on that teacher: name it, and check that its terms allow training on its outputs.

## The training data

1. Every source has a license or consent that allows training on it.
2. Remove duplicates, and examples that contradict each other.
3. Draw the development and held-out splits before training, from the same distribution as real traffic. `experiment-rigor.md` has the check for overlap.
4. Record the counts per source and per split.
5. Remove or mask personal data and credentials. A trained model can repeat what it saw.

Then compare the untuned model and each checkpoint on the same held-out set, with the same prompt and decoding settings, plus a set for the general abilities the task does not cover.

---
Adapted from `references/finetuning-method.md` of `omh-model-finetuning` (rlaope/oh-my-hermes, MIT): the ladder, the method table, and the data checklist, reworded and shortened. See `../THIRD_PARTY.md`.
