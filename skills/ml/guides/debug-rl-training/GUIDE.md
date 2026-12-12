---
name: debug-rl-training
description: "Diagnose a reinforcement-learning fine-tune of a language model (GRPO and similar) from its symptom: flat reward, entropy collapse, log-probability drift, bad gradients, an evaluation gap, or async scaling that does not help."
---

# Debugging training with rewards

Six references, one per symptom. Read only the one that matches what you see. A missing or disabled metric is unknown, not zero.

| What you see | Read |
|---|---|
| Reward is flat or unexpectedly low | `references/debug-reward.md` |
| Entropy behaves unexpectedly, or performance collapses | `references/debug-entropy.md` |
| The log-probability difference between trainer and rollout grows | `references/debug-logprobs.md` |
| Gradients are tiny, spike, or become nonfinite | `references/debug-updates.md` |
| Training reward improves and evaluation does not | `references/debug-evaluation.md` |
| Async rollouts or more GPUs do not help | `references/debug-async.md` |

- The references come from one training stack. Metric and setting names such as `rollout_max_response_len` and `train/train_rollout_logprob_abs_diff` are that stack's names: find the equivalent in the framework in use before you act.
- "Trace" means the sampled generations of a run: the prompt the policy received, its response, the tool results, and the reward. Read a sample of them before you change a setting.
- A diagnosis does not authorize a relaunch. Ask before you start a paid run.
