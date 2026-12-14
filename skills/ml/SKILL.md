---
name: ml
description: Data analysis, splits, statistical tests, ML evaluation and leakage, training, fine-tuning, logs, GPU memory, compression and serving.
---

# ml

- Table, CSV, trends → `modules/table-analysis.md`.
- Model comparison or reporting training results → `modules/experiment-rigor.md`.
- Suspicious score or split → `guides/data-rigor-and-leakage/GUIDE.md`.
- Tests, effects or power → `guides/statistical-analysis/GUIDE.md`.
- Bayesian models → `guides/pymc-modeling/GUIDE.md`. Posterior diagnostics → `guides/arviz-diagnostics/GUIDE.md`.
- Forecast validation → `guides/backtesting-configuration/GUIDE.md`.
- Training decision → `modules/before-finetuning.md`. TRL → `guides/trl-training/GUIDE.md`. Apple LoRA → `guides/mlx-lm-lora/GUIDE.md`.
- Embeddings → `guides/train-sentence-transformers/GUIDE.md`. RL failures → `guides/debug-rl-training/GUIDE.md`.
- CUDA → `guides/analyze-memory-snapshot/GUIDE.md`. Never load untrusted pickles. Only trust snapshots produced on this machine.
- Logging → `guides/huggingface-trackio/GUIDE.md`. Inspect AI → `guides/reading-logs/GUIDE.md`.
- Quantization → `guides/model-compression/GUIDE.md`. GPU serving → `guides/inference-serving/GUIDE.md`.

Check installed versions. Default to local logs and private endpoints. Obtain authorization before installs, paid jobs, reruns, uploads, tracking or public dashboards.
