# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `shadcn/` | `skills/shadcn`, [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | `0e5b2e621a9e`, 2026-11-25 | MIT | 21 | `SKILL.md` is renamed `GUIDE.md`. The command that ran on load and the pre-approved tool list are removed. |
| `vercel-react-best-practices/` | `skills/react-best-practices`, [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `5a37a6329fba`, 2026-11-20 | MIT | 76 | `SKILL.md` is renamed `GUIDE.md`. |
| `vercel-composition-patterns/` | `skills/composition-patterns`, [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `5a37a6329fba`, 2026-11-20 | MIT | 14 | `SKILL.md` is renamed `GUIDE.md`. The rule that called `useContext()` incorrect in React 19 is reworded: `useContext()` still works. |
| `vercel-react-view-transitions/` | `skills/react-view-transitions`, [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `5a37a6329fba`, 2026-11-20 | MIT | 9 | `SKILL.md` is renamed `GUIDE.md`. The order to implement every pattern that fits is replaced. |
| `vercel-react-native-skills/` | `skills/react-native-skills`, [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `5a37a6329fba`, 2026-11-20 | MIT | 42 | `SKILL.md` is renamed `GUIDE.md`. |
| `fixing-metadata/` | `skills/fixing-metadata`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `web-performance-audit/` | `.agents/skills/web-performance-audit`, [warpdotdev/oz-skills](https://github.com/warpdotdev/oz-skills) | `6c08c49fc6c5`, 2026-04-17 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `libraries-dev/` | `skills/libraries-dev`, [Jakubantalik/Libraries.dev](https://github.com/Jakubantalik/Libraries.dev) | `dafcfc0085c9`, 2026-11-27 | MIT | 13 | `SKILL.md` is renamed `GUIDE.md`. |
| `astryx/` | `plugins/astryx/skills/astryx`, [meta/astryx](https://github.com/meta/astryx) | `653ffa09ff32`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The description no longer triggers on every UI task, and the global install is replaced by a question. |
| `modern-web-guidance/` | `skills/modern-web-guidance`, [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | `2b4aa13a72dd`, 2026-11-23 | Apache-2.0 | 212 | `SKILL.md` is renamed `GUIDE.md`. `GUIDE.md` is rewritten to search the copied guides in `guides/`. The order to run it first on every web task, the `npx -y modern-web-guidance@latest` commands, the `legacy-scan` flow, and the required disclosure section are removed. The guides are unchanged. |
| `chrome-extensions/` | `skills/chrome-extensions`, [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | `2b4aa13a72dd`, 2026-11-23 | Apache-2.0 | 24 | `SKILL.md` is renamed `GUIDE.md`. |
| `pretext/` | `optional-skills/creative/pretext`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `fe9fd79a8eaa`, 2026-11-28 | MIT | 4 | `SKILL.md` is renamed `GUIDE.md`. |
| `anatomy/` | `optional-skills/creative/anatomy`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `fe9fd79a8eaa`, 2026-11-28 | MIT | 67 | `SKILL.md` is renamed `GUIDE.md`. |
| `animate-expo/` | `skills/animate-expo`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. |
| `narrow-react-prop-types/` | `plugins/narrow-react-prop-types/skills/narrow-react-prop-types`, [humanlayer/skills](https://github.com/humanlayer/skills) | `4d69d20f6e9b`, 2026-11-01 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The example GitHub Actions workflow that runs an agent on a schedule, and its memory file, are not included. |
| `ask-sonner/` | `skills/ask-sonner`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. |
| `better-ui/` | `skills/better-ui`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. |
| `better-typography/` | `skills/better-typography`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 9 | `SKILL.md` is renamed `GUIDE.md`. |
| `better-colors/` | `skills/better-colors`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 9 | `SKILL.md` is renamed `GUIDE.md`. |
| `better-layout/` | `skills/better-layout`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. |
| `better-motion/` | `skills/better-motion`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 10 | `SKILL.md` is renamed `GUIDE.md`. |
| `better-accessibility/` | `skills/better-accessibility`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 9 | `SKILL.md` is renamed `GUIDE.md`. |
| `better-writing/` | `skills/better-writing`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 4 | `SKILL.md` is renamed `GUIDE.md`. |
| `better-interface/` | `skills/better-interface`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 3 | `SKILL.md` is renamed `GUIDE.md`. |
| `interface-review/` | `skills/interface-review`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 4 | `SKILL.md` is renamed `GUIDE.md`. |
| `variant/` | `skills/variant`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 3 | `SKILL.md` is renamed `GUIDE.md`. |
| `build-design/` | `skills/build-design`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 3 | `SKILL.md` is renamed `GUIDE.md`. |
| `state-machine/` | `skills/state-machine`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 3 | `SKILL.md` is renamed `GUIDE.md`. |
| `explain-interface/` | `skills/explain-interface`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 6 | `SKILL.md` is renamed `GUIDE.md`. |
| `gestures/` | `skills/gestures`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `learn-taste/` | `skills/learn-taste`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The fixed path to one agent's transcript folder is removed. |
| `animation-performance/` | `skills/animation-performance`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. |
| `choreograph/` | `skills/choreograph`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. |
| `break-ui/` | `skills/break-ui`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. |
| `review-animations/` | `skills/review-animations`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. |
| `remove-animations/` | `skills/remove-animations`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. |
| `mobile-native/` | `skills/mobile-native`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. The table no longer gives `overscroll-behavior: none` on the whole page as the default fix. |
| `visual-verify/` | `skills/visual-verify`, [OutThisLife/brooklyn-skills](https://github.com/OutThisLife/brooklyn-skills) | `99fc2b78d9aa`, 2026-11-19 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. |
| `create-design-md/` | `skills/create-design-md`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `create-canvas/` | `skills/create-canvas`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `49289efa4ce2`, 2026-11-27 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |
| `nothing-design/` | `nothing-design`, [dominikmartn/nothing-design-skill](https://github.com/dominikmartn/nothing-design-skill) | `6bec3c79022d`, 2026-11-10 | MIT | 4 | `SKILL.md` is renamed `GUIDE.md`. The contrast of `#666666` on black is corrected from 4.0:1 to 3.7:1. |
| `frontend-design/` | `skills/frontend-design`, [anthropics/skills](https://github.com/anthropics/skills) | `e4bb5d960d87`, 2026-11-16 | Apache-2.0 | 2 | `SKILL.md` is renamed `GUIDE.md`. |
| `jury/` | `jury`, [juliobsz/skills](https://github.com/juliobsz/skills) | `add880bd6ec9`, 2026-10-26 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. Only the four scripts are copied. `GUIDE.md` is written for mstack: the award scoring, the rubric, the calibration, and the critic sub-agent are left out. |

## Copyright notices

- shadcn-ui/ui: Copyright (c) 2023 shadcn. `licenses/MIT-shadcn-ui-ui.txt`
- vercel-labs/agent-skills: no license file upstream; the README and the skills' `license` field say MIT. `licenses/MIT-vercel-labs-agent-skills.txt`
- ibelick/ui-skills: Copyright (c) 2026 Julien Thibeaut. `licenses/MIT-ibelick-ui-skills.txt`
- warpdotdev/oz-skills: Copyright (c) 2026 Warp. `licenses/MIT-warpdotdev-oz-skills.txt`
- Jakubantalik/Libraries.dev: Copyright (c) 2026 Jakub Antalik. `licenses/MIT-Jakubantalik-Libraries.dev.txt`
- meta/astryx: Copyright (c) 2026 Meta Platforms, Inc. `licenses/MIT-meta-astryx.txt`
- GoogleChrome/modern-web-guidance: see the license file. `licenses/Apache-2.0-GoogleChrome-modern-web-guidance.txt`
- NousResearch/hermes-agent: Copyright (c) 2025 Nous Research. `licenses/MIT-NousResearch-hermes-agent.txt`
- emilkowalski/skill: Copyright (c) 2026 Emil Kowalski. `licenses/MIT-emilkowalski-skill.txt`
- humanlayer/skills: Copyright (c) 2026 HumanLayer. `licenses/MIT-humanlayer-skills.txt`
- jakubkrehel/skills: Copyright (c) 2026 Jakub Krehel. `licenses/MIT-jakubkrehel-skills.txt`
- OutThisLife/brooklyn-skills: Copyright (c) 2026 Brooklyn Nicholson. `licenses/MIT-OutThisLife-brooklyn-skills.txt`
- dominikmartn/nothing-design-skill: Copyright (c) 2026 Dominik Martin. `licenses/MIT-dominikmartn-nothing-design-skill.txt`
- anthropics/skills: see the license file. `licenses/Apache-2.0-anthropics-skills.txt`
- juliobsz/skills: Copyright (c) 2026 Julio (juliobsz). `licenses/MIT-juliobsz-skills.txt`
