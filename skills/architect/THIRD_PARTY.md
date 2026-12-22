# Third-party sources

The files in this pack adapt text and code from the projects below. Each row gives the commit that was read, its date, the license, and what was taken. The license texts are in `licenses/`. All sources were reviewed between 2026-11-27 and 2026-11-30.

| File | Source | Commit, date | License | What was taken, and what changed |
|---|---|---|---|---|
| `modules/module-design.md` | `codebase-design`, [mattpocock/skills](https://github.com/mattpocock/skills) | `6f7f7831a625`, 2026-11-25 | MIT | The vocabulary, the tests for a design, and the dependency classes, shortened. The parallel sub-agents are replaced by two sketches from one agent. The rule for retiring a test is tightened, and the diagram rule is new. |
| `modules/module-design.md` | `architect`, [pstack](https://github.com/cursor/plugins/tree/main/pstack) | version 0.15.48 | MIT | Tracing the systems a change touches, two shapes, and one owner per piece of state. The pointer to another skill is removed. |
| `modules/package-boundaries.md` | `setup-ts-deep-modules`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The shape, the rules, and the proof that they bite. The committed example package and the edit to the agent instructions are removed, and the install waits for permission. |
| `scripts/dependency-cruiser.config.cjs` | `setup-ts-deep-modules`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The whole config, unchanged. |
| `modules/domain-model.md` | `domain-modeling`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The four moves, the glossary rules, and the three conditions for a decision record, with the two format files folded in. |
| `modules/simplify.md` | `simplify-codebase`, [tt-a1i/archify](https://github.com/tt-a1i/archify) | `d6b0f71f25a3`, 2026-11-26 | MIT (the skill's own license) | The modes, the contract map, and the proof record, shortened. Its reference files are not included. Starting from the files that change most is new. |
| `modules/shared-state.md` | `principle-make-operations-idempotent`, `principle-separate-before-serializing-shared-state`, pstack | version 0.15.48 | MIT | Both principles, lightly reworded. The section on provider calls is new. |
| `modules/repeated-mistakes.md` | `correct`, pstack | version 0.15.48 | MIT | The classes and the four levels, shortened. The commits and the rule table are removed. |
| `modules/repeated-mistakes.md` | `ce-compound`, [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | `ee3695a24ae1`, 2026-11-26 | MIT | One question, reworded. |
| `modules/state-models.md` | `statechart`, pstack | version 0.15.48 | MIT | The rules for the spec, the chart, and the hand-off, shortened. Its command and renderer are not included. The exploration by hand is new. |
| `modules/retro.md` | `retro`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The seven categories and the two rules, as a table. The call to another skill and the reviewer-agent premise are removed. |
| `modules/simplify.md` | `omh-tech-debt-audit`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/debt-dimensions.md`: the filtered count of changes, severity and effort, quick wins, what looks bad and is fine, and the comparison with an earlier ledger, reworded and shortened. |
| `modules/retro.md` | `omh-agent-debug`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The signs of a stuck run (identical retries after an error, drift after a compaction, a silent turn end, an unwatched background process), as one row. The session-record command is not included. |
| `modules/llm-calls.md` | `omh-llm-app-dev`, `omh-context-budget-review`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/build-rails.md` and `references/stateful-contracts.md` of `omh-llm-app-dev`: the provider boundary, the fake at the wire, structured output, prompt files, and the record of what the user saw; from `references/cache-placement.md` of `omh-context-budget-review`: the stable prefix. Reworded and shortened. Retrieval, user memory, and shared limits are not included. |

The pstack copy that was read is the installed plugin at version 0.15.48, which does not record its commit.

## Copyright notices

- mattpocock/skills: Copyright (c) 2026 Matt Pocock. `licenses/MIT-mattpocock-skills.txt`
- pstack: Copyright (c) 2026 Lauren Tan. `licenses/MIT-pstack.txt`
- tt-a1i/archify, `simplify-codebase`: Copyright (c) 2026 simplify-codebase contributors. `licenses/MIT-archify-simplify-codebase.txt`
- EveryInc/compound-engineering-plugin: Copyright (c) 2025 Every. `licenses/MIT-compound-engineering-plugin.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`

## Removed from the pack

Taken out on 2026-12-22. Each one serves a single product, or its maker keeps it as a plugin. Install it from its source: `vercel-optimize` ([vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)). Two more are out because they only route to other guides or build one tool: `evals-start` and `build-review-interface` ([ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills)).
