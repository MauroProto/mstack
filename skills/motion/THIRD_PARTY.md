# Third-party sources

The modules in this pack adapt text from the projects below. The copied guides have their own list in `guides/THIRD_PARTY.md`.

| File | Source | Commit, date | License | What was taken, and what changed |
|---|---|---|---|---|
| `modules/ffmpeg-cuts.md` | `video-use`, [browser-use/video-use](https://github.com/browser-use/video-use) | `43cfc5668335`, 2026-10-08 | MIT | Six ffmpeg rules, reworded. The transcription step and the sub-agents are not included. |
| `modules/ffmpeg-cuts.md` | `ascii-video`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `fe9fd79a8eaa`, 2026-11-28 | MIT | One rule, reworded. |
| `modules/shot-direction.md` | `motion-doctrine`, [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | `a0c9374ff562`, 2026-11-29 | Apache-2.0 | Three continuity rules and the opaque stage, reworded, with nothing that depends on its engine. The rules on reading time, push-ins, and review at real speed are new. |
| `modules/seams.md` | `motion-doctrine`, `cut-the-curve`, `oversized-cursor`, `captions-overlay`, heygen-com/hyperframes | `a0c9374ff562`, 2026-11-29 | Apache-2.0 | The vector law, the values at a cut, the cursor, and the caption rules, merged and reworded. The ledger, the stamp, and the gate are left out. |
| `modules/reference-breakdown.md` | `rea-video`, [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | `70a0d5ea3143`, 2026-11-28 | Apache-2.0 | The method only, translated from Chinese and shortened: the source table, the layers, the sound, and the sheet. The command-line tool, the sub-agents, the memory of preferences, and the list of recommended tools are left out, and ffmpeg steps replace the tool's own. |

## Copyright notices

- browser-use/video-use: Copyright (c) 2026 Browser Use. `licenses/MIT-video-use.txt`
- NousResearch/hermes-agent: Copyright (c) 2025 Nous Research. `licenses/MIT-hermes-agent.txt`
- heygen-com/hyperframes: Copyright 2026 HeyGen, Inc. `licenses/Apache-2.0-hyperframes.txt`
- JuneYaooo/rea-video: Copyright 2026 JuneYaooo. `licenses/Apache-2.0-rea-video.txt`, `licenses/NOTICE-rea-video.txt`

The files adapted from an Apache-2.0 source are modified. The last line of each says so, and the table says what changed.

## Not copied


- The official Remotion skills, [remotion-dev/skills](https://github.com/remotion-dev/skills): the repository declares no license. Install them from their source.

## Removed from the pack

Taken out on 2026-12-24, after a review of every module and guide. Each one repeats what current models already do, was out of date, clashed with another file, or saw no use. Install a guide from its source: `ascii-art` ([0xSero/ascii-art](https://github.com/0xSero/ascii-art)); `line-art-animation` ([JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation)); `manim-video` and `p5js` ([NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)).

Taken out on 2026-12-22. Each one serves a single product, or its maker keeps it as a plugin. Install it from its source: `comfyui` ([NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)).
