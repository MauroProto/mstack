# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `backtesting-configuration/` | `skills/backtesting-configuration`, [skforecast/skforecast](https://github.com/skforecast/skforecast) | `99b846b3dcb6`, 2026-11-20 | BSD-3-Clause | 1 | `SKILL.md` is renamed `GUIDE.md`. The pointers to skforecast skills that are not copied are removed. A warning is added: with overlapping folds the aggregate metric describes the first steps, not the whole horizon. |
| `analyze-memory-snapshot/` | `skills/analyze-memory-snapshot`, [meta-pytorch/skills](https://github.com/meta-pytorch/skills) | `15ea40020f7a`, 2026-07-07 | BSD-3-Clause | 2 | `SKILL.md` is renamed `GUIDE.md`. The script opens a pickle only when `TRUST_SNAPSHOT_PICKLE=1` is set, because loading a pickle runs the code inside it; the two commands of the guide set it. The `evals/` folder is not copied. |
| `trl-training/` | `skills/trl-training`, [huggingface/trl](https://github.com/huggingface/trl) | `51516aa3a8d8`, 2026-11-30 | Apache-2.0 | 1 | `SKILL.md` is renamed `GUIDE.md`. A paragraph is added on which tokens enter the SFT loss by default. |
| `inference-serving/` | `agent-skills/omh-inference-serving`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here. |

## Copyright notices

- skforecast/skforecast: Copyright (c) 2021-present, Joaquín Amat Rodrigo and Javier Escobar Ortiz. `licenses/BSD-3-Clause-skforecast-skforecast.txt`
- meta-pytorch/skills: Copyright (c) 2025, Meta Platforms, Inc. and affiliates. `licenses/BSD-3-Clause-meta-pytorch-skills.txt`
- huggingface/trl: Copyright 2020-2026 The HuggingFace Team. `licenses/Apache-2.0-huggingface-trl.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
