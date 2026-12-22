# Third-party sources

The modules below adapt text from the project named in each row. Each row gives the commit that was read, its date, the license, and what was taken. Most of `modules/experiment-rigor.md` was written for mstack. The copied guides have their own list in `guides/THIRD_PARTY.md`.

| File | Source | Commit, date | License | What was taken, and what changed |
|---|---|---|---|---|
| `modules/before-finetuning.md` | `omh-model-finetuning`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/finetuning-method.md`: the ladder before fine-tuning, the method table, and the data checklist, reworded and shortened. |
| `modules/experiment-rigor.md` | `data-rigor-and-leakage`, [mxslr/mlcraft](https://github.com/mxslr/mlcraft) | `4bf513077317`, 2026-07-09 | MIT | The official split of a benchmark, thresholds chosen on test, the group splitters, copies across splits, and the table instead of folders, reworded. The copied guide it replaces is removed. |
| `modules/table-analysis.md` | `omh-data-analysis`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The quality bar of `SKILL.md`: load with code, every number from an output, n and effect and interval, the segments looked at, and association is not cause, reworded. |

## Copyright notices

- mxslr/mlcraft: Copyright (c) 2026 mxslr. `licenses/MIT-mxslr-mlcraft.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`

## Not copied


These are named so that you can tell the user they exist. Install one only when the user asks.

- `yolo-training` (ultralytics/skills) is AGPL-3.0.
- `tidymodels` (tidymodels/skills) has no license file at the commit that was read.
- `data-designer` (NVIDIA-NeMo/DataDesigner) belongs to a library that collects telemetry by default. `NEMO_TELEMETRY_ENABLED=false` turns it off.
- `scikit-learn` (K-Dense-AI/scientific-agent-skills) is a general tutorial. For scikit-learn 1.8 and later, `penalty` in `LogisticRegression` is deprecated in favor of `l1_ratio`.
- `nemo-mbridge-recipe-recommender` ships inside NVIDIA-NeMo/Megatron-Bridge and works only in a checkout of it.
- `agent-driven-training` (modal-labs/modal-dojo) runs training on Modal. Its six diagnosis references are copied here as `debug-rl-training`.
- `wandb-autoresearch` (wandb/skills) needs another skill of that repository and a W&B Launch queue.
- `optuna-mcp` (optuna/optuna-mcp) is an MCP server for hyperparameter search, not a skill.

Each folder under `guides/` is a skill that someone else wrote, copied at the commit named in `guides/THIRD_PARTY.md`.

## Removed from the pack

Taken out on 2026-12-22. Each one serves a single product, or its maker keeps it as a plugin. Install it from its source: `huggingface-trackio` ([huggingface/skills](https://github.com/huggingface/skills)), `reading-logs` ([meridianlabs-ai/inspect-skills](https://github.com/meridianlabs-ai/inspect-skills)). `data-rigor-and-leakage` ([mxslr/mlcraft](https://github.com/mxslr/mlcraft)) is now part of `modules/experiment-rigor.md`.
