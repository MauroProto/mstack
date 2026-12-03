# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `gsap-plugins/` | `skills/gsap-plugins`, [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | `aed9cfd32777`, 2026-04-21 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `gsap-react/` | `skills/gsap-react`, [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | `aed9cfd32777`, 2026-04-21 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The two sentences that tell the agent to recommend GSAP when no library was named are removed. |
| `gsap-scrolltrigger/` | `skills/gsap-scrolltrigger`, [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | `aed9cfd32777`, 2026-04-21 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The sentence that tells the agent to recommend GSAP is removed. The horizontal-scroll example used `Max.max` and passed pixels to `xPercent`; it now moves `x` by the overflow in pixels. |
| `manim-video/` | `skills/creative/manim-video`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `fe9fd79a8eaa`, 2026-11-28 | MIT | 17 | `SKILL.md` is renamed `GUIDE.md`. |
| `comfyui/` | `optional-skills/creative/comfyui`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `fe9fd79a8eaa`, 2026-11-28 | MIT | 33 | `SKILL.md` is renamed `GUIDE.md`. |
| `p5js/` | `skills/creative/p5js`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `fe9fd79a8eaa`, 2026-11-28 | MIT | 17 | `SKILL.md` is renamed `GUIDE.md`. The call to `skill_view`, a tool only Hermes has, is replaced. |
| `device-frames/` | `skills/device-frames`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `photographing-software/` | `skills/photographing-software`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `filming-software/` | `skills/filming-software`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The sentence that tells the agent to film a site without asking who owns it is removed. |
| `ascii-art/` | `.`, [0xSero/ascii-art](https://github.com/0xSero/ascii-art) | `0968699a97e1`, 2026-10-25 | MIT | 16 | `SKILL.md` is renamed `GUIDE.md`. |
| `line-art-animation/` | `.`, [JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation) | `c43d698913cf`, 2026-11-10 | MIT | 30 | `SKILL.md` is renamed `GUIDE.md`. The demo media, the lockfile, and the README are not copied. |
| `show-reel/` | `agent-skills/omh-show-reel`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 54 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. Its toolkit comes from revfactory/showreel, MIT, copyright 2026 Minho Hwang; that license travels in `toolkit/LICENSE.upstream`. |

## Copyright notices

- greensock/gsap-skills: Copyright (c) 2026 GreenSock. `licenses/MIT-greensock-gsap-skills.txt`
- NousResearch/hermes-agent: Copyright (c) 2025 Nous Research. `licenses/MIT-NousResearch-hermes-agent.txt`
- ibelick/ui-skills: Copyright (c) 2026 Julien Thibeaut. `licenses/MIT-ibelick-ui-skills.txt`
- 0xSero/ascii-art: Copyright (c) 2026 Sherif (0xSero). `licenses/MIT-0xSero-ascii-art.txt`
- JDhruv14/line-art-animation: Copyright (c) 2026 JDhruv14. `licenses/MIT-JDhruv14-line-art-animation.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
