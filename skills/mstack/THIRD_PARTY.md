# Third-party sources

In 0.5.0, code shape and cleanup checks moved into change impact. The table records each adaptation and the file it lives in now. The modules keep a selection, so a row can name more than the file still holds. Source versions and licenses are unchanged.

The files in this skill adapt text and code from the projects below. Each row gives the commit that was read, the date of that commit, the license, and the date of the review. The license texts are in `licenses/`.

All sources were reviewed on 2026-11-29. The three rows dated by a review of 2026-11-30 are `test-audit`, `behavior-validator`, and `review-and-recommend`.

| File | Source | Commit, date | License | What was taken, and what changed |
|---|---|---|---|---|
| `modules/debugging.md` | `diagnosing-bugs`, [mattpocock/skills](https://github.com/mattpocock/skills) | `6f7f7831a625`, 2026-11-25 | MIT | A short route for local failures and a separate `references/debugging-deep.md` for deeper investigation. The quota of three to five hypotheses is removed. The production-evidence step is new. |
| `modules/debugging.md` | `principle-fix-root-causes`, `principle-attack-the-premise`, [pstack](https://github.com/cursor/plugins/tree/main/pstack) | version 0.15.48 | MIT | The root-cause test and the premise check, shortened. |
| `modules/change-impact.md` | `principle-foundational-thinking`, `principle-boundary-discipline`, `principle-model-the-domain`, `principle-type-system-discipline`, `principle-minimize-reader-load`, `principle-redesign-from-first-principles`, `principle-migrate-callers-then-delete-legacy-apis`, pstack | version 0.15.48 | MIT | Seven principles merged into one module and reworded. The pointers to other pstack skills are removed. |
| `modules/debugging.md` | `systematic-debugging`, [obra/superpowers](https://github.com/obra/superpowers) | version 5.1.0 | MIT | Comparing with a working example, logging at component boundaries, and finding the test that leaves state behind, reworded. The script is not included. |
| `modules/debugging.md` | `debugging-and-error-recovery`, addyosmani/agent-skills | `e997ac5b9a74`, 2026-11-23 | MIT | Error and log text as data, reworded. |
| `scripts/hitl-loop.template.sh` | `diagnosing-bugs`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The whole script. Two comment lines added. |
| `modules/testing.md` | `tdd`, `principle-test-behavior-not-implementation`, pstack | version 0.15.48 | MIT | The bug-fix workflow and the two-edits test, shortened. Pointers to other pstack skills are removed. |
| `modules/testing.md` | `tdd`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | One behavior per cycle. The rule to confirm every seam with the user is removed. |
| `modules/testing.md` | `test-value`, [tt-a1i/archify](https://github.com/tt-a1i/archify) | `d6b0f71f25a3`, 2026-11-26 | MIT (the skill's own license) | The three questions, reworded. |
| `modules/testing.md` | `test-driven-development`, `systematic-debugging`, obra/superpowers | version 5.1.0 | MIT | Mocking below the behavior under test, complete mock responses, no test-only production code, and waiting on a condition, reworded. |
| `modules/testing.md` | `test-audit`, [openclaw/openclaw](https://github.com/openclaw/openclaw) | `413091a9667b`, 2026-11-30 | MIT | One owner per contract, one regression test per bug, and the retention bar, reworded. The pointers to that repository's documents and the audit campaign are not included. |
| `modules/closing.md` | `behavior-validator`, [openclaw/agent-skills](https://github.com/openclaw/agent-skills) | `e1e3e9427f07`, 2026-11-28 | MIT | The contract written before testing and the probes for fake success, shortened. The source-blind workspace and the report schema are not included. |
| `modules/research.md` | `review-and-recommend`, [kentcdodds/kcd-skills](https://github.com/kentcdodds/kcd-skills) | `21b8959c7b42`, 2026-11-21 | MIT | Effort and reversibility for each option, and naming the root fix, reworded. |
| `modules/change-impact.md` | `deprecation-and-migration`, `code-review-and-quality`, addyosmani/agent-skills | `e997ac5b9a74`, 2026-11-23 | MIT | The expand, migrate, contract sequence and the upgrade steps, shortened. The step that switches reads is spelled out. |
| `modules/change-impact.md` | `blast-radius`, pstack | version 0.15.48 | MIT | The ladder, the steps, and the hand-back. The step that compares several models and the pointers to other pstack skills are removed. The contract step is new. |
| `modules/change-impact.md` | `assess-patch-risk`, [openai/codex-security](https://github.com/openai/codex-security) | `256cddf5eb50`, 2026-11-24 | Apache-2.0 | The five rating dimensions, shortened and reworded into one table. |
| `modules/measuring.md` | `benchmark-checklist`, pstack | version 0.15.48 | MIT | The seven questions and the report. The section that points at pstack playbooks is removed. The decision margin and the paired differences are new. |
| `modules/measuring.md` | `principle-explain-the-number`, pstack | version 0.15.48 | MIT | The three checks for an eval result, reworded. |
| `modules/long-work.md` | `principle-sequence-verifiable-units`, `principle-build-the-lever`, `principle-outcome-oriented-execution`, `principle-subtract-before-you-add`, pstack | version 0.15.48 | MIT | Four principles merged into one module and reworded. The delegate skill is not included. The list before a destructive run, the batches, and the limit for live data paths are new. |
| `modules/long-work.md` | `show-me-your-work`, pstack | version 0.15.48 | MIT | The columns of the decision log, the append-only rule, and the check against what happened, shortened. The helper script, the run markers, and the review by another model are not included. |
| `modules/verify-skill.md` | `create-verification-skill`, pstack | version 0.15.48 | MIT | The five questions, the sections of the generated skill, the feature map, and the proof run, shortened. The folder is no longer tied to one tool. The maintenance command is not included. |
| `modules/closing.md` | `principle-prove-it-works`, pstack | version 0.15.48 | MIT | Checking the real thing, shortened. |
| `modules/closing.md` | `constraint-driven-development`, [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `e997ac5b9a74`, 2026-11-23 | MIT | The five cheap moves, reworded. The interview, the tool installation, and the edits to `AGENTS.md` are not included. |
| `modules/closing.md` | `ponytail-audit`, [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `ebd8654c2c62`, 2026-11-22 | MIT | "No case, no finding" and the stated load. |
| `modules/closing.md` | `code-review`, mattpocock/skills | `6f7f7831a625`, 2026-11-25 | MIT | The comparison against the request. The subagents are removed. |
| `modules/closing.md` | `receiving-code-review`, obra/superpowers | version 5.1.0 | MIT | The steps for answering a review, shortened. The fixed phrases are removed. |
| `modules/closing.md` | `code-review-and-quality`, addyosmani/agent-skills | `e997ac5b9a74`, 2026-11-23 | MIT | Three checks for reviewing someone else's change, reworded. |
| `modules/closing.md` | `find-bugs`, [getsentry/skills](https://github.com/getsentry/skills) | `a582c51ee29d`, 2026-11-14 | Apache-2.0 | The final inventory, reworded. Nothing else is included. |
| `modules/change-impact.md` | `ui-sdk-unslop`, [vercel-labs/ui](https://github.com/vercel-labs/ui) | `8c5d8cf22854`, 2026-11-28 | Apache-2.0 | The pattern list and the steps. The rules tied to that repository's lint scripts and conventions are removed. The run-time check before deleting a guard is new. |
| `modules/research.md` | `research`, [OutThisLife/brooklyn-skills](https://github.com/OutThisLife/brooklyn-skills) | `99fc2b78d9aa`, 2026-11-19 | MIT | The depth table, the order of sources, and the evidence grades. The subagents, the pointers to other skills, and the order to write documents are removed. |
| `modules/research.md` | `why`, pstack | version 0.15.48 | MIT | Answering from the record. |
| `modules/research.md` | `technical-writer`, [vercel-labs/deepsec](https://github.com/vercel-labs/deepsec) | `9a75311a4e8b`, 2026-11-27 | Apache-2.0 | The check of the export, the implementation, and the published version, reworded. |
| `modules/prose.md` | `unslop`, `technical-writing`, pstack | version 0.15.48 | MIT | The writing rules and the pattern list, regrouped. The ban on technical terms and the one-hedge rule are replaced. |
| `modules/prose.md` | `no-tropes`, OutThisLife/brooklyn-skills | `99fc2b78d9aa`, 2026-11-19 | MIT | The tropes that `unslop` did not list, shortened. |
| `scripts/invisible_chars.py`, `modules/prose.md` | `clean-user-facing-text`, [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) | `5a62be6338d2`, 2026-11-01 | MIT | The character lists and the keep-in-context rules, rewritten as a smaller script. The stylometry rewrite is not included. |
| `modules/context-audit.md` | `context-audit`, [garrytan/gbrain](https://github.com/garrytan/gbrain) | `460d19bea4e9`, 2026-11-28 | MIT | The inventory, the six dimensions, the risk classes, and the report shape, shortened. The `gbrain` commands and the paid judge are removed. |
| `modules/typescript.md` | `typescript-best-practices`, pstack | version 0.15.48 | MIT | Boundary validation, state and contract checks, reworded. The list of places where the types lie is new. |
| `modules/swift.md` | `write-swift`, [emilkowalski/skills](https://github.com/emilkowalski/skills) | `64eb3deb9a5f`, 2026-11-15 | MIT | Short index and eight topic files under `references/swift/`. The fixed opening reply and duplicated summary are removed. Public Sendable inference is corrected. |
| `modules/debugging.md` | `omh-app-debugging`, `omh-build-failure-triage`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The axes of hypotheses, timing faults and stale code, the limits of a clean run for a flaky bug, and the origin of a CI failure at the merge base, reworded. The records and handoffs are not included. |
| `modules/closing.md` | `omh-failure-signal-audit`, `omh-verification-gate`, `omh-code-review`, `omh-codebase-onboarding`, `ulw-qa`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The kinds of fallback, the declared generated files, the requirement map, the drop rule, the verification-gap question, the order of the commands to trust, and the cleanup after probes, reworded and shortened. The records, verdicts, and handoffs are not included. |
| `modules/change-impact.md` | `omh-ai-slop-cleaner`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The checks before deleting a symbol with no caller in the repo, detectors as candidates, and one kind of change per pass with a check between passes, reworded. Surfacing swallowed errors is left out, since it changes behavior. |
| `modules/research.md` | `ulw-research`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | Pinning the version read, citing the symbol, the exact entity, two independent origins and a search against a disputed claim, kinds of number, and dated captures, reworded. The dossier records and the search tools are not included. |
| `modules/change-impact.md` | `omh-refactor-plan`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/dependency-upgrade.md`: the license delta, the lockfile rules, and the call sites of each breaking change, reworded and shortened. |
| `modules/measuring.md` | `omh-repro-audit`, `omh-skill-eval`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | Matching a published number before comparing, from `omh-repro-audit`, and the with-and-without measurement of a skill, from `references/with-without-eval.md`, reworded. The CLI checks are not included. |
| `modules/context-audit.md` | `omh-agent-instructions`, `omh-context-budget-review`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | Section 5, from `references/instruction-file-method.md` of `omh-agent-instructions`: which file each tool reads, the marked region, the order of sections, and what never goes in. The note on the prompt cache, from `references/cache-placement.md` of `omh-context-budget-review`. Both reworded; the parts about Hermes are not included. |
| `modules/outage.md` | `omh-live-incident-response`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/incident-command-method.md`: the severity ladder, the timeline that only grows, mitigation before diagnosis with the revert first and the migration exception, and recovery on a named signal, reworded and shortened. The roles and the communication ledger are not included. |
| `modules/prose.md` | `omh-commit-pr-authoring`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | Reading the recent log before a commit message, from `references/commit-and-pr-conventions.md`, reworded. |

The pstack copy that was read is the installed plugin at version 0.15.48, which does not record its commit. The superpowers copy is the installed plugin at version 5.1.0.

## Copyright notices

- mattpocock/skills: Copyright (c) 2026 Matt Pocock. `licenses/MIT-mattpocock-skills.txt`
- pstack: Copyright (c) 2026 Lauren Tan. `licenses/MIT-pstack.txt`
- obra/superpowers: Copyright (c) 2025 Jesse Vincent. `licenses/MIT-superpowers.txt`
- tt-a1i/archify, `test-value`: Copyright (c) 2026 tt-a1i. `licenses/MIT-archify-test-value.txt`
- addyosmani/agent-skills: Copyright (c) 2025 Addy Osmani. `licenses/MIT-addyosmani-agent-skills.txt`
- DietrichGebert/ponytail: Copyright (c) 2026 DietrichGebert. `licenses/MIT-ponytail.txt`
- OutThisLife/brooklyn-skills: Copyright (c) 2026 Brooklyn Nicholson. `licenses/MIT-brooklyn-skills.txt`
- guillaumemeyer/watermarks-remover: Copyright (c) 2026 Guillaume Meyer and contributors. `licenses/MIT-watermarks-remover.txt`
- garrytan/gbrain: Copyright (c) 2026 Garry Tan. `licenses/MIT-gbrain.txt`
- emilkowalski/skills: Copyright (c) 2026 Emil Kowalski. `licenses/MIT-emilkowalski-skills.txt`
- openclaw/openclaw: Copyright (c) 2026 OpenClaw Foundation. `licenses/MIT-openclaw.txt`
- openclaw/agent-skills: Copyright (c) 2026 openclaw. `licenses/MIT-openclaw-agent-skills.txt`
- kentcdodds/kcd-skills: Copyright (c) 2026 Kent C. Dodds. `licenses/MIT-kcd-skills.txt`
- openai/codex-security: Copyright 2025 OpenAI. `licenses/Apache-2.0-openai-codex-security.txt`
- getsentry/skills: Copyright 2025 Functional Software, Inc. dba Sentry. `licenses/Apache-2.0-getsentry-skills.txt`
- vercel-labs/ui: Copyright 2026 Vercel, Inc. `licenses/Apache-2.0-vercel-labs-ui.txt`
- vercel-labs/deepsec: Copyright 2026 Vercel, Inc. and contributors. `licenses/Apache-2.0-vercel-labs-deepsec.txt`, `licenses/NOTICE-vercel-labs-deepsec.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`

The files adapted from Apache-2.0 sources are modified. The last line of each of those files says so, and the table says what changed.

## Used with permission

The skills built into Factory's Droid CLI carry no public license. Factory gave the author of mstack permission to reuse them. The copy that was read is from Droid 1.19.0, reviewed on 2026-11-29. Everything taken is reworded and shortened.

- `modules/closing.md`. From `review`: the audit of what a diff adds, the check on error classes, and the check on how a CI change fails. From `install-qa`: testing the branch's code and the blocked result. From `migrate`: the scope of a clean review and the note on samples. The parallel reviewers, the installers, and the report templates are not included.
- `modules/change-impact.md`. From `simplify`: the scope, the compatibility pattern, and the check when code moves into a shared helper. The three parallel reviewers are not included.

## Not copied

`property-based-testing` and `modern-python` from [trailofbits/skills](https://github.com/trailofbits/skills) are licensed CC BY-SA 4.0. mstack names them and copies nothing from them.

## Removed from the pack

Taken out on 2026-12-22. Each one serves a single product, or its maker keeps it as a plugin. Install it from its source: `agent-desktop` ([vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)), `agent-desktop-macos` ([vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)), `obsidian-headless` ([obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills)), `knap` ([obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills)), `pdfx` ([solisoft/pdfx-skills](https://github.com/solisoft/pdfx-skills)), `defuddle` ([obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills)).
