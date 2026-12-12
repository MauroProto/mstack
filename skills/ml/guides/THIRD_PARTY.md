# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `data-rigor-and-leakage/` | `skills/data-rigor-and-leakage`, [mxslr/mlcraft](https://github.com/mxslr/mlcraft) | `4bf513077317`, 2026-07-09 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `backtesting-configuration/` | `skills/backtesting-configuration`, [skforecast/skforecast](https://github.com/skforecast/skforecast) | `99b846b3dcb6`, 2026-11-20 | BSD-3-Clause | 1 | `SKILL.md` is renamed `GUIDE.md`. The pointers to skforecast skills that are not copied are removed. |
| `statistical-analysis/` | `skills/statistical-analysis`, [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | `4c84072e38c3`, 2026-11-30 | MIT | 7 | `SKILL.md` is renamed `GUIDE.md`. The section that orders a citation of the publisher's paper and a download from arXiv is removed. The pointer to a `statsmodels` skill is removed. The script saves each plot to a file instead of calling `plt.show()`, which blocks a session with no display. |
| `pymc-modeling/` | `plugins/pymc-core/skills/pymc-modeling`, [pymc-labs/pymc-modeling](https://github.com/pymc-labs/pymc-modeling) | `50fcfd015a98`, 2026-11-29 | MIT | 19 | `SKILL.md` is renamed `GUIDE.md`. The links to the `pymc-extras` skill, which is not copied, are replaced with plain text. |
| `arviz-diagnostics/` | `plugins/pymc-core/skills/arviz-diagnostics`, [pymc-labs/pymc-modeling](https://github.com/pymc-labs/pymc-modeling) | `50fcfd015a98`, 2026-11-29 | MIT | 4 | `SKILL.md` is renamed `GUIDE.md`. |
| `analyze-memory-snapshot/` | `skills/analyze-memory-snapshot`, [meta-pytorch/skills](https://github.com/meta-pytorch/skills) | `15ea40020f7a`, 2026-07-07 | BSD-3-Clause | 2 | `SKILL.md` is renamed `GUIDE.md`. The script opens a pickle only when `TRUST_SNAPSHOT_PICKLE=1` is set, because loading a pickle runs the code inside it; the two commands of the guide set it. The `evals/` folder is not copied. |
| `train-sentence-transformers/` | `skills/train-sentence-transformers`, [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers) | `f2b1bb60807d`, 2026-11-30 | Apache-2.0 | 31 | `SKILL.md` is renamed `GUIDE.md`. The default of pushing the trained model to a public Hub repository is turned off: the guide says so, and the thirteen training templates push only when `PUSH_TO_HUB=1`. They report to Trackio, which creates a Space on the first run, only when `REPORT_TO_TRACKIO=1`. |
| `trl-training/` | `skills/trl-training`, [huggingface/trl](https://github.com/huggingface/trl) | `51516aa3a8d8`, 2026-11-30 | Apache-2.0 | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `mlx-lm-lora/` | `mlx_lm/LORA.md`, [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm) | `93e6d4a6447b`, 2026-10-16 | MIT | 2 | The source is one document of the library, not a skill: `GUIDE.md` is written for mstack. Two links that pointed outside the document are replaced. |
| `huggingface-trackio/` | `skills/huggingface-trackio`, [huggingface/skills](https://github.com/huggingface/skills) | `aafb3adfb809`, 2026-11-26 | Apache-2.0 | 4 | `SKILL.md` is renamed `GUIDE.md`. The minimal example logs locally instead of creating a Space, and relaunching a paid run asks first. Two external docs are named at their source. |
| `reading-logs/` | `plugins/inspect-skills/skills/reading-logs`, [meridianlabs-ai/inspect-skills](https://github.com/meridianlabs-ai/inspect-skills) | `1916b0141be6`, 2026-11-18 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The two orders to download a page before any work are now optional, and the pointers to the `analyzing-logs` skill, which is not copied, are removed. |
| `debug-rl-training/` | `skills/agent-driven-training`, [modal-labs/modal-dojo](https://github.com/modal-labs/modal-dojo) | `e161a42e78b9`, 2026-11-25 | MIT | 7 | `SKILL.md` is renamed `GUIDE.md`. Only six of the eight references are copied. The YAML description is quoted. `GUIDE.md` is written for mstack: the original skill, which runs training on Modal, and the two references tied to it are left out, and four links to them are replaced with plain text. |
| `model-compression/` | `agent-skills/omh-model-compression`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. The broken relative GPTQ link is plain text. |
| `inference-serving/` | `agent-skills/omh-inference-serving`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. |

## Copyright notices

- mxslr/mlcraft: Copyright (c) 2026 mxslr. `licenses/MIT-mxslr-mlcraft.txt`
- skforecast/skforecast: Copyright (c) 2021-present, Joaquín Amat Rodrigo and Javier Escobar Ortiz. `licenses/BSD-3-Clause-skforecast-skforecast.txt`
- K-Dense-AI/scientific-agent-skills: Copyright (c) 2025 K-Dense Inc. `licenses/MIT-K-Dense-AI-scientific-agent-skills.txt`
- pymc-labs/pymc-modeling: Copyright (c) 2026 pymc-modeling contributors. `licenses/MIT-pymc-labs-pymc-modeling.txt`
- meta-pytorch/skills: Copyright (c) 2025, Meta Platforms, Inc. and affiliates. `licenses/BSD-3-Clause-meta-pytorch-skills.txt`
- huggingface/sentence-transformers: Copyright 2019 Nils Reimers. `licenses/Apache-2.0-huggingface-sentence-transformers.txt`, `licenses/NOTICE-huggingface-sentence-transformers.txt`
- huggingface/trl: Copyright 2020-2026 The HuggingFace Team. `licenses/Apache-2.0-huggingface-trl.txt`
- ml-explore/mlx-lm: Copyright © 2023 Apple Inc. `licenses/MIT-ml-explore-mlx-lm.txt`
- huggingface/skills: see the license file. `licenses/Apache-2.0-huggingface-skills.txt`
- meridianlabs-ai/inspect-skills: Copyright (c) 2026 Meridian Labs. `licenses/MIT-meridianlabs-ai-inspect-skills.txt`
- modal-labs/modal-dojo: Copyright (c) 2025 Modal Labs. `licenses/MIT-modal-labs-modal-dojo.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
