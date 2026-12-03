---
name: inference-serving
description: Serve an LLM on your own GPUs. Choose the engine, run vLLM in Docker or Kubernetes, size the weights and the KV cache, map a symptom to a flag, decide who may reach the endpoint, and benchmark with the standard metrics.
---

# Serving a model

| When | Read |
|---|---|
| Choosing an engine, deploying, a symptom to fix, exposing the endpoint | `references/serving-runbooks.md` |
| Measuring throughput and latency | `references/serving-bench.md` |
| Whether it fits: the weights plus the KV cache for a context length and a batch | `toolkit/README.md`, then `toolkit/scripts/vram_kv_calc.py` |

- The calculator uses only the Python standard library and no network.
- Bind the server to localhost or to a service inside the cluster until the user decides who may reach it.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
