# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `gsap-plugins/` | `skills/gsap-plugins`, [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | `aed9cfd32777`, 2026-04-21 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. Names of skills that are not copied are removed. |
| `gsap-react/` | `skills/gsap-react`, [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | `aed9cfd32777`, 2026-04-21 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The two sentences that tell the agent to recommend GSAP when no library was named are removed. Names of skills that are not copied are removed. |
| `gsap-scrolltrigger/` | `skills/gsap-scrolltrigger`, [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | `aed9cfd32777`, 2026-04-21 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The sentence that tells the agent to recommend GSAP is removed. The horizontal-scroll example used `Max.max` and passed pixels to `xPercent`; it now moves `x` by the overflow in pixels. Names of skills that are not copied are removed, and so are the lines of the last list that repeat the one before it. |
| `manim-video/` | `skills/creative/manim-video`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `fe9fd79a8eaa`, 2026-11-28 | MIT | 16 | `SKILL.md` is renamed `GUIDE.md`. The README, the brainstorming techniques, and a section on varying every scene that contradicts the shared visual language are removed. |
| `p5js/` | `skills/creative/p5js`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `fe9fd79a8eaa`, 2026-11-28 | MIT | 16 | `SKILL.md` is renamed `GUIDE.md`. The call to `skill_view`, a tool only Hermes has, is replaced. The README and the sections on creative attitude are removed. The direction of the Y axis in WEBGL mode is corrected against the p5.js documentation. |
| `device-frames/` | `skills/device-frames`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `photographing-software/` | `skills/photographing-software`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. Links to the site of the skills point to the copies here. |
| `filming-software/` | `skills/filming-software`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The sentence that tells the agent to film a site without asking who owns it is removed. Links to the site of the skills point to the copies here. |
| `ascii-art/` | `.`, [0xSero/ascii-art](https://github.com/0xSero/ascii-art) | `0968699a97e1`, 2026-10-25 | MIT | 15 | `SKILL.md` is renamed `GUIDE.md`. The README is not copied, and the result stays in the project instead of `~/Downloads/`. |
| `line-art-animation/` | `.`, [JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation) | `c43d698913cf`, 2026-11-10 | MIT | 30 | `SKILL.md` is renamed `GUIDE.md`. The demo media, the lockfile, and the README are not copied. |
| `show-reel/` | `agent-skills/omh-show-reel`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | 53 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is written for mstack: the original `SKILL.md` is tied to the oh-my-hermes runtime. Its toolkit comes from revfactory/showreel, MIT, copyright 2026 Minho Hwang; that license travels in `toolkit/LICENSE.upstream`. Sentences about the oh-my-hermes runtime and names of its other skills are removed or replaced by the guide that does that job here. `references/procedure.md`, a bilingual form that repeats the other files, is not copied. |

## Copyright notices

- greensock/gsap-skills: Copyright (c) 2026 GreenSock. `licenses/MIT-greensock-gsap-skills.txt`
- NousResearch/hermes-agent: Copyright (c) 2025 Nous Research. `licenses/MIT-NousResearch-hermes-agent.txt`
- ibelick/ui-skills: Copyright (c) 2026 Julien Thibeaut. `licenses/MIT-ibelick-ui-skills.txt`
- 0xSero/ascii-art: Copyright (c) 2026 Sherif (0xSero). `licenses/MIT-0xSero-ascii-art.txt`
- JDhruv14/line-art-animation: Copyright (c) 2026 JDhruv14. `licenses/MIT-JDhruv14-line-art-animation.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
