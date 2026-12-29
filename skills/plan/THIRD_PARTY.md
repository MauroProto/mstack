# Third-party sources

In 0.5.0, product decisions moved into prototypes. The table records each adaptation and the file it lives in now. The modules keep a selection, so a row can name more than the file still holds. Source versions and licenses are unchanged.

The files in this pack adapt text and code from the projects below. Each row gives the commit that was read, its date, the license, and what was taken. The license texts are in `licenses/`. The two copied guides have their own list in `guides/THIRD_PARTY.md`. All sources were reviewed between 2026-11-27 and 2026-11-30.

| File | Source | Commit, date | License | What was taken, and what changed |
|---|---|---|---|---|
| `modules/interview.md` | `grilling`, [mattpocock/skills](https://github.com/mattpocock/skills) | `6f7f7831a625`, 2026-11-25 | MIT | The decision tree, the frontier, and the rounds, reworded. The sub-agent is removed. Options with consequences, the last real case, and the out-of-scope list are new. |
| `modules/prototype.md` | `principle-experience-first`, `principle-exhaust-the-design-space`, [pstack](https://github.com/cursor/plugins/tree/main/pstack) | version 0.15.48 | MIT | Two principles merged into one module and reworded. The option for logic and structure and the rule to skip the comparison are new. |
| `modules/prototype.md` | `prototype`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The two branches and the rules, shortened into one file. The commit to a throwaway branch is replaced by a closing report. |
| `modules/pr-body.md` | `pr`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | Evidence before and after, and merge risk, reworded. |
| `modules/pr-body.md` | `pr-writer`, [getsentry/skills](https://github.com/getsentry/skills) | `a582c51ee29d`, 2026-11-14 | Apache-2.0 | The body shapes by kind of change and the boundaries, reworded. The commands that branch, commit, and open the PR are not included. |
| `modules/pr-body.md` | `kev-pr-description`, [jaredpalmer/kev](https://github.com/jaredpalmer/kev) | `556167b5b151`, 2026-11-24 | Apache-2.0 | Six of its eight points, reworded. The examples from that repository are not included. |
| `modules/pr-ready.md` | `pr-ready`, [OutThisLife/brooklyn-skills](https://github.com/OutThisLife/brooklyn-skills) | `99fc2b78d9aa`, 2026-11-19 | MIT | The two blockers and the loop, cut down to the general rules. The notes tied to one toolchain are removed. |
| `modules/manual-steps.md` | `wizard`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The four steps, shortened. The line that commits a repeatable script is replaced, and the repository check before `gh secret set` is added. |
| `scripts/wizard.template.sh` | `wizard`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The whole script, unchanged. |
| `modules/pr-body.md` | `omh-commit-pr-authoring`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/commit-and-pr-conventions.md`: the repo template, and naming only the checks that ran, with the others on their own line, reworded. |
| `modules/prototype.md` | `omh-decision-prototype`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The observation that would rule out the favored option, the budget and the inconclusive result, variants that differ in structure, faked writes, and the limits of the verdict, from `SKILL.md` and `references/artifact-shapes.md`, reworded. |
| `modules/interview.md` | `ulw-interview`, `omh-adversarial-consensus`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The ten categories marked before asking, from `references/ambiguity-taxonomy.md` of `ulw-interview`; the attack from several angles and the conceded objection struck out, from `references/consensus-protocol.md` of `omh-adversarial-consensus`. Reworded; the separate agents and the rounds between them are not included. |

The pstack copy that was read is the installed plugin at version 0.15.48, which does not record its commit.

## Copyright notices

- mattpocock/skills: Copyright (c) 2026 Matt Pocock. `licenses/MIT-mattpocock-skills.txt`
- pstack: Copyright (c) 2026 Lauren Tan. `licenses/MIT-pstack.txt`
- OutThisLife/brooklyn-skills: Copyright (c) 2026 Brooklyn Nicholson. `licenses/MIT-brooklyn-skills.txt`
- getsentry/skills: Copyright 2025 Functional Software, Inc. dba Sentry. `licenses/Apache-2.0-getsentry-skills.txt`
- jaredpalmer/kev: see the license file. `licenses/Apache-2.0-kev.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`

The files adapted from Apache-2.0 sources are modified. The last line of each of those files says so, and the table says what changed.

## Used with permission

The skills built into Factory's Droid CLI carry no public license. Factory gave the author of mstack permission to reuse them. The copy that was read is from Droid 1.19.0. Everything taken is reworded and shortened.

- `modules/pr-ready.md`. From `fix-pull-request`: the checkout check, merging the base instead of rebasing, never forcing, and showing that a CI failure is unrelated.
- `modules/manual-steps.md`. From the Bitbucket and Azure DevOps references: handling a credential the agent has to use.

## Removed from the pack

Taken out on 2026-12-24, after a review of every module and guide. Each one repeats what current models already do, was out of date, clashed with another file, or saw no use. The modules `handoff`, `kickoff` and `sharpen` stay in the git history.
