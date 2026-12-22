# Third-party sources

The modules in this pack adapt text from the project below. The copied guides have their own list in `guides/THIRD_PARTY.md`.

| File | Source | Commit, date | License | What was taken, and what changed |
|---|---|---|---|---|
| `modules/ui-sound.md` | `userinterface-wiki`, [raphaelsalaja/userinterface-wiki](https://github.com/raphaelsalaja/userinterface-wiki) | `256a954080c8`, 2026-03-17 | MIT | The audio rules, shortened into one page. |
| `modules/page-floor.md` | `hallmark`, [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | `04977e15f3df`, 2026-11-11 | MIT | Ten of the sixteen Floor rules and the brand-truth steps, reworded. The stamp, the linter step, and the rules other guides own are left out. |
| `modules/ui-state.md` | `omh-frontend-refactor`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/state-discipline.md`: the order of the review, derive instead of syncing, effects only for the outside, server data in a query cache, and the three parts of an optimistic update, reworded and shortened. |
| `modules/terminal-ui.md` | `omh-frontend`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/tui-craft.md`: hierarchy by spacing, one box family, color roles with fallbacks, cell width, keyboard states, the short terminal, and renders at named sizes, reworded and shortened. |
| `modules/forms.md` | `omh-frontend`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/forms-and-input.md`: labels, the timing of errors, server errors on fields, one submit at a time, Enter and input methods, and dialogs, reworded and shortened. The browser versions for scroll locking are not included. |
| `modules/phone-density.md` | `omh-frontend`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/mobile-density-gate.md`: the two verdicts, the first-screen measure, the order of fixes, sideways scroll, and the usual breakages, reworded and shortened. The measuring script is not included. |
| `modules/react-prop-types.md` | `narrow-react-prop-types`, [humanlayer/skills](https://github.com/humanlayer/skills) | `4d69d20f6e9b`, 2026-11-01 | MIT | The classification of props by their live calls, the order of the work, and the list of fallbacks, reworded and shortened into one page. The limit to components the repo owns is added. The copied guide it replaces is removed. |
| `SKILL.md`, UI and verification notes | `omh-accessibility-audit`, `omh-localization-review`, `omh-visual-qa`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The split between fixes the markup decides and fixes that need a person (`references/a11y-rules.md` of `omh-accessibility-audit`), the checklist for each translated string (`omh-localization-review`), and judging the image yourself (`omh-visual-qa`), reworded. |

`modules/reader-and-evidence.md`, `modules/visual-system.md`, `modules/landing-page.md`, `modules/report.md`, `modules/slide-deck.md`, `modules/social-card.md`, `modules/data-charts.md`, and `modules/grid.md` were written for mstack.

## Ideas without text

The six modules for a piece that argues (`reader-and-evidence`, `visual-system`, `landing-page`, `report`, `slide-deck`, `social-card`) and most of `data-charts` draw on the ideas in Vercel's public `design.md`, version 2.3.0, read on 2026-12-05 at https://vercel.com/design.md, excluding its brand, assets and stylesheet. The visual examples are defaults that the brief and project can override. That file has no license, so none of its text is copied: the modules are written in other words, and nothing in them speaks for that brand.

## Removed from the pack

Taken out on 2026-12-22. Each one serves a single product, or its maker keeps it as a plugin. Install it from its source: `astryx` ([meta/astryx](https://github.com/meta/astryx)), `libraries-dev` ([Jakubantalik/Libraries.dev](https://github.com/Jakubantalik/Libraries.dev)), `ask-sonner` ([emilkowalski/skill](https://github.com/emilkowalski/skill)). Two more are out because agents already apply most of their content: `fixing-metadata` ([ibelick/ui-skills](https://github.com/ibelick/ui-skills)), whose useful checks are in `modules/social-card.md`, and `vercel-composition-patterns` ([vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)).

Guides that were copied here and were taken out on 2026-12-05. Their sources stay public.

- `create-canvas`, [ibelick/ui-skills](https://github.com/ibelick/ui-skills), MIT: a pan-and-zoom canvas to compare options. `variant` already compares options.
- `nothing-design`, [dominikmartn/nothing-design-skill](https://github.com/dominikmartn/nothing-design-skill), MIT: the look of one brand, used only on explicit request.
- `review-animations`, [emilkowalski/skill](https://github.com/emilkowalski/skill), MIT: its values differed from those of `better-motion`, which owns them and has its own review format.
- `pretext`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent), MIT: demos for one library at version 0.0.6, written for another agent.
- `anatomy`, [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent), MIT: 1.7 MB, and it depends on another agent's tools. The original appears under "Not copied" below.
- `narrow-react-prop-types`, [humanlayer/skills](https://github.com/humanlayer/skills), MIT: replaced by `modules/react-prop-types.md`.

## Not copied

These references were reviewed separately. Check the source and version when the user needs one. Install only on request.

- `design.md`, from Vercel (https://vercel.com/design.md): no license, and it is the brand guide of one company. Open it only for a piece that Vercel signs, or that someone signs with Vercel's written permission, and ask before you fetch it. For "in the style of Vercel" under another name, use `modules/reader-and-evidence.md`, `modules/visual-system.md`, and the module of the piece, which adapt the design principles to the brief. Sign the piece with its real author.
- `diagram-design`, [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design): MIT, 52 kinds of SVG diagram with a geometry checker. It is 326 files, too large to carry here. It is an option for a diagram project.
- `anatomy`, [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy): isometric SVG figures that explain a technical idea, a kit with its own build scripts. The copy that was here was a port that depends on another agent's tools. Check the license of the original before you install it.
- `next-best-practices`, from Vercel: no license in any published copy.
- `transitions-dev`, [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev): its license forbids republishing the collection.
- `stageshow`, [benjitaylor/skills](https://github.com/benjitaylor/skills): MIT, but it bundles app icons and brand artwork that the license does not cover.
- `react-doctor`, [millionco/react-doctor](https://github.com/millionco/react-doctor): MIT, but its CLI sends telemetry by default. Run it with `--no-telemetry` and a pinned version.

## Copyright notices

- raphaelsalaja/userinterface-wiki: Copyright (c) 2026 Raphael Salaja. `licenses/MIT-userinterface-wiki.txt`
- Nutlope/hallmark: Copyright (c) 2026 Hallmark contributors. `licenses/MIT-hallmark.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
- humanlayer/skills: Copyright (c) 2026 HumanLayer. `licenses/MIT-humanlayer-skills.txt`
