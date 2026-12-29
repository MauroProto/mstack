# Third-party sources

Every folder here is a skill copied from the repository named below, at the commit that was read. `tools/vendor_tech.py` builds the copies and makes the listed changes. The license texts are in `licenses/`.

| Folder | Source | Commit, date | License | Files | What changed |
|---|---|---|---|---|---|
| `shadcn/` | `skills/shadcn`, [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | `0e5b2e621a9e`, 2026-11-25 | MIT | 20 | `SKILL.md` is renamed `GUIDE.md`. The command that ran on load and the pre-approved tool list are removed. Three links follow the renamed file. The evals of the skill are not copied. |
| `vercel-react-view-transitions/` | `skills/react-view-transitions`, [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `5a37a6329fba`, 2026-11-20 | MIT | 7 | `SKILL.md` is renamed `GUIDE.md`. The two sentences that order every pattern that fits are replaced: the work is the patterns the user asked for. Each link follows the renamed file. The compiled `AGENTS.md`, which repeats the other files, and the README for contributors are not included. |
| `animate-expo/` | `skills/animate-expo`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. Names of skills that are not in this pack are replaced by the guide that does that job here, or removed. The role play and the notes on tone are removed. |
| `better-ui/` | `skills/better-ui`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. Names of skills that are not in this pack are removed. The icon cross-fade carries the values it took from one of them, `better-motion`. |
| `better-accessibility/` | `skills/better-accessibility`, [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `672ae44ace6a`, 2026-11-18 | MIT | 9 | `SKILL.md` is renamed `GUIDE.md`. Names of skills that are not in this pack are removed, and the rules that pointed to one say what to do. |
| `gestures/` | `skills/gestures`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. Pointers to skills that are not in this pack are removed. |
| `learn-taste/` | `skills/learn-taste`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The fixed path to one agent's transcript folder is removed. |
| `break-ui/` | `skills/break-ui`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 2 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. Names of skills that are not in this pack are replaced by the guide that does that job here, or removed. The role play and the notes on tone are removed. |
| `mobile-native/` | `skills/mobile-native`, [emilkowalski/skill](https://github.com/emilkowalski/skill) | `64eb3deb9a5f`, 2026-11-15 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. The fixed opening reply is removed. `overscroll-behavior: none` on the whole page is no longer the default fix or part of the baseline, and the baseline no longer sets `user-select: none` on buttons. Names of skills that are not in this pack are replaced by the guide that does that job here, or removed. The role play and the notes on tone are removed. |
| `visual-verify/` | `skills/visual-verify`, [OutThisLife/brooklyn-skills](https://github.com/OutThisLife/brooklyn-skills) | `99fc2b78d9aa`, 2026-11-19 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. The five sections of notes from one project are not included: film stills, 3D labels, postprocessing previews, Vue previews, and saved content. |
| `jury/` | `jury`, [juliobsz/skills](https://github.com/juliobsz/skills) | `add880bd6ec9`, 2026-10-26 | MIT | 5 | `SKILL.md` is renamed `GUIDE.md`. Only the four scripts are copied. The YAML description is quoted. `GUIDE.md` is written for mstack: the award scoring, the rubric, the calibration, and the critic sub-agent are left out. |
| `unslop-ui/` | `skills/unslop-ui`, [una/unslop-ui](https://github.com/una/unslop-ui) | `c8b18b584a1a`, 2026-12-29 | MIT | 1 | `SKILL.md` is renamed `GUIDE.md`. |

## Copyright notices

- shadcn-ui/ui: Copyright (c) 2023 shadcn. `licenses/MIT-shadcn-ui-ui.txt`
- vercel-labs/agent-skills: no license file upstream; the README and the skills' `license` field say MIT. `licenses/MIT-vercel-labs-agent-skills.txt`
- emilkowalski/skill: Copyright (c) 2026 Emil Kowalski. `licenses/MIT-emilkowalski-skill.txt`
- jakubkrehel/skills: Copyright (c) 2026 Jakub Krehel. `licenses/MIT-jakubkrehel-skills.txt`
- OutThisLife/brooklyn-skills: Copyright (c) 2026 Brooklyn Nicholson. `licenses/MIT-OutThisLife-brooklyn-skills.txt`
- juliobsz/skills: Copyright (c) 2026 Julio (juliobsz). `licenses/MIT-juliobsz-skills.txt`
- una/unslop-ui: Copyright (c) 2026 Una Kravets. `licenses/MIT-una-unslop-ui.txt`
