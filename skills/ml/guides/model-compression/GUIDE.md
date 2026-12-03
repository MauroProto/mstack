---
name: model-compression
description: Make a model smaller or cheaper through its weights. Size the target, choose the cheapest method, quantize with llm-compressor, llama.cpp GGUF, GPTQ, AWQ, bitsandbytes, or torchao, and prove the result on the user's task, not only on perplexity.
---

# Compressing a model

Read `references/compression-method.md`.

- Ask for the hardware, the memory budget, and the runtime that will load the result before you name a method.
- Score the uncompressed model on held-out examples of the task first, and the compressed one on the same examples. `modules/experiment-rigor.md` applies.
- The commands carry a date. Check each flag against the installed version.

## About this copy

The references come from oh-my-hermes, where one process writes the plan and another runs it. Read "the executor" and "the operator" as whoever runs the command: you, inside what the user asked, or the user. A sentence that says OMH runs nothing describes that project, not you. A name that starts with `omh-` is another skill of that project and is not copied. A record named like `something/v1` is that project's format: keep what it records, not the format.
