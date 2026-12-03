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
| `SKILL.md`, the Care column | `omh-accessibility-audit`, `omh-localization-review`, `omh-visual-qa`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The split between fixes the markup decides and fixes that need a person (`references/a11y-rules.md` of `omh-accessibility-audit`), the checklist for each translated string (`omh-localization-review`), and judging the image yourself (`omh-visual-qa`), reworded. |

`modules/data-charts.md` and `modules/grid.md` were written for mstack.

## Copyright notices

- raphaelsalaja/userinterface-wiki: Copyright (c) 2026 Raphael Salaja. `licenses/MIT-userinterface-wiki.txt`
- Nutlope/hallmark: Copyright (c) 2026 Hallmark contributors. `licenses/MIT-hallmark.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`
