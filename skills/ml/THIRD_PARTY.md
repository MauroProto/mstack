# Third-party sources

The modules below adapt text from the project named in each row. Each row gives the commit that was read, its date, the license, and what was taken. Most of `modules/experiment-rigor.md` was written for mstack. The copied guides have their own list in `guides/THIRD_PARTY.md`.

| File | Source | Commit, date | License | What was taken, and what changed |
|---|---|---|---|---|
| `modules/before-finetuning.md` | `omh-model-finetuning`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/finetuning-method.md`: the ladder before fine-tuning, the method table, and the data checklist, reworded and shortened. |
| `modules/experiment-rigor.md` | `data-rigor-and-leakage`, [mxslr/mlcraft](https://github.com/mxslr/mlcraft) | `4bf513077317`, 2026-07-09 | MIT | The official split of a benchmark, thresholds chosen on test, the group splitters, copies across splits, and the table instead of folders, reworded. The copied guide it replaces is removed. |
| `modules/table-analysis.md` | `omh-data-analysis`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The quality bar of `SKILL.md`: load with code, every number from an output, n and effect and interval, the segments looked at, and association is not cause, reworded. |
| `modules/training-run.md` | `huggingface-trackio`, [huggingface/skills](https://github.com/huggingface/skills) | `aafb3adfb809`, 2026-11-26 | Apache-2.0 | From `SKILL.md`, `references/alerts.md` and `references/logging_metrics.md`: alerts inside the loop, the conditions to watch, and where the data is stored, reworded for any tracker. The check compares windows instead of fixed limits and also catches infinity. |
| `modules/training-run.md` | `agent-driven-training`, [modal-labs/modal-dojo](https://github.com/modal-labs/modal-dojo) | `e161a42e78b9`, 2026-11-25 | MIT | The one-step proof, the smoke test, the cases for a reward, and the rules for stopping and relaunching, reworded without the Modal commands. |

## Copyright notices

- huggingface/skills: the license file names no holder. `licenses/Apache-2.0-huggingface-skills.txt`
- modal-labs/modal-dojo: Copyright (c) 2025 Modal Labs. `licenses/MIT-modal-labs-modal-dojo.txt`
- mxslr/mlcraft: Copyright (c) 2026 mxslr. `licenses/MIT-mxslr-mlcraft.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`

`modules/training-run.md` is adapted from an Apache-2.0 source and modified. Its last line says so, and the table says what changed.

## Not copied

These are named so that you can tell the user they exist. Install one only when the user asks.

- `yolo-training` (ultralytics/skills) is AGPL-3.0.
- `tidymodels` (tidymodels/skills) has no license file at the commit that was read.
- `data-designer` (NVIDIA-NeMo/DataDesigner) belongs to a library that collects telemetry by default. `NEMO_TELEMETRY_ENABLED=false` turns it off.
- `scikit-learn` (K-Dense-AI/scientific-agent-skills) is a general tutorial. For scikit-learn 1.8 and later, `penalty` in `LogisticRegression` is deprecated in favor of `l1_ratio`.
- `nemo-mbridge-recipe-recommender` ships inside NVIDIA-NeMo/Megatron-Bridge and works only in a checkout of it.
- `agent-driven-training` (modal-labs/modal-dojo) runs training on Modal.
- `wandb-autoresearch` (wandb/skills) needs another skill of that repository and a W&B Launch queue.
- `optuna-mcp` (optuna/optuna-mcp) is an MCP server for hyperparameter search, not a skill. Version 0.2.0 does not start with `mcp` 2.x, which its dependencies allow: pin `mcp<2`.

Each folder under `guides/` is a skill that someone else wrote, copied at the commit named in `guides/THIRD_PARTY.md`.

## Removed from the pack

Taken out on 2026-12-24, after a review of every module and guide. Each one repeats what current models already do, was out of date, clashed with another file, or saw no use. Install a guide from its source: `arviz-diagnostics` and `pymc-modeling` ([pymc-labs/pymc-modeling](https://github.com/pymc-labs/pymc-modeling)); `debug-rl-training` ([modal-labs/modal-dojo](https://github.com/modal-labs/modal-dojo)); `mlx-lm-lora` ([ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)); `model-compression` ([rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes)); `statistical-analysis` ([K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)); `train-sentence-transformers` ([huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers)).

Taken out on 2026-12-22. Each one serves a single product, or its maker keeps it as a plugin. Install it from its source: `huggingface-trackio` ([huggingface/skills](https://github.com/huggingface/skills)), whose general advice is now in `modules/training-run.md`, and `reading-logs` ([meridianlabs-ai/inspect-skills](https://github.com/meridianlabs-ai/inspect-skills)). `data-rigor-and-leakage` ([mxslr/mlcraft](https://github.com/mxslr/mlcraft)) is now part of `modules/experiment-rigor.md`.
