# Third-party sources

The modules in this pack adapt text from the projects below. Each row gives the commit that was read, its date, the license, and what was taken. The license texts are in `licenses/`. The copied guides have their own list in `guides/THIRD_PARTY.md`. All sources were reviewed between 2026-11-27 and 2026-11-30.

| File | Source | Commit, date | License | What was taken, and what changed |
|---|---|---|---|---|
| `modules/threat-model.md` | `threat-model`, `define-security-policy`, [openai/codex-security](https://github.com/openai/codex-security) | `256cddf5eb50`, 2026-11-24 | Apache-2.0 | The contents of a model, how to build it, and the policy sections, shortened and reworded. The caches, schemas, artifacts, and reviewers are removed. The destination file is changed. |
| `modules/threat-model.md` | `threat-model`, [anthropics/defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness) | `d3bea6b5793b`, 2026-08-06 | Apache-2.0 | The litmus test and the four questions, reworded. |
| `modules/discovery.md` | `security-scan`, `finding-discovery`, openai/codex-security | `256cddf5eb50`, 2026-11-24 | Apache-2.0 | The method, the surfaces, the evidence criteria, and the rule on secrets, shortened and reworded. The workers, ledgers, and artifacts are removed. The diff rules and the two questions that replace exclusion lists are new. |
| `modules/verify-finding.md` | `triage-finding`, `attack-path-analysis`, openai/codex-security | `256cddf5eb50`, 2026-11-24 | Apache-2.0 | The assessment tuple, the three verdicts, and the severity rules, shortened and reworded. The intake, the contract, and the JSON output are removed. |
| `modules/fix-and-prove.md` | `fix-finding`, `verify-fix`, openai/codex-security | `256cddf5eb50`, 2026-11-24 | Apache-2.0 | The patch contract, the challenge to the patch, and the verdicts, shortened and reworded. The workbench stages, the AWS blocks, and the delegated reviewers are removed. The marker before the assertion and the static-scope statement are new. |
| `modules/dependencies.md` | `resolve-dependency-alert`, openai/codex-security | `256cddf5eb50`, 2026-11-24 | Apache-2.0 | The steps for an alert, shortened and reworded. The importers are removed. The table of install scripts is new. |
| `modules/skill-audit.md` | `check-skills`, openai/codex-security | `256cddf5eb50`, 2026-11-24 | Apache-2.0 | The setup, the behaviors to trace, and the four verdicts, shortened and reworded. The list of places that are easy to miss, the MCP step, and the rule for a scanning script are new. |
| `modules/infra-commands.md` | `gcloud`, [google/skills](https://github.com/google/skills) | `10c799ee69bc`, 2026-11-27 | Apache-2.0 | The procedure only, rewritten for any CLI. |
| `modules/incidents.md` | `dnr-hunt`, `dnr-respond`, anthropics/defending-code-reference-harness | `d3bea6b5793b`, 2026-08-06 | Apache-2.0 | The hard rules, reworded. The practice environment and its files are removed. The steps for a leaked credential are new. |
| `modules/owasp-reference.md` | `owasp-security`, [agamm/claude-code-owasp](https://github.com/agamm/claude-code-owasp) | `1ae29cb22518`, 2026-11-03 | MIT | The two Top 10 lists for 2026 and the ASVS 5.0 requirements. Level 3 is labeled as a partial selection, and two pointers to a file that is not included are removed. The review workflow, the Top 10:2025 table, and the reference files are not included. |
| `modules/incidents.md` | `omh-security-event-response`, `omh-security-safety-review`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/event-containment-order.md`: compromised or contained, the order of rotation, revocation proven by a refused call, persistence, and history rewritten only after the rotation (`references/event-containment-order.md` of `omh-security-event-response`); the planned rotation and its overlap window (`references/credential-rotation.md` of `omh-security-safety-review`). Reworded. |
| `modules/threat-model.md` | `omh-application-threat-model`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | From `references/threat-model-method.md`: the state of each control and the test that fails when the control is removed, reworded. |
| `modules/dependencies.md` | `omh-security-event-response`, [rlaope/oh-my-hermes](https://github.com/rlaope/oh-my-hermes) | `62f7cbd3eda8`, 2026-12-04 | MIT | The license table and the verdict, from `references/event-containment-order.md`, reworded. |

`modules/publishing-a-repo.md` and `modules/llm-apps.md` were written for mstack.

## Copyright notices

- openai/codex-security: Copyright 2025 OpenAI. `licenses/Apache-2.0-openai-codex-security.txt`
- anthropics/defending-code-reference-harness: Copyright 2026 Anthropic PBC. `licenses/Apache-2.0-anthropics-defending-code-reference-harness.txt`
- google/skills: see the license file. `licenses/Apache-2.0-google-skills.txt`
- agamm/claude-code-owasp: Copyright (c) 2026. `licenses/MIT-claude-code-owasp.txt`
- rlaope/oh-my-hermes: Copyright (c) 2026 oh-my-hermes contributors. `licenses/MIT-rlaope-oh-my-hermes.txt`

The files adapted from Apache-2.0 sources are modified. The last line of each of those files says so, and the table says what changed.

## Used with permission

The skills built into Factory's Droid CLI carry no public license. Factory gave the author of mstack permission to reuse them. The copy that was read is from Droid 1.19.0, reviewed on 2026-11-29. `modules/dependencies.md` takes one rule from `security-review`, reworded: a package or version published less than seven days ago is looked at first.

## Not copied

The skills of [trailofbits/skills](https://github.com/trailofbits/skills) are licensed CC BY-SA 4.0. mstack names them and copies nothing from them. Its `open-sourcing` skill covers publishing a repository in more depth than `modules/publishing-a-repo.md`. The deepsec scanner is separate from its guides. It sends code to a provider and charges per file. Explain both effects and require explicit authorization.

## Removed from the pack

Taken out on 2026-12-22. Each one serves a single product, or its maker keeps it as a plugin. Install it from its source: `gdp-ts` ([rauchg/gdp-ts](https://github.com/rauchg/gdp-ts)), `reverse-engineer-anything` ([morluto/rea](https://github.com/morluto/rea)).
